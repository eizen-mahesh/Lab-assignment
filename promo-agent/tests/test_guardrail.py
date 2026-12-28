import pytest

from promo import tools
from promo.agent_sdk import MarginFloorBreach, propose_offline, verify
from promo.models import Promotion
from promo.tools import CATALOGUE


def _p(**kw):
    base = dict(sku="49011038", store="Denver", discount_pct=20,
                margin_after=0.25, stock_cover_weeks=8.0,
                reason="within the floor and well covered")
    return Promotion(**{**base, **kw})


def test_a_legal_proposal_passes_through():
    assert verify(_p()) is not None


def test_a_deep_discount_is_refused():
    with pytest.raises(MarginFloorBreach):
        verify(_p(discount_pct=40))


def test_a_markdown_on_thin_cover_is_refused():
    with pytest.raises(MarginFloorBreach):
        verify(_p(store="Phoenix", discount_pct=10, stock_cover_weeks=1.5))


def test_schema_rejects_an_absurd_depth_before_the_guardrail_sees_it():
    with pytest.raises(Exception):
        _p(discount_pct=95)


def test_offline_path_output_always_survives_its_own_guardrail():
    for sku, store in CATALOGUE:
        verify(propose_offline(sku, store))
