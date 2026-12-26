"""Tests for the rules in promo/markdown.py. Margin numbers are SKU 49011038: cost 2.10, list 3.49."""
import pytest

from promo.markdown import best_discount, eligible, margin, recommend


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


def test_best_discount_is_not_capped_yet():
    # SKU 51200477: the floor allows 32%. Story 1.3 adds the house cap.
    assert best_discount(1.05, 1.99, 7.5) == 32


def test_best_discount_is_zero_when_no_discount_keeps_the_floor():
    # Margin at list price is 0.20, already under 0.22.
    assert best_discount(8.00, 10.00, 8.0) == 0


def test_best_discount_never_goes_above_fifty():
    # Margin at 50% off is still 0.98, but discounts stop at 50%.
    assert best_discount(0.10, 10.00, 8.0) == 50


def test_recommend_leaves_off_items_under_three_weeks():
    # Seed data: Phoenix 49011038 has 1.5 weeks; 60031122 (5.0) and 81200345 (8.0) stay.
    assert [sku for sku, _, _, _ in recommend("Phoenix")] == ["60031122", "81200345"]
    # Seattle 51200477 (2.75) and 81200345 (1.9) drop; 70455901 (8.0) stays.
    assert [sku for sku, _, _, _ in recommend("Seattle")] == ["70455901"]
