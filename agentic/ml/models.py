import numpy as np
from typing import Dict
from ..registry import MODELS

class MeanReversionSignal:
    def fit(self, X, y=None): return self
    def predict(self, X):
        # negative of z-score as a 'buy on dip' signal
        X = np.asarray(X)
        z = (X - X.mean())/(X.std()+1e-8)
        return (-z).tolist()

MODELS.register("mean_reversion_signal", MeanReversionSignal())
