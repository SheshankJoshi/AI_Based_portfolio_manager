import numpy as np
from typing import Dict
from ..registry import RISK_MODELS

def sample_cov(returns_matrix: np.ndarray)->np.ndarray:
    return np.cov(returns_matrix, rowvar=False)

def var_cvar(pnl: np.ndarray, alpha: float=0.95):
    # historical VaR/CVaR
    losses = -pnl
    q = np.quantile(losses, alpha)
    cvar = losses[losses>=q].mean() if (losses>=q).any() else q
    return float(q), float(cvar)

RISK_MODELS.register("sample_cov", sample_cov)
RISK_MODELS.register("var_cvar", var_cvar)
