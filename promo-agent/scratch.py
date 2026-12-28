# scratch.py
from promo.graph import build

app = build()
cfg = {"configurable": {"thread_id": "denver-week-32"}}

state = app.invoke({"sku": "49011038", "store": "Denver"}, cfg)
print("depth:", state["depth"])
print("status:", state.get("status", "<not finished>"))
print("next node:", app.get_state(cfg).next)

# a human approves, and it resumes
app.update_state(cfg, {"approved_by": "category.manager"})
final = app.invoke(None, cfg)          # None = resume, do not restart
print("status:", final["status"])
for line in final["log"]:
    print("  -", line)
