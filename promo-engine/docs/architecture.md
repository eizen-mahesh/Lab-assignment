---
title: "Weekly markdown engine — architecture"
template: arch-spine
version: 1.0.0
status: final
created: "2026-12-09"
updated: "2026-12-09"
sources:
  - docs/brief.md
  - docs/prd.md
  - legacy/markdown.py
  - tests/test_floor.py
  - data/seed.py
  - CLAUDE.md
---

# Weekly markdown engine — architecture

## Table of Contents

- [Context and inherited invariants](#context-and-inherited-invariants) — what this builds
- [Design paradigm and boundaries](#design-paradigm-and-boundaries) — one function per rule
- [Invariants and decisions](#invariants-and-decisions) — AD-1 to AD-4
- [Consistency conventions](#consistency-conventions) — names, output, commits
- [Stack](#stack) — Python, sqlite3, pytest
- [Structural seed and operations](#structural-seed-and-operations) — files
- [Capability map](#capability-map) — stories to functions
- [Explicitly deferred decisions](#explicitly-deferred-decisions) — what waits

## Context and inherited invariants

Builds the four acceptance criteria in the [PRD](prd.md#acceptance-criteria): margin on the sale price (AC-1), the 22% floor (AC-2), the 3-week minimum cover (AC-3) and the house cap (AC-4). The [brief](brief.md) explains why. The job is small, so this document is too: one module, small pure functions, no framework.

## Design paradigm and boundaries

One module of small pure functions, one per rule, with a thin edge for input and output.

| Function | Does | AC |
|---|---|---|
| `margin(cost, price, pct)` | Gross margin at a discount, on the sale price | AC-1 |
| `eligible(cover)` | True when cover is 3 weeks or more | AC-3 |
| `cap(cover)` | 20 when cover is 6 weeks or more, else 10 | AC-4 |
| `best_discount(cost, price, cover)` | Largest whole-percent discount up to the cap that keeps margin at 0.22 or more; 0 if none | AC-2, AC-4 |
| `load_rows(store)` | Reads one store's rows from `data/promo.db` | edge |
| `recommend(store)` | Skips ineligible items and returns one recommendation per eligible item | AC-2, AC-3, AC-4 |

```mermaid
flowchart LR
  db[("data/promo.db")] --> load["load_rows()"] --> rec["recommend()"]
  rec --> eligible["eligible()"]
  rec --> best["best_discount()"]
  best --> cap["cap()"]
  best --> margin["margin()"]
```

## Invariants and decisions

### AD-1 — One pure function per rule [ADOPTED]
- **Binds:** all
- **Prevents:** a rule that can only be tested through the database or the whole list
- **Rule:** `margin`, `eligible`, `cap` and `best_discount` take only numbers and return only numbers or booleans. They do not read files or print.

### AD-2 — The database read lives in the same module [ADOPTED]
- **Binds:** all
- **Prevents:** a separate database layer for one query
- **Rule:** `load_rows(store)` in `promo/markdown.py` is the only function that opens `data/promo.db`, using Python's built-in `sqlite3`.

### AD-3 — The floor wins over the cap [ADOPTED]
- **Binds:** stories 1.2, 1.3
- **Prevents:** applying the cap after the floor search and getting 20% for 60031122 in Denver
- **Rule:** `best_discount` searches whole percents from 0 up to `cap(cover)` and keeps the largest that passes the floor.

### AD-4 — `legacy/` stays untouched until the new module passes the same tests [ADOPTED]
- **Binds:** all
- **Prevents:** losing the known-good script before its replacement is proven
- **Rule:** the floor test runs against both `legacy.markdown` and `promo.markdown`. One more test checks that Denver gives 20, 20, 19, 10.

## Consistency conventions

| Concern | Convention |
|---|---|
| Discounts | Whole percents, 0 to 50 |
| Margin | A fraction (0.22), computed on the sale price |
| Output line | `sku store cover pct%`, the same as `legacy/` |
| Commits | Never change `legacy/` and `promo/` in the same commit ([CLAUDE.md](../CLAUDE.md)) |

## Stack

| Name | Version |
|---|---|
| Python | 3.13 (as installed in `.venv`) |
| sqlite3 | Python standard library |
| pytest | 9.2 |

No framework, no config system, no other dependencies.

## Structural seed and operations

```
promo/
  __init__.py
  markdown.py      all functions above
tests/
  test_floor.py    runs against legacy and promo
  test_rules.py    one test per rule, plus Denver 20/20/19/10
legacy/markdown.py unchanged
```

Run as `python -m promo.markdown Denver`. No deployment, no environments: it runs on one machine, like the script it replaces.

## Capability map

| Story (from the PRD) | Functions | Decisions |
|---|---|---|
| 1.1 — Margin function | `margin` | AD-1 |
| 1.2 — Recommendation | `eligible`, `best_discount` (floor), `load_rows`, `recommend` | AD-1, AD-2, AD-4 |
| 1.3 — House cap | `cap`, cap limit in `best_discount` | AD-3 |

## Explicitly deferred decisions

- **Retiring `legacy/`:** after the new module passes the same tests. Owner: the team. Revisit once story 1.3 is done.
- **Command-line options** (other stores, other databases): none needed for v1.
- **Changing the rule numbers:** out of scope; waits on the open question in the [brief](brief.md#open-questions).
