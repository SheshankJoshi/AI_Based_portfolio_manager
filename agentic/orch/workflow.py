import asyncio
from typing import Callable, Dict, Any, List
from ..registry import WORKFLOWS

class Task:
    def __init__(self, name:str, fn:Callable, deps:List[str]=None):
        self.name=name; self.fn=fn; self.deps=deps or []

class Workflow:
    def __init__(self, tasks: List[Task]):
        self.tasks = {t.name: t for t in tasks}
    async def run(self):
        done = set()
        async def run_task(t: Task):
            await asyncio.sleep(0)  # yield
            return await t.fn() if asyncio.iscoroutinefunction(t.fn) else t.fn()
        results = {}
        while len(done) < len(self.tasks):
            progressed = False
            for name, t in self.tasks.items():
                if name in done: continue
                if all(d in done for d in t.deps):
                    results[name] = await run_task(t)
                    done.add(name); progressed=True
            if not progressed: 
                raise RuntimeError("Cyclic dependency detected")
        return results

WORKFLOWS.register("simple", Workflow)
