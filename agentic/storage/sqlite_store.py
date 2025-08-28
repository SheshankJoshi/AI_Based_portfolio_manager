import sqlite3, json, os
from typing import Any, Optional
from .interfaces import KeyValueStore
from ..registry import STORES

class SQLiteStore(KeyValueStore):
    def __init__(self, path="agentic_store.db"):
        self.path = path
        self._init()
    def _init(self):
        con = sqlite3.connect(self.path)
        cur = con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)")
        con.commit(); con.close()
    def put(self, key:str, value:Any)->None:
        con = sqlite3.connect(self.path)
        cur = con.cursor()
        cur.execute("REPLACE INTO kv(k,v) VALUES(?,?)", (key, json.dumps(value)))
        con.commit(); con.close()
    def get(self, key:str, default:Optional[Any]=None)->Any:
        con = sqlite3.connect(self.path); cur = con.cursor()
        cur.execute("SELECT v FROM kv WHERE k=?", (key,))
        row = cur.fetchone(); con.close()
        if not row: return default
        return json.loads(row[0])
    def delete(self, key:str)->None:
        con = sqlite3.connect(self.path); cur = con.cursor()
        cur.execute("DELETE FROM kv WHERE k=?", (key,))
        con.commit(); con.close()
    def keys(self):
        con = sqlite3.connect(self.path); cur = con.cursor()
        cur.execute("SELECT k FROM kv")
        out = [r[0] for r in cur.fetchall()]; con.close()
        return out

STORES.register("sqlite", SQLiteStore())
