#!/usr/bin/env python3
import os
import re
import sqlite3
import sys
import urllib.parse
import urllib.request

BASE_URL = "https://www.lolcow.co/"
DB_PATH = "lolcow_osint.db"
OUT_DIR = "chunks_cache"

PRIORITY_PREFIXES = (
    "AdminPayroll-",
    "AdminYouTubeApiKeys-",
    "scheduleShareService-",
    "useImpersonationAwareData-",
    "AdminAltDetection-",
    "Crossing-",
    "timezone-",
)

def fetch_text(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) OSINT-Chunk-Fetcher/1.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")

def get_unreviewed_chunks(db_path: str) -> set[str]:
    conn = sqlite3.connect(db_path)
    rows = conn.execute("""
        SELECT DISTINCT source_chunk
        FROM supabase_assets
        WHERE subsystem IN ('discord_yt', 'moderation_core', 'shows_payroll')
          AND source_chunk IS NOT NULL
          AND source_chunk != ''
          AND source_chunk NOT IN (
              SELECT COALESCE(source_chunk, '') FROM osint_findings
          )
    """).fetchall()
    conn.close()
    return {r[0] for r in rows}

def main():
    download_all = "--download-all" in sys.argv
    download_priority = "--download-priority" in sys.argv

    try:
        html = fetch_text(BASE_URL)
    except Exception as exc:
        print(f"Failed to fetch {BASE_URL}: {exc}")
        sys.exit(1)

    raw_refs = set(re.findall(r"""(?:src|href)=["']([^"']+\.(?:js|css)(?:\?[^"']*)?)["']""", html))
    raw_refs |= set(re.findall(r"""/assets/[A-Za-z0-9_.-]+\.(?:js|css)""", html))

    resolved = sorted({urllib.parse.urljoin(BASE_URL, r.split("?")[0]) for r in raw_refs})
    basenames = {os.path.basename(u): u for u in resolved}

    unreviewed = get_unreviewed_chunks(DB_PATH) if os.path.exists(DB_PATH) else set()
    matched_unreviewed = sorted(name for name in basenames if name in unreviewed)

    print(f"Fetched {BASE_URL} -> {len(resolved)} asset URLs found")
    for u in resolved:
        print(f"  {u}")

    if unreviewed:
        print(f"\nDirect matches against {len(unreviewed)} unreviewed DB chunks: {len(matched_unreviewed)}")
        for name in matched_unreviewed:
            print(f"  [UNREVIEWED MATCH] {name} -> {basenames[name]}")

    targets = []
    if download_all:
        targets = resolved
    elif download_priority:
        for name, url in basenames.items():
            if name in unreviewed or name.startswith(PRIORITY_PREFIXES):
                targets.append(url)
        targets = sorted(set(targets))

    if targets:
        os.makedirs(OUT_DIR, exist_ok=True)
        print(f"\nDownloading {len(targets)} chunk(s) to {OUT_DIR}/...")
        for url in targets:
            fname = os.path.basename(urllib.parse.urlparse(url).path)
            dest = os.path.join(OUT_DIR, fname)
            try:
                data = fetch_text(url).encode("utf-8")
                with open(dest, "wb") as fh:
                    fh.write(data)
                print(f"  Saved {fname} ({len(data)} bytes)")
            except Exception as exc:
                print(f"  Error fetching {fname}: {exc}")

if __name__ == "__main__":
    main()
