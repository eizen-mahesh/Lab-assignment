"""AC-1 - margin on the DISCOUNTED price. The original bug, as tests.

Adapted from the test guide: margin_at -> margin, MARGIN_FLOOR -> FLOOR.
"""
import pytest

from promo.markdown import FLOOR, margin


def test_margin_at_zero_discount_is_the_list_margin():
    assert round(margin(2.10, 3.49, 0), 4) == 0.3983


def test_margin_falls_as_the_discount_deepens():
    assert margin(2.10, 3.49, 20) > margin(2.10, 3.49, 30)


def test_the_original_bug_would_have_returned_a_constant():
    """The 2023 code computed (list-cost)/list, which never moved."""
    buggy = (3.49 - 2.10) / 3.49
    assert round(buggy, 4) == 0.3983
    assert round(margin(2.10, 3.49, 50), 4) != round(buggy, 4)


def test_fifty_percent_is_below_cost_and_says_so():
    assert margin(2.10, 3.49, 50) < 0


@pytest.mark.parametrize("pct,expected", [(22, True), (23, False)])
def test_the_floor_bites_at_twenty_two_percent(pct, expected):
    assert (margin(2.10, 3.49, pct) >= FLOOR) is expected
