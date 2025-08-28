import math, random, time
from typing import List, Dict, Any
from .interfaces import MarketDataProvider, NewsProvider
from ..registry import DATA_PROVIDERS, NEWS_PROVIDERS

RNG = random.Random(42)

class MockMarket(MarketDataProvider):
    def __init__(self):
        self._syms = ["AAA","BBB","CCC","SPY","BTC-USD"]
    def symbols(self)->List[str]:
        return self._syms
    def history(self, symbol:str, n:int=100)->List[Dict[str,Any]]:
        series = []
        price = 100.0 + (hash(symbol)%17)
        for i in range(n):
            t = int(time.time()) - (n-i)*86400
            drift = 0.0005
            vol = 0.02
            shock = RNG.gauss(0, vol*price)
            price = max(0.1, price*(1+drift) + shock)
            series.append({"t": t, "open": price*RNG.uniform(0.99,1.01), "high": price*1.01, "low": price*0.99, "close": price, "volume": int(1e6*RNG.random())})
        return series

class MockNews(NewsProvider):
    def headlines(self, query:str, n:int=10)->List[Dict[str,Any]]:
        return [{"title": f"{query} - mock headline {i+1}", "score": RNG.random(), "source":"mock", "ts": int(time.time())-(i*3600)} for i in range(n)]

DATA_PROVIDERS.register("mock", MockMarket())
NEWS_PROVIDERS.register("mock", MockNews())
