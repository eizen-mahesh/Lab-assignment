# weekly markdown list
# written in a hurry, 2023. nobody has touched it since.
import os
import sqlite3
import sys

FLOOR = 0.22


def run(store):
    db = os.path.join(os.path.dirname(__file__), "..", "data", "promo.db")
    c = sqlite3.connect(db)
    rows = c.execute("select sku, store, unit_cost, list_price, "
                     "units_on_hand, weekly_units from items "
                     "where store=?", (store,)).fetchall()
    out = []
    for r in rows:
        sku = r[0]
        cost = r[2]
        price = r[3]
        onhand = r[4]
        weekly = r[5]
        cover = onhand / weekly
        if cover < 3:
            continue
        d = 0
        for pct in range(0, 51):
            sell = price * (1 - pct / 100)
            m = (sell - cost) / sell
            if m >= FLOOR:
                d = pct
        cap = 20 if cover >= 6 else 10
        d = min(d, cap)
        out.append((sku, store, round(cover, 1), d))
    for o in out:
        print(o[0], o[1], o[2], str(o[3]) + "%")
    return out


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "Denver")
