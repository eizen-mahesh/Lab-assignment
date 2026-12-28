import pytest

from promo import graph, tools


def _cfg(name):
    return {"configurable": {"thread_id": name}}


def test_it_stops_before_approve():
    app = graph.build()
    cfg = _cfg("t-stop")
    state = app.invoke({"sku": "49011038", "store": "Denver"}, cfg)
    assert app.get_state(cfg).next == ("approve",)
    assert "status" not in state          # finish has NOT run


def test_it_resumes_from_the_checkpoint_and_finishes():
    app = graph.build()
    cfg = _cfg("t-resume")
    app.invoke({"sku": "49011038", "store": "Denver"}, cfg)
    app.update_state(cfg, {"approved_by": "tester"})
    final = app.invoke(None, cfg)
    assert final["status"] == "markdown"
    assert "approved by tester" in " ".join(final["log"])


def test_thin_cover_finishes_as_no_markdown():
    app = graph.build()
    cfg = _cfg("t-thin")
    app.invoke({"sku": "49011038", "store": "Phoenix"}, cfg)
    app.update_state(cfg, {"approved_by": "tester"})
    final = app.invoke(None, cfg)
    assert final["depth"] == 0
    assert final["status"] == "no-markdown"


def test_the_cycle_is_capped(monkeypatch):
    """Raise the floor so nothing can ever clear it, then prove the graph
    gives up instead of looping. This is the test that protects the budget."""
    monkeypatch.setattr(tools, "MARGIN_FLOOR", 0.60)
    app = graph.build()
    cfg = _cfg("t-cap")
    state = app.invoke({"sku": "49011038", "store": "Denver"}, cfg)
    assert state["attempts"] <= graph.MAX_ATTEMPTS
    assert state["depth"] == 0


def test_threads_do_not_leak_into_each_other():
    app = graph.build()
    a, b = _cfg("t-a"), _cfg("t-b")
    app.invoke({"sku": "49011038", "store": "Denver"}, a)      # cover 8.0
    app.invoke({"sku": "49011038", "store": "Phoenix"}, b)     # cover 1.5
    assert app.get_state(a).values["cover"] == 8.0
    assert app.get_state(b).values["cover"] == 1.5


from promo.agent_sdk import propose_offline
from promo.tools import CATALOGUE


@pytest.mark.parametrize("sku,store", CATALOGUE)
def test_sdk_and_graph_reach_the_same_number(sku, store):
    app = graph.build()
    cfg = _cfg(f"agree-{sku}-{store}")
    app.invoke({"sku": sku, "store": store}, cfg)
    app.update_state(cfg, {"approved_by": "tester"})
    from_graph = app.invoke(None, cfg)["depth"]
    from_sdk = propose_offline(sku, store).discount_pct
    assert from_graph == from_sdk, f"{sku}/{store}: {from_graph} vs {from_sdk}"
