import os

def env(key:str, default=None, cast=str):
    val = os.environ.get(key, default)
    if val is None: 
        return None
    try:
        return cast(val)
    except Exception:
        return val
