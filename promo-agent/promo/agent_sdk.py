"""The promotion agent, OpenAI Agents SDK.

DESIGN RULE, and it is the whole point of this file: every number is
computed in promo/tools.py. The agent decides WHICH tool to call and WHAT to
recommend. It never does arithmetic.
"""
from __future__ import annotations

from agents import Agent, Runner, function_tool

from . import tools
from .models import Promotion


@function_tool
def stock_cover(sku: str, store: str) -> float:
    """Weeks of stock cover for a SKU in a store. Higher means overstocked."""
    return tools.stock_cover_weeks(sku, store)


@function_tool
def deepest_safe_discount(sku: str, store: str) -> int:
    """Deepest whole-percent discount that still clears the 22% margin floor."""
    return tools.max_discount_pct(sku, store)


@function_tool
def house_recommendation(sku: str, store: str) -> int:
    """The house markdown rule applied to this SKU. 0 means do not mark down."""
    return tools.recommended_depth(sku, store)


@function_tool
def forecast(store: str) -> str:
    """Weather signal for the store's market: cold, hot, wet or mild."""
    return tools.weather(store)


@function_tool
def margin_if(sku: str, store: str, discount_pct: int) -> float:
    """Gross margin (0-1) that would result from this discount."""
    return tools.margin_at(sku, store, discount_pct)


INSTRUCTIONS = """\
You propose weekly markdowns for a grocery retailer.

Rules you must follow:
1. Never propose a discount that takes gross margin below 22%.
2. Only propose a markdown when stock cover is 3 weeks or more.
3. Never calculate a number yourself. Call a tool for every figure.

Procedure:
- Call stock_cover first. If it is below 3, return discount_pct = 0 and say
  the stock does not justify a markdown.
- Otherwise call house_recommendation for the depth, and margin_if to
  confirm the resulting margin.
- Use forecast only to explain the recommendation, never to change the depth.

Give the reason in one sentence a category manager would accept.
"""

agent = Agent(
    name="Promotion agent",
    instructions=INSTRUCTIONS,
    tools=[stock_cover, deepest_safe_discount, house_recommendation,
           forecast, margin_if],
    output_type=Promotion,
)


def propose(sku: str, store: str) -> Promotion:
    """One decision. Raises if the model returns something unusable."""
    result = Runner.run_sync(
        agent, f"Propose this week's promotion for SKU {sku} in {store}.")
    return verify(result.final_output)


def _weather_or_unknown(store: str) -> str:
    """Weather only explains the depth, so an outage must not lose the
    promotion (Lab 1 E3). The number never depends on this."""
    try:
        return f"{tools.weather(store)} weather"
    except Exception:
        return "weather unavailable"


def propose_offline(sku: str, store: str) -> Promotion:
    """The same decision, no model. This is what the tests run against, and
    what the demo falls back to when the network is not cooperating."""
    cover = tools.stock_cover_weeks(sku, store)
    depth = tools.recommended_depth(sku, store)
    if depth == 0:
        reason = (f"Stock cover is {cover} weeks, below the 3-week "
                  f"threshold — no markdown justified.")
    else:
        reason = (f"{cover} weeks of cover and {_weather_or_unknown(store)}; "
                  f"{depth}% clears the margin floor.")
    return verify(Promotion(
        sku=sku, store=store, discount_pct=depth,
        margin_after=round(tools.margin_at(sku, store, depth), 4),
        stock_cover_weeks=cover, reason=reason))


class MarginFloorBreach(Exception):
    """Raised instead of returning a proposal that breaks R1."""


def verify(p: Promotion) -> Promotion:
    """The business rule, enforced in code on every proposal — whichever
    path produced it. Cheap, total, and impossible for a model to talk its
    way around."""
    if p.discount_pct > 0:
        actual = tools.margin_at(p.sku, p.store, p.discount_pct)
        if actual < tools.MARGIN_FLOOR:
            raise MarginFloorBreach(
                f"{p.sku}/{p.store} at {p.discount_pct}% leaves "
                f"{actual:.3f} margin, floor is {tools.MARGIN_FLOOR}")
        if p.stock_cover_weeks < tools.MIN_COVER_WEEKS:
            raise MarginFloorBreach(
                f"{p.sku}/{p.store} has {p.stock_cover_weeks} weeks cover, "
                f"below {tools.MIN_COVER_WEEKS}")
    return p
