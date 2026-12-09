---
title: "Weekly markdown engine — brief"
template: brief
version: 1.4.0
status: final
created: "2026-12-08"
updated: "2026-12-09"
sources:
  - legacy/markdown.py
  - tests/test_floor.py
  - CLAUDE.md
  - git history (7027fc3..c4ed01d)
---

# Weekly markdown engine — brief

## Executive summary

The weekly markdown list told stores to sell everything at 50% off for two years, often below cost. The arithmetic bug is fixed. The real cause remains: the pricing rules were never written where anyone would see them, and one of them, the house cap, exists only in code, with no recorded reason.

This work keeps the same list for store managers but gives each rule (the 22% margin floor, the 3-week stock minimum and the house cap) a written home and its own test. The merchant can read the rules, and developers can change one without breaking another.

v1 is done when every rule is written and tested, a new developer can change a rule from the repo alone, and Denver comes out as 20%, 20%, 19% and 10%.

## Problem

Every Monday, [`legacy/markdown.py`](../legacy/markdown.py) produces the store's markdown (discount) list. For two years it recommended **50% off every eligible product**. It checked the margin against the full list price instead of the discounted price, so every discount looked safe. At 50% off, SKU 49011038 in Denver sells for $1.745 against a $2.10 cost: a 35-cent loss on every unit, a margin of −20.3%.

The bug is fixed, but the cause is still there. The rules lived on a wiki nobody reads, and one of them was never written down:

| Rule | What it says | Where it lives today |
|---|---|---|
| **R1 — Margin floor** | Never take gross margin below 22% | Code, [`CLAUDE.md`](../CLAUDE.md), [test](../tests/test_floor.py) |
| **R2 — Minimum cover** | No markdown below 3 weeks of stock | Code, `CLAUDE.md` |
| **House cap** | At most 20% off with 6+ weeks of cover, 10% under 6 | Code only |

## Solution

Keep the same weekly list, with the same columns, read from the same table. What changes is where the rules live. Each rule gets one plain-language home in the repo and its own automated test, so a wrong discount fails a test before it reaches a shelf. The new code lives beside `legacy/`, which stays untouched until the new code gives the same answers.

## What makes it different

The alternative is what happened: fix the bug, move on, and trust that the next person remembers the rules. That failed for two years. This version makes the rules impossible to lose: written where developers and the merchant can read them, and checked by tests every time the code changes.

## Who it serves

- **Store managers** put the list on the shelves each Monday. Great looks like trusting the list without checking each price by hand.
- **The merchant or buyer** owns prices and margins. Great looks like every rule they care about written down where they can read it, and no sale below the floor.
- **The developers** change the code next. Great looks like changing one rule without breaking another, with a test telling them if they did.

## Success criteria

- **Floor holds:** no recommended discount takes margin below 22%, and a test proves it on every run.
- **Every rule written and tested:** R1, R2 and the house cap each have a written rule and their own test.
- **Handover works:** a new developer can change one rule using only the repo, with no meeting.
- **Known answer:** Denver comes out as 20%, 20%, 19%, 10%. SKU 60031122 gets 19%, not 20%, because the floor is tighter than the cap.

## Scope

**In v1:** the three rules written down and tested, and the list produced by new code that passes the same tests as the fixed script.

**Not in v1:**
- Changing the numbers themselves (22%, 3 weeks, 20%, 10%)
- A website or dashboard
- Connecting to real store systems instead of the 10-row database
- Rewriting `legacy/`, which stays as it is until the new code passes the same tests

## Vision

Once the rules are owned and tested, the merchant can change a number (say, the 20% cap) as a one-line change with a test, instead of a two-year-old mystery. [ASSUMPTION: the business will want to tune these numbers once their reasons are known.]

## Open questions

- **Why is the house cap 20% and 10%?** Unknown. The reason was never written down. Owner: the merchant. Revisit before anyone changes either number.
