"""Weekly markdown (discount) list, one small function per rule.

See docs/architecture.md. Each rule is a pure function so it can be tested alone.
"""
import pathlib
import sqlite3
import sys

DB = pathlib.Path(__file__).resolve().parent.parent / "data" / "promo.db"
FLOOR = 0.22
MIN_COVER = 3
CAP_COVER = 6


def margin(cost, price, pct):
    """Gross margin at a discount, computed on the sale price (AC-1).

    `pct` is a whole percent (50 means 50% off, not 0.5). Callers pass 0 to 50.
    Returns a fraction: 0.398 means 39.8% margin.
    """
    sell = price * (1 - pct / 100)
    return (sell - cost) / sell


def eligible(cover):
    """True when stock cover is 3 weeks or more (AC-3). Exactly 3.0 is eligible."""
    return cover >= MIN_COVER


def cap(cover):
    """House cap (AC-4): 20 when cover is 6 weeks or more, else 10. Exactly 6.0 gets 20."""
    return 20 if cover >= CAP_COVER else 10


def best_discount(cost, price, cover):
    """Largest whole-percent discount, 0 to cap(cover), that keeps margin at 0.22 or more.

    The cap limits the search, so the floor wins when it is tighter (AC-2, AC-4, AD-3).
    Returns 0 when no discount passes.
    """
    best = 0
    for pct in range(0, cap(cover) + 1):
        if margin(cost, price, pct) >= FLOOR:
            best = pct
    return best


def load_rows(store):
    """One store's rows from data/promo.db: (sku, unit_cost, list_price, units_on_hand, weekly_units)."""
    cx = sqlite3.connect(DB)
    try:
        return cx.execute(
            "SELECT sku, unit_cost, list_price, units_on_hand, weekly_units "
            "FROM items WHERE store = ? ORDER BY rowid",
            (store,),
        ).fetchall()
    finally:
        cx.close()


def recommend(store):
    """One (sku, store, cover, pct) per eligible item; items under 3 weeks of cover are left off."""
    out = []
    for sku, cost, price, on_hand, weekly in load_rows(store):
        cover = on_hand / weekly
        if not eligible(cover):
            continue
        out.append((sku, store, round(cover, 1), best_discount(cost, price, cover)))
    return out


if __name__ == "__main__":
    for sku, store, cover, pct in recommend(sys.argv[1] if len(sys.argv) > 1 else "Denver"):
        print(sku, store, cover, f"{pct}%")
