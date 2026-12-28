import pytest

from promo import tools
from promo.tools import CATALOGUE


def test_stock_cover_is_on_hand_over_weekly():
    assert tools.stock_cover_weeks("49011038", "Denver") == 8.0     # 480/60
    assert tools.stock_cover_weeks("49011038", "Phoenix") == 1.5    # 90/60


def test_margin_at_zero_discount():
    m = tools.margin_at("49011038", "Denver", 0)
    assert round(m, 4) == 0.3983                       # (3.49-2.10)/3.49


def test_max_discount_is_the_last_one_that_clears_the_floor():
    assert tools.max_discount_pct("49011038", "Denver") == 22
    assert tools.margin_at("49011038", "Denver", 22) >= tools.MARGIN_FLOOR
    assert tools.margin_at("49011038", "Denver", 23) < tools.MARGIN_FLOOR


def test_house_rule_caps_below_the_floor_when_cover_is_moderate():
    # Phoenix has 5.0 weeks: the floor would allow 19, the house rule says 10
    assert tools.max_discount_pct("60031122", "Phoenix") == 19
    assert tools.recommended_depth("60031122", "Phoenix") == 10


def test_thin_cover_blocks_any_markdown():
    for sku, store in [("49011038", "Phoenix"), ("51200477", "Seattle"),
                       ("81200345", "Seattle")]:
        assert tools.stock_cover_weeks(sku, store) < tools.MIN_COVER_WEEKS
        assert tools.recommended_depth(sku, store) == 0


@pytest.mark.parametrize("sku,store", CATALOGUE)
def test_recommended_depth_never_breaches_the_floor(sku, store):
    """THE property test. Every row, not a sample."""
    depth = tools.recommended_depth(sku, store)
    if depth:
        assert tools.margin_at(sku, store, depth) >= tools.MARGIN_FLOOR


def test_unknown_row_raises_rather_than_guessing():
    with pytest.raises(LookupError):
        tools.stock_cover_weeks("00000000", "Denver")
