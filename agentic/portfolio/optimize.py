import numpy as np
from typing import Dict
from ..registry import OPTIMIZERS

def mean_variance(mu: np.ndarray, cov: np.ndarray, lam: float=10.0)->np.ndarray:
    # Max mu' w - lam * w' C w  s.t. sum w = 1, w>=0 (projected gradient steps)
    n = len(mu)
    w = np.ones(n)/n
    lr = 0.01
    for _ in range(500):
        grad = -(mu) + 2*lam*(cov@w)
        w -= lr*grad
        # project to simplex and nonnegativity
        w = np.maximum(w, 0)
        s = w.sum()
        if s == 0: 
            w = np.ones(n)/n
        else:
            w /= s
    return w

OPTIMIZERS.register("mean_variance", mean_variance)
