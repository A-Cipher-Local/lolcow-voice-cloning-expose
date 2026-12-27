import os
import pathlib
import sqlite3
from urllib.parse import quote


def resolve_db_path(explicit: str | os.PathLike[str] | None = None, env_var: str = "WORKBENCH_DB", default_name: str = "workbench.db") -> pathlib.Path:
    if explicit:
        return pathlib.Path(explicit).expanduser()
    env_val = os.environ.get(env_var)
    if env_val:
        return pathlib.Path(env_val).expanduser()
    return pathlib.Path.home() / default_name


def connect_readonly(db_path: pathlib.Path) -> sqlite3.Connection:
    resolved = db_path.resolve(strict=True)
    uri = f"file:{quote(str(resolved), safe='/')}?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    conn.execute("PRAGMA query_only = ON;")
    return conn


def connect_writer(db_path: pathlib.Path, *, create_parent: bool = False) -> sqlite3.Connection:
    target = db_path.expanduser()
    if create_parent:
        target.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(target)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn
