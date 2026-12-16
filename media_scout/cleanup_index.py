"""Prove that a historical query index contains only sealed search metadata."""

from contextlib import closing
from itertools import zip_longest
import json
import os
from pathlib import Path
import re
import sqlite3


INDEX = "query-metadata.sqlite3"
PAGE = re.compile(r"([a-zA-Z0-9_-]+)-(\d+)-page-(\d+)\.json")

# The four tables used by the historical metadata screener. Reject other
# schemas, including extra columns, views, triggers and user-defined indexes.
SCHEMA = {
    "files": "CREATE TABLE files(name TEXT PRIMARY KEY, query_index INT, page INT)",
    "repositories": (
        "CREATE TABLE repositories(id INTEGER PRIMARY KEY, name TEXT, description TEXT,\n"
        "        license TEXT, created TEXT, pushed TEXT, stars INT, homepage TEXT, topics TEXT, archived INT, fork INT)"
    ),
    "matches": "CREATE TABLE matches(id INTEGER, field TEXT, PRIMARY KEY(id,field))",
    "names": "CREATE TABLE names(id INTEGER, name TEXT, PRIMARY KEY(id,name))",
}
EXPECTED = {("table", name, sql) for name, sql in SCHEMA.items()} | {
    ("index", "sqlite_autoindex_" + name + "_1", None) for name in ("files", "matches", "names")
}


def standalone(path):
    """Even a dangling sidecar can indicate an interrupted writer."""
    return path.name == INDEX and not any(os.path.lexists(str(path) + suffix)
                                          for suffix in ("-wal", "-shm", "-journal"))


def _rows_match(cursor, expected):
    return all(row == target for row, target in zip_longest(cursor, expected))


def _compare(db, files, load_page):
    # The indexer processed batches incrementally. Row order matters when a
    # repository appeared with different metadata on successive pages.
    repositories, matches, names = {}, {}, {}
    for filename, query, page in files:
        match = PAGE.fullmatch(filename)
        if not match or (int(match[2]), int(match[3])) != (query, page):
            return False
        data = load_page(filename)
        if not isinstance(data, dict) or not isinstance(data.get("items"), list):
            return False
        for item in data["items"]:
            if item.get("private"):
                continue
            key, name = item["id"], item["full_name"]
            repositories[key] = (
                key, name, item.get("description") or "", (item.get("license") or {}).get("spdx_id"),
                item.get("created_at"), item.get("pushed_at"), item.get("stargazers_count", 0),
                item.get("homepage"), " ".join(item.get("topics") or []),
                int(item.get("archived", False)), int(item.get("fork", False)),
            )
            matches[key, match[1]] = None
            names[key, name] = None
    return (bool(repositories)
            and _rows_match(db.execute("SELECT * FROM repositories ORDER BY id"),
                            (repositories[key] for key in sorted(repositories)))
            and _rows_match(db.execute("SELECT rowid,* FROM matches ORDER BY rowid"),
                            ((i, *row) for i, row in enumerate(matches, 1)))
            and _rows_match(db.execute("SELECT rowid,* FROM names ORDER BY rowid"),
                            ((i, *row) for i, row in enumerate(names, 1))))


def verified_page_order(path, pages, load_page):
    """Return rebuild order only for a complete, annotation-free index."""
    if not pages or not standalone(path):
        return None
    try:
        uri = Path(path).as_uri() + "?mode=ro&immutable=1"
        with closing(sqlite3.connect(uri, uri=True)) as db:
            db.execute("PRAGMA trusted_schema=OFF")
            if db.execute("PRAGMA trusted_schema").fetchone() != (0,):
                return None
            db.execute("PRAGMA query_only=ON")
            if set(db.execute("SELECT type,name,sql FROM sqlite_master")) != EXPECTED:
                return None
            if (db.execute("PRAGMA user_version").fetchone() != (0,)
                    or db.execute("PRAGMA application_id").fetchone() != (0,)
                    or db.execute("PRAGMA freelist_count").fetchone() != (0,)
                    or db.execute("PRAGMA page_size").fetchone()[0] * db.execute(
                        "PRAGMA page_count").fetchone()[0] != path.stat().st_size
                    or db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]):
                return None
            files = list(db.execute("SELECT * FROM files ORDER BY rowid"))
            order = [name for name, _, _ in files]
            if (set(order) != pages or len(order) != len(pages)
                    or db.execute("SELECT min(rowid),max(rowid) FROM files").fetchone() != (1, len(files))):
                return None
            if _compare(db, files, load_page):
                return order
    except (sqlite3.Error, AttributeError, KeyError, TypeError, OverflowError, json.JSONDecodeError):
        # Unknown local databases and unfamiliar metadata stay in place.
        return None
    return None
