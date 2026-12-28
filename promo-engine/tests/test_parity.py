"""Two independent implementations must reach the same ten numbers.

Adapted from the test guide: promo.run() -> promo.recommend(), which returns tuples.
"""
import importlib

from conftest import STORES


def test_legacy_and_promo_agree_on_every_store():
    legacy = importlib.import_module("legacy.markdown")
    promo = importlib.import_module("promo.markdown")
    for store in STORES:
        a = sorted((s, p) for s, _, _, p in legacy.run(store))
        b = sorted((s, p) for s, _, _, p in promo.recommend(store))
        assert a == b, f"{store}: legacy {a} vs promo {b}"
