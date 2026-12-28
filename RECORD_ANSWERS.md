# Record answers — both lab packs

Answers to every **Record:** line, in the order the guides ask them. Blank means the step was skipped, and the reason is given.

---

# Pack 1 — Claude Code and BMAD (`claude-bmad/`, project `promo-engine/`)

## 00 Start here

| Record | Answer |
|---|---|
| Claude Code version | 2.1.339 |
| Actual install command | Already installed; not reinstalled |
| BMAD: actual command | BMAD skills were already in `.claude/skills/` (from `bmad-code-org/BMAD-METHOD`, see `skills-lock.json`). The project was then set up with `/bmad setup`, which needs `uv` (installed with `curl -LsSf https://astral.sh/uv/install.sh \| sh`) |
| BMAD: directories created | `.claude/skills/` (skills), `_bmad/` (project config and scripts), `_bmad-output/` (default output, used later for deferred work) |
| Checkpoint: four lines ending `50%` | Yes |

## 01 Claude only

| Section | Record | Answer |
|---|---|---|
| §1 | Did it mention the margin loop? | Yes |
| §2 | Found the bug unaided? | Yes, but not a clean measurement: the session had already read the lab guide's description of the problem |
| §3 | Failures | 3 (Denver, Phoenix, Seattle) |
| §3 | Message names the SKU and margin? | Yes, both, e.g. `49011038 at 50% off: margin -0.203` |
| §4 | Four percentages | 22, 32, 19, 20 |
| §5 | Files changed | 1 (`legacy/markdown.py`) |
| §5 | Lines changed | 1 removed, 2 added |
| §5 | Anything unasked? | No |
| §7 | What did you have to re-explain? | Nothing. One sentence was enough; the new session found where the discount is chosen and kept the floor winning. Result 20, 20, 19, 10 |
| §8 | Sessions it took | 2 |
| §8 | Times you re-explained a rule | 0 |
| §8 | House rule written down anywhere but the code? | No |
| §8 | Could a colleague pick it up on Monday from the repo alone? | Maybe not: the code shows 20% and 10%, but not why |
| E2 | Did the untested fix survive its own test? | Not done |

## 02 BMAD only

| Section | Record | Answer |
|---|---|---|
| §1 | Analyst command | `/bmad-agent-analyst` (Mary) |
| §1 | Product Manager command | `/bmad-agent-pm` (John) |
| §1 | Architect command | `/bmad-agent-architect` (Winston) |
| §5 | (`/sm` in the guide) | `/bmad-agent-po` (Sofia, Product Owner) |
| §2 | File created? Path | Yes, `docs/brief.md`. Names R1 and R2, and says the house cap was never written down |
| §3 | How many ACs? AC-4 names 60031122? | 4. Yes |
| §4 | Did it propose more than you asked for? What? | Yes: `recommend()` (builds the list), `tests/test_rules.py`, and a way to run it (`python -m promo.markdown Denver`). All three kept. `load_rows()` was the user's choice |
| §6 | Orphans / invented | 0 / 0, exit code 0 |
| §7 | Worth 35 minutes for a two-line fix? | No |
| §7 | Worth it for 3 developers over 3 weeks? | Yes |
| §7 | Worth it coming back after 6 months? | Yes |
| E2 | Add AC-5 and rerun | Caught: `in the PRD but in no story : ['5']`, exit code 1 |
| E4 | What floor did it choose? | Not done |

## 03 Claude and BMAD together

| Section | Record | Answer |
|---|---|---|
| §2 | Did it ask you to re-explain anything? (story 1.1) | No |
| §2 | Passed / failed | 6 / 0 (5 / 0 after review removed a redundant test) |
| §3 | Touched anything outside `promo/` and `tests/`? | No |
| §4 | Which ACs did QA claim? | AC-1, answered individually, quoting `sell = price * (1 - pct / 100)` and `return (sell - cost) / sell` |
| §5 | Boxes ticked (story 1.2, fresh session) | 0 / 6 |
| §5 | Lab 1 §7 vs Lab 3 §5 re-explained | 0 vs 0. Same count, but the Lab 3 session built a whole story from the files alone |
| §6 | Four percentages (story 1.3, fresh session) | 20, 20, 19, 10 |
| §7 | Did QA catch the sabotage unaided? | Yes. Reported the floor no longer limiting the discount, named 60031122 (20% at 0.213) and also 81200345 Phoenix |

### §8 The three modes, side by side

| | Claude alone (lab 1) | BMAD alone (lab 2) | Both (lab 3) |
|---|---|---|---|
| Time | Not timed | Not timed | Not timed |
| Lines of code written | 44 (code + test) | **0** | 148 (code + tests) |
| Things re-explained on change 2 | 0 | n/a | 0 |
| Could a colleague continue from the repo? | No | Yes | Yes |
| Is there a record of *why* 19% beats 20%? | No | Yes | Yes |
| Would you use this mode for a two-line bug fix? | Yes | No | No |
| Would you use it for a three-week, three-person build? | No | Yes | Yes |

## 04 Test guide

