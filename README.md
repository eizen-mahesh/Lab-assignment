# Lab work: Claude Code + BMAD, and agentic AI

My completed work for two workshop exercise packs. The workshop's own guide documents are not included.

| Folder | Pack | What it is |
|---|---|---|
| [`promo-engine/`](promo-engine/) | Claude Code and BMAD | The weekly markdown script fixed by hand (Lab 1), planned with BMAD (Lab 2: [`docs/`](promo-engine/docs/)), rebuilt story by story (Lab 3: `promo/`), and tested (32 tests) |
| [`promo-agent/`](promo-agent/) | Agentic AI | A promotion agent on the OpenAI Agents SDK (Lab 1) and as a LangGraph with human approval (Lab 2), with 37 tests |
| [`RECORD_ANSWERS.md`](RECORD_ANSWERS.md) | Both | Every Record answer, the three-mode comparison table, and corrections to the guides |

The commit history of `promo-engine` shows the work in order: the broken script as found, the failing test, the fix, the BMAD documents, then each story.

## Run the tests

Both projects run offline. No API key is needed.

```
cd promo-engine
python3 -m venv .venv && .venv/bin/pip install pytest
.venv/bin/python -m pytest -q          # 32 passed
.venv/bin/python -m promo.markdown Denver
```

```
cd promo-agent
python3 -m venv .venv
.venv/bin/pip install openai-agents langgraph langchain-core "pydantic>=2" pytest langgraph-checkpoint-sqlite
.venv/bin/python -m pytest -q          # 37 passed
```

On an Intel Mac, add `"cryptography==48.0.1" --only-binary=cryptography` to the second install.
