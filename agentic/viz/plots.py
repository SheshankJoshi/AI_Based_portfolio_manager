import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, List
from ..registry import VISUALIZERS

def price_plot(ts_prices: List[float], title:str="Price"):
    plt.figure()
    plt.plot(ts_prices)
    plt.title(title)
    plt.xlabel("t"); plt.ylabel("price")
    plt.tight_layout()
    return plt

VISUALIZERS.register("price_plot", price_plot)