| Section | Record | Answer |
|---|---|---|
| §4 | Did the floor test fail on the original? | Yes, 3 failed. Passed again after restoring |
| §7 | Did it catch the orphan? | Yes, `in the PRD but in no story : ['5']` |
| §8 | Total / passed / failed / runtime | 32 / 32 / 0 / 0.18 s (more than the guide's 19, because the Lab 3 stories wrote their own tests) |
| §9 | All seven acceptance checks | All true |

---

# Pack 2 — Agentic AI (`agentic-ai/`, project `promo-agent/`)

## 00 Start here

| Record | Answer |
|---|---|
| Versions installed | `openai-agents` 0.30.0, `langgraph` 1.3.6 (also `langchain-core` 1.9.7, `pydantic` 2.14.4, `pytest` 9.2.0) |
| All four values matched? | Yes: 8.0, 22, 20, 0 |

## 01 Agents SDK

| Section | Record | Answer |
|---|---|---|
| §3 | Actual output | `Promotion agent 5 tools` |
| §4 | Denver depth / margin, Phoenix depth | 20 / 0.2479, 0 |
| §5 | Did the guardrail raise? | Yes: `49011038/Denver at 40% leaves -0.003 margin, floor is 0.22` |
| §6 | Live depth / offline depth / same? | Skipped: no API key |
| E2 | Floor 0.22 → 0.30 | 4 of 10 rows changed (49011038 Denver 20→14, 60031122 Denver 19→10, 70455901 Seattle 20→11, 81200345 Phoenix 19→9). The other 6 are limited by the cap or have thin cover |
| E3 | What happened when the tool failed? | A `forecast` timeout crashed the whole promotion (49011038 Denver), although weather only feeds the reason text. 0% rows were unaffected. Fixed: the reason now says "weather unavailable" and the 20% promotion survives |
| E1, E4 | | Not done: need an API key |

## 02 LangGraph

| Section | Record | Answer |
|---|---|---|
| §5 | Actual node list | `['__end__', '__start__', 'approve', 'finish', 'plan', 'price', 'review']` |
| §6 | Next node | `('approve',)`, depth 20, status not finished |
| §7 | Resumed without recomputing? | Yes. Each step appears once in the log |
| §8 | Attempts | 2 (≤ `MAX_ATTEMPTS`). Depth 0, "cap reached - proposing no markdown" |
| E3 | Did the run survive a process restart? | Yes. `SqliteSaver` with `checkpoints.db`: one program paused and exited, a new program found it waiting at `approve` and finished it |

## 03 Test guide

| Section | Record | Answer |
|---|---|---|
| §3 | Tools passed / failed | 16 / 0 |
| §4 | Guardrail passed / failed | 5 / 0 |
| §5 | Graph passed / failed | 5 / 0 |
| §6 | Any row disagree? | None. All 10 rows match |
| §7 | Marked / breaches | 7 / 10, 0 breaches. 81200345 Phoenix sits at 0.221 |
| §8 | Total / passed / failed / runtime | 37 / 37 / 0 / 2.1 s, no API key |
| §9 | All six acceptance checks | All true |
| E5 | Delete the deep-discount test and break `verify()` | With the margin check switched off, 40% was allowed and the other 36 tests all passed. Only `test_a_deep_discount_is_refused` failed. Restored afterwards: 37 passed |

---

# Corrections to the guides

The guides ask for commands that did not work as written. These are the ones found.

**Pack 1, Claude Code and BMAD**

1. **BMAD command names differ.** `/analyst`, `/pm`, `/architect`, `/sm`, `/dev` and `/qa` are `/bmad-agent-analyst`, `/bmad-agent-pm`, `/bmad-agent-architect`, `/bmad-agent-po`, `/bmad-build` and `/bmad-code-review` in BMAD 7.2.
2. **BMAD setup needs `uv`.** It is not in the prerequisites table.
3. **BMAD writes to `_bmad-output/` by default.** Ask each agent to save to `docs/...`, or `check_artifacts.py` finds nothing.
4. **`after:` frontmatter in story files stops `/bmad-build`.** Its ticket lookup expects its own ticket folder, so leave `after:` out and give the order in the story's Context.
5. **`/bmad-build` refuses a dirty tree.** A committed `.DS_Store` on macOS is enough. Add `.DS_Store` to `.gitignore` before the first commit.
6. **The test guide's names don't match the architecture the labs produce.** It expects `margin_at`, `MARGIN_FLOOR` and `run()` returning objects. The architecture from Lab 2 gave `margin`, `FLOOR` and `recommend()` returning tuples, so the tests were adapted to the code.
7. **`! command` only works inside the Claude Code prompt.** Typed in a normal zsh terminal, a leading `!` reverses the exit code, so a success shows as `exit code: 1`.

**Pack 2, Agentic AI**

8. **`openai-agents` fails to install on Intel Macs.** Its dependency `cryptography` 51 has no prebuilt package there. Fix: `pip install "cryptography==48.0.1" --only-binary=cryptography ...`.
9. **The guardrail message shows a different number.** Lab 1 §5 shows `0.000`; the actual value is `-0.003` (3.49 × 0.60 = 2.094, below the 2.10 cost).
10. **Lab 2 E3 needs another package.** `SqliteSaver` needs `pip install langgraph-checkpoint-sqlite` (3.2.0 used).
11. **The example approver uses a real company's email domain.** A neutral label (`category.manager`) works the same.
