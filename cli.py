import json, asyncio, numpy as np
from agentic.registry import (DATA_PROVIDERS, STORES, FEATURES, MODELS, OPTIMIZERS, RISK_MODELS, BACKTESTERS, VISUALIZERS, ALERTERS, BROKERS, AGENTS, WORKFLOWS, RECOMMENDERS)
from agentic.agents.agent import PortfolioAgent
from agentic.processing.features import sma, returns
from agentic.portfolio.optimize import mean_variance
from agentic.portfolio.risk import sample_cov, var_cvar
from agentic.backtest.vector_bt import long_only_equal_weight
from agentic.viz.plots import price_plot
from agentic.alerts.console import ConsoleAlerter
from agentic.broker.mock import MockBroker
from agentic.orch.workflow import Task, Workflow
from agentic.decision.recommend import momentum_topk

def demo():
    agent = PortfolioAgent("mock")
    syms = agent.universe()
    prices = {s: agent.get_prices(s, n=120) for s in syms}
    # features
    import numpy as np
    arr = np.array([prices[s] for s in syms]).T  # T x N
    rets = arr[1:]/arr[:-1]-1
    mu = rets.mean(axis=0)
    cov = np.cov(rets, rowvar=False)
    w = mean_variance(mu, cov, lam=10.0)
    topk = momentum_topk(prices, k=3)
    eq = long_only_equal_weight(arr)["final"]
    VaR, CVaR = var_cvar(rets @ (np.ones(len(syms))/len(syms)))
    # alerts + broker
    al = ConsoleAlerter()
    al.notify(f"TopK: {topk}; MV weights (first 3): {w[:3].round(3).tolist()}")
    br = MockBroker()
    for s in topk:
        br.place_order(s, qty=10, side="buy")
    # dump summary
    out = {
        "universe": syms,
        "topk": topk,
        "mv_weights": w.round(4).tolist(),
        "eq_backtest_final_return": eq,
        "VaR95": VaR, "CVaR95": CVaR,
        "orders": br.history(),
        "registries": {
            "DATA_PROVIDERS": DATA_PROVIDERS.names(),
            "STORES": STORES.names(),
            "FEATURES": FEATURES.names(),
            "MODELS": MODELS.names(),
            "OPTIMIZERS": OPTIMIZERS.names(),
            "RISK_MODELS": RISK_MODELS.names(),
            "BACKTESTERS": BACKTESTERS.names(),
            "VISUALIZERS": VISUALIZERS.names(),
            "ALERTERS": ALERTERS.names(),
            "BROKERS": BROKERS.names(),
            "AGENTS": AGENTS.names(),
            "WORKFLOWS": WORKFLOWS.names(),
            "RECOMMENDERS": RECOMMENDERS.names(),
        }
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    demo()
