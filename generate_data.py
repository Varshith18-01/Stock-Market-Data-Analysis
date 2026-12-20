"""Generate deterministic synthetic daily OHLCV data; no network required."""
import csv
from datetime import date, timedelta
from pathlib import Path

SYMBOLS = {"TCS": (3250, .00023, .014), "INFY": (1510, .00014, .020),
           "RELIANCE": (2450, .00028, .017), "HDFCBANK": (1590, .00017, .013),
           "ITC": (330, .00031, .014)}
state = 72110
def rand():
    global state
    state = (1664525 * state + 1013904223) % 2**32
    return state / 2**32

def main():
    prices = {s: v[0] for s,v in SYMBOLS.items()}
    rows = []
    d = date(2023, 1, 2)
    while d <= date(2025, 11, 28):
        if d.weekday() < 5:
            common = (rand() - .5) * .024
            for sym, (_, drift, volatility) in SYMBOLS.items():
                prev = prices[sym]
                op = prev * (1 + (rand() - .5) * .012)
                close = max(1, prev * (1 + drift + common + (rand() - .5) * 2 * volatility))
                high = max(op, close) * (1 + rand() * .012)
                low = min(op, close) * (1 - rand() * .012)
                volume = int(600000 + rand() * 5500000)
                prices[sym] = close
                rows.append([d.isoformat(), sym, f"{op:.2f}", f"{high:.2f}", f"{low:.2f}", f"{close:.2f}", volume])
        d += timedelta(days=1)
    out = Path(__file__).with_name("stock_data.csv")
    with out.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date","symbol","open","high","low","close","volume"])
        w.writerows(rows)
    print(f"Generated {len(rows)} simulated observations at {out}")

if __name__ == "__main__":
    main()
