import sqlite3
import time
from pathlib import Path


SCHEMA = """
CREATE TABLE IF NOT EXISTS pages (
    url TEXT PRIMARY KEY,
    status INTEGER NOT NULL,
    body BLOB NOT NULL,
    at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS areas (
    k TEXT PRIMARY KEY,
    v TEXT NOT NULL,
    at INTEGER NOT NULL
);
"""


class Cache:
    def __init__(self, path, ttl=604800):
        p = Path(path).expanduser()
        p.parent.mkdir(parents=True, exist_ok=True)
        self.ttl = ttl
        self.db = sqlite3.connect(p)
        self.db.executescript(SCHEMA)
        self.db.commit()

    def page(self, url, ttl=None):
        r = self.db.execute(
            "select status, body, at from pages where url = ?", (url,)
        ).fetchone()

        if not r:
            return None

        limit = self.ttl if ttl is None else ttl

        if time.time() - r[2] > limit:
            return None

        return r[0], r[1]

    def put(self, url, status, body):
        self.db.execute(
            "insert or replace into pages (url, status, body, at) values (?, ?, ?, ?)",
            (url, status, body, int(time.time())),
        )
        self.db.commit()

    def area(self, k):
        r = self.db.execute("select v, at from areas where k = ?", (k,)).fetchone()

        if not r or time.time() - r[1] > 2592000:
            return None

        return r[0]

    def put_area(self, k, v):
        self.db.execute(
            "insert or replace into areas (k, v, at) values (?, ?, ?)",
            (k, v, int(time.time())),
        )
        self.db.commit()

    def drop(self):
        self.db.execute("delete from pages")
        self.db.commit()
