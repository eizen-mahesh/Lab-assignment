"""Deterministic retail tools. The model chooses; this computes."""
from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data" / "promo.db"

MARGIN_FLOOR = 0.22        # R1 — never breach
MIN_COVER_WEEKS = 3.0      # R2 — no markdown below this


@dataclass(frozen=True)
class Item:
    sku: str
    store: str
    unit_cost: float
    list_price: float
    units_on_hand: int
    weekly_units: float


def load(sku: str, store: str) -> Item:
    with sqlite3.connect(DB) as cx:
        row = cx.execute(
            "SELECT sku, store, unit_cost, list_price, units_on_hand,"
            " weekly_units FROM items WHERE sku=? AND store=?",
            (sku, store)).fetchone()
    if row is None:
        raise LookupError(f"no row for {sku} in {store}")
    return Item(*row)


def margin_at(sku: str, store: str, discount_pct: float) -> float:
    """Gross margin (0-1) if we discount by discount_pct."""
    it = load(sku, store)
    price = it.list_price * (1 - discount_pct / 100.0)
    return (price - it.unit_cost) / price


def stock_cover_weeks(sku: str, store: str) -> float:
    it = load(sku, store)
    return round(it.units_on_hand / it.weekly_units, 1)


def max_discount_pct(sku: str, store: str) -> int:
    """Deepest whole-percent discount that still clears the margin floor."""
    for pct in range(50, -1, -1):
        if margin_at(sku, store, pct) >= MARGIN_FLOOR:
            return pct
    return 0


def recommended_depth(sku: str, store: str) -> int:
    """The house rule. Deeper cover earns a deeper cut, capped by R1."""
    cover = stock_cover_weeks(sku, store)
    if cover < MIN_COVER_WEEKS:
        return 0
    ceiling = 20 if cover >= 6.0 else 10
    return min(max_discount_pct(sku, store), ceiling)


def weather(store: str) -> str:
    """Stubbed so the lab is deterministic and offline. Swap for a real API
    in task 04 and nothing else in the codebase changes."""
    return {"denver": "cold", "phoenix": "hot",
            "seattle": "wet"}.get(store.strip().lower(), "mild")


# The ten SKU-store pairs the lab works on. It lives HERE and not in
# a test file so that pytest can import it at collection time —
# @parametrize needs the values before any fixture has run.
CATALOGUE = [
    ("49011038", "Denver"), ("49011038", "Phoenix"),
    ("51200477", "Denver"), ("51200477", "Seattle"),
    ("60031122", "Denver"), ("60031122", "Phoenix"),
    ("70455901", "Seattle"), ("70455901", "Denver"),
    ("81200345", "Phoenix"), ("81200345", "Seattle"),
]
