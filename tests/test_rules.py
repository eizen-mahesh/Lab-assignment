"""Tests for the rules in promo/markdown.py. Margin numbers are SKU 49011038: cost 2.10, list 3.49."""
import pytest

from promo.markdown import margin


def test_margin_at_full_price():
    assert margin(2.10, 3.49, 0) == pytest.approx(0.398, abs=0.0005)


def test_margin_at_half_price_is_a_loss():
    assert margin(2.10, 3.49, 50) == pytest.approx(-0.203, abs=0.0005)

