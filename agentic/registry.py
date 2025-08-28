from typing import Callable, Dict, Type, Any

class Registry:
    def __init__(self):
        self._items: Dict[str, Any] = {}

    def register(self, name: str, obj: Any):
        if name in self._items:
            raise ValueError(f"Duplicate registration: {name}")
        self._items[name] = obj
        return obj

    def get(self, name: str):
        return self._items[name]

    def names(self):
        return list(self._items.keys())

    def __contains__(self, name:str)->bool:
        return name in self._items

# Global registries per class
DATA_PROVIDERS = Registry()
NEWS_PROVIDERS = Registry()
STORES = Registry()
FEATURES = Registry()
MODELS = Registry()
RISK_MODELS = Registry()
OPTIMIZERS = Registry()
BACKTESTERS = Registry()
VISUALIZERS = Registry()
ALERTERS = Registry()
BROKERS = Registry()
AGENTS = Registry()
WORKFLOWS = Registry()
RECOMMENDERS = Registry()
