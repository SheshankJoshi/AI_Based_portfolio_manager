from ..registry import MODELS
POS = {"good","great","beat","up","profit","growth","win"}
NEG = {"bad","miss","down","loss","decline","fail","fraud"}

class SimpleLexiconSentiment:
    def score(self, text:str)->float:
        toks = {t.strip(".,!?;:").lower() for t in text.split()}
        p = len(toks & POS); n = len(toks & NEG)
        return (p - n) / max(1, p+n)

MODELS.register("sentiment_lexicon", SimpleLexiconSentiment())
