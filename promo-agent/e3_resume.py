"""E3, part 2: a NEW program. Nothing in memory. Load the saved state and finish."""
import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver

from promo.graph import build

saver = SqliteSaver(sqlite3.connect("checkpoints.db", check_same_thread=False))
app = build(checkpointer=saver)
cfg = {"configurable": {"thread_id": "denver-e3"}}

print("found waiting at:", app.get_state(cfg).next)
app.update_state(cfg, {"approved_by": "category.manager"})
final = app.invoke(None, cfg)          # resume from the file
print("status:", final["status"])
for line in final["log"]:
    print("  -", line)
