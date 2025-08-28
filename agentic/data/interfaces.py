from typing import Protocol, List, Dict, Any

class MarketDataProvider(Protocol):
    def symbols(self) -> List[str]:
        ...
    def history(self, symbol: str, n:int=100) -> List[Dict[str, Any]]:
        ...

class NewsProvider(Protocol):
    def headlines(self, query:str, n:int=10) -> List[Dict[str, Any]]:
        ...
