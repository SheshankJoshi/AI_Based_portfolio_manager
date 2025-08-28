import numpy as np
from typing import Dict, List
from ..registry import FEATURES

def sma(prices: np.ndarray, window:int=10)->np.ndarray:
    if len(prices) < window: 
        return np.full_like(prices, np.nan, dtype=float)
    out = np.convolve(prices, np.ones(window)/window, mode="valid")
    pad = np.full(window-1, np.nan)
    return np.concatenate([pad, out])

def returns(prices: np.ndarray)->np.ndarray:
    r = np.diff(prices)/prices[:-1]
    return np.concatenate([[0.0], r])

FEATURES.register("sma", sma)
FEATURES.register("returns", returns)
