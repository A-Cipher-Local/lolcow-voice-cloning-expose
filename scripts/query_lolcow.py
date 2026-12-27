#!/usr/bin/env python3
"""Read-only FTS query helper; output is redacted for known secret patterns."""
import re
import sqlite3
import sys
from pathlib import Path

from db_helper import connect_readonly

DB_PATH = Path(__file__).resolve().parent / "lolcow_osint.db"

SECRET_PATTERNS = [
    re.compile(r"\bra\s*=\s*[0-9a-fA-F]{32}\b"),
    re.compile(r"\b[A-Za-z0-9+/_-]{60,}={0,2}\b"),
    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    re.compile(r"\bAIza[0-9A-Za-z_-]{10,}"),
    re.compile(r"\b(password|passwd|secret|api[_-]?key|token)\s*[=:]\s*[^\s,;)]+", re.I),
]


def redact_text(value: str) -> str:
    """Replace known credential-shaped substrings with a placeholder."""
    for pattern in SECRET_PATTERNS:
        value = pattern.sub("[redacted]", value)
    return value

if not DB_PATH.exists():
    print(f"Local database not found: {DB_PATH}", file=sys.stderr)
    sys.exit(1)

def normalize_fts_query(raw: str) -> str:
    # Quote hyphenated words like bot-api unless already wrapped in quotes
    def repl(match: re.Match) -> str:
        token = match.group(0)
        if token.startswith('"') and token.endswith('"'):
            return token
        if "-" in token and token.upper() not in {"AND", "OR", "NOT", "NEAR"}:
            return f'"{token}"'
        return token

    return re.sub(r'"[^"]*"|\S+', repl, raw.strip())

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 query_lolcow.py <fts_query> [source_table]")
        sys.exit(1)

    fts_query = normalize_fts_query(sys.argv[1])
    table_filter = sys.argv[2] if len(sys.argv) > 2 else None

    conn = connect_readonly(DB_PATH)
    conn.row_factory = sqlite3.Row
    sql = "SELECT source_table, identifier, category, details FROM osint_fts WHERE osint_fts MATCH ?"
    params = [fts_query]
    if table_filter:
        sql += " AND source_table = ?"
        params.append(table_filter)

    rows = conn.execute(sql, params).fetchall()
    conn.close()

    print(f"Matches for '{fts_query}': {len(rows)}")
    for r in rows:
        print(f"  [{r['source_table']}] {r['identifier']} ({r['category']}) -> {redact_text(r['details'])}")

if __name__ == "__main__":
    main()
