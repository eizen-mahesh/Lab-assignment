"""E3, part 1: run until the graph pauses for approval, then EXIT the program."""
import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver

from promo.graph import build

saver = SqliteSaver(sqlite3.connect("checkpoints.db", check_same_thread=False))
app = build(checkpointer=saver)
cfg = {"configurable": {"thread_id": "denver-e3"}}

state = app.invoke({"sku": "49011038", "store": "Denver"}, cfg)
print("depth:", state["depth"])
print("status:", state.get("status", "<not finished>"))
print("next node:", app.get_state(cfg).next)
print("Saved to checkpoints.db. Program ends now.")
