"""Tests for the rules in promo/markdown.py. Margin numbers are SKU 49011038: cost 2.10, list 3.49."""
import pytest

from promo.markdown import best_discount, cap, eligible, margin, recommend


def test_margin_at_full_price():
    assert margin(2.10, 3.49, 0) == pytest.approx(0.398, abs=0.0005)


def test_margin_at_half_price_is_a_loss():
    assert margin(2.10, 3.49, 50) == pytest.approx(-0.203, abs=0.0005)


def test_under_three_weeks_is_not_eligible():
    assert eligible(2.9) is False


def test_exactly_three_weeks_is_eligible():
    assert eligible(3.0) is True


def test_best_discount_stops_at_the_floor():
    # SKU 60031122: 19% leaves margin 0.223, 20% would leave 0.213.
    assert best_discount(4.40, 6.99, 7.0) == 19


def test_cap_is_twenty_at_exactly_six_weeks():
    assert cap(6.0) == 20


def test_cap_is_ten_just_under_six_weeks():
    assert cap(5.9) == 10


def test_cap_is_ten_at_exactly_three_weeks():
    assert cap(3.0) == 10


def test_best_discount_stops_at_the_cap():
    # SKU 51200477: the floor allows 32%, but 7.5 weeks of cover caps it at 20%.
    assert best_discount(1.05, 1.99, 7.5) == 20


def test_best_discount_is_zero_when_no_discount_keeps_the_floor():
    # Margin at list price is 0.20, already under 0.22.
    assert best_discount(8.00, 10.00, 8.0) == 0


def test_best_discount_never_goes_above_the_cap():
    # Margin at 50% off is still 0.98, but the cap stops at 20% (6+ weeks) or 10%.
    assert best_discount(0.10, 10.00, 8.0) == 20
    assert best_discount(0.10, 10.00, 5.0) == 10


def test_denver_list_is_capped_and_floor_wins():
    # AC-4: 60031122 gets 19%, not 20%; 70455901 (3.25 weeks) is capped at 10%.
    assert [(sku, pct) for sku, _, _, pct in recommend("Denver")] == [
        ("49011038", 20),
        ("51200477", 20),
        ("60031122", 19),
        ("70455901", 10),
    ]


def test_recommend_leaves_off_items_under_three_weeks():
    # Seed data: Phoenix 49011038 has 1.5 weeks; 60031122 (5.0) and 81200345 (8.0) stay.
    assert [sku for sku, _, _, _ in recommend("Phoenix")] == ["60031122", "81200345"]
    # Seattle 51200477 (2.75) and 81200345 (1.9) drop; 70455901 (8.0) stays.
    assert [sku for sku, _, _, _ in recommend("Seattle")] == ["70455901"]
