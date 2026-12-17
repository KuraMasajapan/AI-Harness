from itertools import product


HOUR = 3_600_000
BAR = 4 * HOUR
DAY = 24 * HOUR
ASSETS = ("BTC", "ETH", "SOL", "HYPE")
WARMUP = 200
FEE = 0.00045
DELAY = 5_000
FRESHNESS = 30_000
MIN_ORDER = 10
INITIAL_EQUITY = 100
PRIMARY = ("T21", "T7")
EXPLORATORY = ("T7-STRONG", "T7-BOOK")
CONTROLS = ("CASH", "BTC-HOLD")
BOOK_CAPS = dict(BTC=2, ETH=2, SOL=4, HYPE=6)
STRATEGIES = {
    "T21": tuple(product(ASSETS, (21,))),
    "BLEND": tuple(product(ASSETS, (7, 14, 21))),
    "T14": tuple(product(ASSETS, (14,))),
    "T7": tuple(product(ASSETS, (7,))),
    "BTC7": (("BTC", 7),),
    "T7-STRONG": tuple(product(ASSETS, (7,))),
    "T7-BOOK": tuple(product(ASSETS, (7,))),
    "CASH": (),
    "BTC-HOLD": (("BTC", 0),),
}


def group(strategy):
    if strategy in PRIMARY:
        return "primary"
    if strategy in EXPLORATORY:
        return "exploratory"
    if strategy in CONTROLS:
        return "control"
    return "comparison"
