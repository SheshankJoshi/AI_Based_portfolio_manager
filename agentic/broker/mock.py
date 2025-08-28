from ..registry import BROKERS

class MockBroker:
    def __init__(self):
        self.orders = []
    def place_order(self, symbol:str, qty:float, side:str):
        self.orders.append({"symbol":symbol, "qty":qty, "side":side})
        return {"status":"filled","symbol":symbol,"qty":qty,"side":side}
    def history(self):
        return list(self.orders)

BROKERS.register("mock", MockBroker())
