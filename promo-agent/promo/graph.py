"""The promotion workflow as a LangGraph.

Same tools as lab 1, same rules, same numbers. What is new is that this one
can STOP, be inspected by a person, and then carry on.
"""
from __future__ import annotations

from typing import Literal, TypedDict

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, StateGraph

from . import tools

MAX_ATTEMPTS = 2          # the cycle cap. Never leave this unbounded.


class RunState(TypedDict, total=False):
    sku: str
    store: str
    cover: float
    ceiling: int           # deepest depth the floor allows
    depth: int             # what we are proposing
    attempts: int
    verdict: str           # "ok" | "reject"
    approved_by: str
    status: str
    log: list[str]


def plan(s: RunState) -> RunState:
    cover = tools.stock_cover_weeks(s["sku"], s["store"])
    ceiling = tools.max_discount_pct(s["sku"], s["store"])
    return {"cover": cover, "ceiling": ceiling, "attempts": 0,
            "log": [f"cover {cover}w, floor allows {ceiling}%"]}


def price(s: RunState) -> RunState:
    """First pass takes the house recommendation. Each retry cuts 5 points."""
    attempts = s.get("attempts", 0)
    if attempts == 0:
        depth = tools.recommended_depth(s["sku"], s["store"])
    else:
        depth = max(0, s["depth"] - 5)
    return {"depth": depth, "attempts": attempts + 1,
            "log": s["log"] + [f"attempt {attempts + 1}: proposing {depth}%"]}


def review(s: RunState) -> RunState:
    """The gate. Both business rules, checked in code."""
    if s["cover"] < tools.MIN_COVER_WEEKS:
        return {"verdict": "ok", "depth": 0,
                "log": s["log"] + ["cover below 3 weeks - no markdown"]}
    margin = tools.margin_at(s["sku"], s["store"], s["depth"])
    if margin < tools.MARGIN_FLOOR and s["attempts"] < MAX_ATTEMPTS:
        return {"verdict": "reject",
                "log": s["log"] + [f"margin {margin:.3f} below floor - retry"]}
    if margin < tools.MARGIN_FLOOR:
        # cap reached: refuse rather than loop forever
        return {"verdict": "ok", "depth": 0,
                "log": s["log"] + ["cap reached - proposing no markdown"]}
    return {"verdict": "ok",
            "log": s["log"] + [f"margin {margin:.3f} clears the floor"]}


def approve(s: RunState) -> RunState:
    """The graph is INTERRUPTED before this node. It only ever runs after a
    person has looked."""
    return {"log": s["log"] + [f"approved by {s.get('approved_by', '?')}"]}


def finish(s: RunState) -> RunState:
    status = "markdown" if s["depth"] > 0 else "no-markdown"
    return {"status": status, "log": s["log"] + [f"final: {status}"]}


def verdict_of(s: RunState) -> Literal["ok", "reject"]:
    """The conditional edge reads this. It decides nothing itself."""
    return "reject" if s["verdict"] == "reject" else "ok"


def build(checkpointer=None):
    g = StateGraph(RunState)
    g.add_node("plan", plan)
    g.add_node("price", price)
    g.add_node("review", review)
    g.add_node("approve", approve)
    g.add_node("finish", finish)

    g.set_entry_point("plan")
    g.add_edge("plan", "price")
    g.add_edge("price", "review")
    g.add_conditional_edges("review", verdict_of,
                            {"reject": "price", "ok": "approve"})
    g.add_edge("approve", "finish")
    g.add_edge("finish", END)

    return g.compile(checkpointer=checkpointer or MemorySaver(),
                     interrupt_before=["approve"])
