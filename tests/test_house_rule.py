"""AC-4 - the cap, and the row where the floor beats it.

Adapted from the test guide: run() -> recommend(), which returns
(sku, store, cover, pct) tuples; margin_at -> margin; MARGIN_FLOOR -> FLOOR.
"""
from conftest import STORES
from promo.markdown import FLOOR, margin, recommend


def _find(store, sku):
    return next(r for r in recommend(store) if r[0] == sku)


def test_deep_cover_caps_at_twenty():
    assert _find("Denver", "49011038")[3] == 20      # cover 8.0


def test_shallow_cover_caps_at_ten():
    assert _find("Denver", "70455901")[3] == 10      # cover 3.2


def test_the_floor_wins_when_it_is_tighter_than_the_cap():
    """THE row. Cover is 7.0 so the cap says 20, but the floor allows 19."""
    assert _find("Denver", "60031122")[3] == 19
    assert margin(4.40, 6.99, 20) < FLOOR


def test_thin_cover_produces_no_recommendation_at_all():
    assert not [r for r in recommend("Phoenix") if r[0] == "49011038"]


def test_every_store_returns_only_qualifying_rows():
    for store in STORES:
        for r in recommend(store):
            assert r[2] >= 3.0
