from typing import Any, Optional
from .interfaces import KeyValueStore
from ..registry import STORES

class MemoryStore(KeyValueStore):
    def __init__(self):
        self._d = {}
    def put(self, key:str, value:Any)->None:
        self._d[key]=value
    def get(self, key:str, default:Optional[Any]=None)->Any:
        return self._d.get(key, default)
    def delete(self, key:str)->None:
        self._d.pop(key, None)
    def keys(self):
        return list(self._d.keys())

STORES.register("memory", MemoryStore())
