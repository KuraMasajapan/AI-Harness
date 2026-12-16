"""Paper-trading engine: positions, fees, funding, slippage, liquidation.

Model choices (documented, deliberately simple):
- Taker fee 3.5bp per side on perps (Hyperliquid taker tier), 6bp taker on
  Coinbase spot, options charged 12.5% of premium cap per Deribit rules (we
  approximate at 2bp of underlying notional, min fee per contract ignored).
- Slippage: linear in size vs a notional depth proxy; floor 1bp.
- Funding: Hyperliquid pays hourly; applied pro-rata at each tick using the
  per-coin current funding rate scaled by hours elapsed.
- Liquidation: isolated margin. Position liquidated when mark moves against
  beyond (1/leverage - maintenance 2.5%) of entry, losing all margin on
  that leg.
"""
import time

TAKER_PERP = 0.00035
TAKER_SPOT = 0.0006
MAINT = 0.025          # maintenance margin fraction of notional at 1x-equiv
SLIP_FLOOR = 0.0001
DEPTH_PROXY = 300_000  # USD of depth per 10bp, crude constant


def slippage(notional):
    return SLIP_FLOOR + 0.001 * abs(notional) / DEPTH_PROXY


class Position:
    def __init__(self, coin, side, qty, entry, lev, kind="perp"):
        self.coin = coin
        self.side = side          # +1 long, -1 short
        self.qty = qty            # in base units
        self.entry = entry
        self.lev = lev
        self.kind = kind
        self.margin = qty * entry / lev
        self.opened = int(time.time())

    def notional(self, price):
        return self.qty * price

    def pnl(self, price):
        return self.side * self.qty * (price - self.entry)

    def liq_price(self):
        # crude isolated liq: price move of (1/lev - maint) against you
        buf = 1.0 / self.lev - MAINT
        if buf <= 0:
            buf = 0.005
        if self.side > 0:
            return self.entry * (1 - buf)
        return self.entry * (1 + buf)

    def liquidated(self, price):
        if self.lev <= 1:
            return False
        lp = self.liq_price()
        return price <= lp if self.side > 0 else price >= lp

    def to_dict(self):
        return self.__dict__.copy()

    @staticmethod
    def from_dict(d):
        p = Position(d["coin"], d["side"], d["qty"], d["entry"], d["lev"], d.get("kind", "perp"))
        p.margin = d["margin"]
        p.opened = d.get("opened", int(time.time()))
        return p


class Book:
    """One strategy's isolated account."""

    def __init__(self, name, capital):
        self.name = name
        self.cash = capital            # free USDC
        self.positions = []            # list[Position]
        self.realized = 0.0
        self.fees = 0.0
        self.funding_paid = 0.0        # negative = received
        self.liquidations = 0
        self.last_funding_ts = int(time.time())
        self.trades = []

    # --- valuation ---
    def equity(self, prices):
        eq = self.cash + self.realized + sum(p.margin for p in self.positions)
        for p in self.positions:
            px = prices.get(p.coin)
            if px:
                eq += p.pnl(px)
        return eq

    # --- execution ---
    def open(self, coin, side, notional, price, lev=1, kind="perp", ts=None, note=""):
        fee_rate = TAKER_PERP if kind == "perp" else TAKER_SPOT
        px = price * (1 + side * slippage(notional))
        qty = notional / px
        pos = Position(coin, side, qty, px, lev, kind)
        fee = notional * fee_rate
        need = pos.margin + fee
        if need > self.cash + self.realized:
            return None
        self.fees += fee
        self.cash -= pos.margin + fee
        self.positions.append(pos)
        self._rec(ts, "open", coin, side, qty, px, fee, note)
        return pos

    def close(self, pos, price, ts=None, note=""):
        px = price * (1 - pos.side * slippage(pos.notional(price)))
        fee = pos.notional(px) * (TAKER_PERP if pos.kind == "perp" else TAKER_SPOT)
        pnl = pos.side * pos.qty * (px - pos.entry) - fee
        self.cash += pos.margin + pnl  # margin comes back, plus or minus pnl
        self.fees += fee
        self.positions.remove(pos)
        self._rec(ts, "close", pos.coin, pos.side, pos.qty, px, fee,
                  note + f" pnl={pnl:+.2f}")
        return pnl

    # --- periodic ---
    def apply_funding(self, funding_rates, prices, now):
        """funding_rates: {coin: hourly rate}; positive = longs pay shorts."""
        hrs = max((now - self.last_funding_ts) / 3600.0, 0)
        if hrs <= 0:
            return
        for p in self.positions:
            if p.kind != "perp":
                continue
            rate = funding_rates.get(p.coin)
            px = prices.get(p.coin)
            if rate is None or not px:
                continue
            pay = p.side * rate * p.qty * px * hrs  # longs pay when rate>0
            self.cash -= pay
            self.funding_paid += pay
        self.last_funding_ts = now

    def check_liquidations(self, prices, ts=None):
        for p in list(self.positions):
            px = prices.get(p.coin)
            if px and p.liquidated(px):
                loss = p.margin  # margin was debited at open and never returns
                self.positions.remove(p)
                self.liquidations += 1
                self._rec(ts, "liquidated", p.coin, p.side, p.qty, px, 0,
                          f"margin_lost={loss:.2f}")

    def _rec(self, ts, action, coin, side, qty, px, fee, note):
        self.trades.append({"ts": ts or int(time.time()), "strategy": self.name,
                            "action": action, "coin": coin, "side": side,
                            "qty": round(qty, 6), "px": round(px, 6),
                            "fee": round(fee, 4), "note": note})

    def flush_trades(self):
        t, self.trades = self.trades, []
        return t

    # --- persistence ---
    def to_dict(self):
        return {"name": self.name, "cash": self.cash, "realized": self.realized,
                "fees": self.fees, "funding_paid": self.funding_paid,
                "liquidations": self.liquidations,
                "last_funding_ts": self.last_funding_ts,
                "positions": [p.to_dict() for p in self.positions]}

    @staticmethod
    def from_dict(d):
        b = Book(d["name"], 0)
        b.cash = d["cash"]
        b.realized = d["realized"]
        b.fees = d["fees"]
        b.funding_paid = d.get("funding_paid", 0.0)
        b.liquidations = d.get("liquidations", 0)
        b.last_funding_ts = d.get("last_funding_ts", int(time.time()))
        b.positions = [Position.from_dict(p) for p in d["positions"]]
        return b
