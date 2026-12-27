import os, re, sqlite3, subprocess
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent))
from db_helper import connect_readonly

DB_PATH = Path(os.environ.get("LOLCOW_OSINT_DB", Path(__file__).resolve().parent / "lolcow_osint.db"))

INDEX_URL = "https://www.lolcow.co/assets/index-DpxFxTyJ.js"
BASE = "https://www.lolcow.co/assets"

idx_txt = subprocess.check_output(["curl", "-sS", "--max-time", "10", INDEX_URL], text=True)
chunks = sorted(set(re.findall(r"[A-Za-z0-9_]+-[A-Za-z0-9_-]{6,}\.js", idx_txt)))

bundle_hosts = {}
for c in chunks:
    js = subprocess.check_output(["curl", "-sS", "--max-time", "8", f"{BASE}/{c}"], text=True)
    for h in set(re.findall(r"\b(?:[a-z0-9-]+\.)*lolcow\.co\b", js, flags=re.I)):
        bundle_hosts.setdefault(h.lower(), []).append(c)

conn = connect_readonly(DB_PATH)
conn.row_factory = sqlite3.Row
dns_rows = conn.execute("SELECT domain, record_type, value FROM dns_records").fetchall()
conn.close()

dns_domains = {r["domain"].lower() for r in dns_rows}

print("=== DNS Records in DB ===")
for r in dns_rows:
    print(f"  {r['domain']} | {r['record_type']} | {r['value']}")

print("\n=== Bundle *.lolcow.co Hosts vs dns_records ===")
for h in sorted(bundle_hosts):
    status = "IN_DNS_TABLE" if h in dns_domains else "NOT_IN_DNS_TABLE"
    print(f"  [{status}] {h} (seen in {len(bundle_hosts[h])} chunk(s), e.g. {bundle_hosts[h][:3]})")
