import numpy as np
from typing import List, Dict
from ..registry import RECOMMENDERS

def momentum_topk(prices_dict: Dict[str, List[float]], k:int=3)->List[str]:
    scores = []
    for sym, p in prices_dict.items():
        if len(p) < 2: continue
        ret = p[-1]/p[0]-1
        scores.append((ret, sym))
    scores.sort(reverse=True)
    return [s for _, s in scores[:k]]

RECOMMENDERS.register("momentum_topk", momentum_topk)
