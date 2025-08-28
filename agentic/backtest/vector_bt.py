import numpy as np
from typing import Dict
from ..registry import BACKTESTERS

def long_only_equal_weight(prices: np.ndarray)->Dict[str, float]:
    # prices shape: (T, N)
    rets = prices[1:]/prices[:-1]-1
    w = np.ones(prices.shape[1])/prices.shape[1]
    pnl = (rets @ w)
    equity = (1+pnl).cumprod()
    return {"pnl": pnl.tolist(), "equity": equity.tolist(), "final": float(equity[-1]-1)}

BACKTESTERS.register("equal_weight", long_only_equal_weight)
