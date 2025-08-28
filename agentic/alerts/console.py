from ..registry import ALERTERS

class ConsoleAlerter:
    def notify(self, msg:str):
        print(f"[ALERT] {msg}")

ALERTERS.register("console", ConsoleAlerter())
