from typing import Dict, Any, List
from ..registry import (DATA_PROVIDERS, FEATURES, MODELS, OPTIMIZERS, RISK_MODELS, RECOMMENDERS, AGENTS)

class PortfolioAgent:
    def __init__(self, data_provider:str="mock"):
        self.data = DATA_PROVIDERS.get(data_provider)
    def universe(self)->List[str]:
        return self.data.symbols()
    def get_prices(self, symbol:str, n:int=100)->List[float]:
        hist = self.data.history(symbol, n)
        return [h["close"] for h in hist]

AGENTS.register("portfolio", PortfolioAgent)
