#!/usr/bin/env python3
import json, sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HOST, PORT = "127.0.0.1", 8081
RECON_DB = Path("./protocog/recon.db")
FARM_DB = Path("./protocog/lolcow_farms.db")
KF_DB = Path("./protocog/kiwifarms.db")

def _fts_terms(raw_q: str) -> str:
    parts = [w for w in raw_q.replace("\"", " ").split() if w.isalnum() or "_" in w or "-" in w]
    return " OR ".join(parts[:8])

def _search_kf_direct(fts_expr: str) -> list:
    if not fts_expr or not KF_DB.exists():
        return []
    kconn = sqlite3.connect(f"file:{KF_DB}?mode=ro", uri=True)
    kconn.row_factory = sqlite3.Row
    try:
        rows = kconn.execute("SELECT r.id, r.subject_or_thread, r.category, r.observed_date, r.summary, r.source_ref, r.created_at FROM kf_records_fts f JOIN kf_records r ON r.id = f.rowid WHERE kf_records_fts MATCH ? LIMIT 50", (fts_expr,)).fetchall()
        return [dict(r) for r in rows]
    except sqlite3.OperationalError:
        return []
    finally:
        kconn.close()

def query_combined(search_term: str = "") -> dict:
    conn = sqlite3.connect(f"file:{RECON_DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    airspace_count, latest_ts = cur.execute("SELECT COUNT(*), MAX(timestamp) FROM airspace_telemetry").fetchone()
    farm_rows = []
    if FARM_DB.exists():
        cur.execute("ATTACH DATABASE 'file:./protocog/lolcow_farms.db?mode=ro' AS farm")
        farm_rows = [dict(r) for r in cur.execute("SELECT id, handle_or_domain, source_domain, platform, status_note, observed_at FROM farm.farm_entities ORDER BY id DESC LIMIT 50").fetchall()]
    kf_count, kf_latest, kf_recent, kf_links = 0, None, [], []
    if KF_DB.exists():
        cur.execute("ATTACH DATABASE 'file:./protocog/kiwifarms.db?mode=ro' AS kf")
        kf_count, kf_latest = cur.execute("SELECT COUNT(*), MAX(created_at) FROM kf.kf_records").fetchone()
        kf_recent = [dict(r) for r in cur.execute("SELECT id, subject_or_thread, category, observed_date, summary, source_ref, created_at FROM kf.kf_records ORDER BY id DESC LIMIT 25").fetchall()]
        try:
            kf_links = [dict(r) for r in cur.execute("SELECT l.id AS link_id, l.kf_record_id, k.subject_or_thread, k.category, l.recon_table, l.recon_row_id, l.notes, l.linked_at FROM kf.kf_recon_links AS l LEFT JOIN kf.kf_records AS k ON k.id = l.kf_record_id ORDER BY l.id DESC LIMIT 100").fetchall()]
        except sqlite3.OperationalError:
            kf_links = []
    conn.close()
    fts_expr = _fts_terms(search_term) if search_term else ""
    kf_matches = _search_kf_direct(fts_expr)
    return {"status": "ok", "bind": f"{HOST}:{PORT}", "airspace_telemetry": {"rows": airspace_count, "latest_timestamp": latest_ts}, "farm_entities": farm_rows, "kf_recon_links": kf_links, "kiwifarms": {"rows": kf_count, "latest_created_at": kf_latest, "recent": kf_recent, "search_query": search_term, "fts_query": fts_expr, "matches": kf_matches}}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/combined":
            self.send_response(404)
            self.end_headers()
            return
        q = (parse_qs(parsed.query).get("q") or [""])[0].strip()
        payload = json.dumps(query_combined(q), indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)
    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"[*] Combined DB bridge listening on http://{HOST}:{PORT}/api/combined")
    server.serve_forever()
