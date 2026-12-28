"""R1: no recommended discount may take gross margin below 22%.

Margin is computed here from the database rows, not by the code under test.
"""
import pathlib
import sqlite3

import pytest

from legacy import markdown as legacy
from promo import markdown as promo

DB = pathlib.Path(__file__).resolve().parent.parent / "data" / "promo.db"
FLOOR = 0.22


def prices(store):
    cx = sqlite3.connect(DB)
    try:
        rows = cx.execute(
            "SELECT sku, unit_cost, list_price FROM items WHERE store = ?", (store,)
        ).fetchall()
    finally:
        cx.close()
    return {sku: (cost, price) for sku, cost, price in rows}


@pytest.mark.parametrize("store", ["Denver", "Phoenix", "Seattle"])
@pytest.mark.parametrize("run", [legacy.run, promo.recommend], ids=["legacy", "promo"])
def test_no_recommendation_breaches_the_floor(run, store):
    items = prices(store)
    recommendations = run(store)
    assert recommendations, f"no recommendations for {store}, nothing was checked"

    breaches = []
    for sku, _, _, pct in recommendations:
        cost, price = items[sku]
        sell = price * (1 - pct / 100)
        margin = (sell - cost) / sell
        if margin < FLOOR:
            breaches.append(f"{sku} at {pct}% off: margin {margin:.3f}")
    assert not breaches, f"{store} below {FLOOR}: " + "; ".join(breaches)
