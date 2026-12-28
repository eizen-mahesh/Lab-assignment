---
title: "Weekly markdown engine — PRD"
template: prd-epic
version: 1.2.0
status: final
created: "2026-12-09"
updated: "2026-12-09"
sources:
  - docs/brief.md
  - legacy/markdown.py
  - tests/test_floor.py
---

# Weekly markdown engine — PRD

## Table of Contents

- [Context](#context) — why, who, what is out
- [Acceptance criteria](#acceptance-criteria) — AC-1 to AC-4
- [Journeys and flows](#journeys-and-flows) — the Monday list
- [Rules, edge cases and failure modes](#rules-edge-cases-and-failure-modes) — boundaries and the 0% case
- [Chunky story slice map](#chunky-story-slice-map) — three stories, every AC covered
- [Open questions](#open-questions) — why 20% and 10%

## Context

The weekly markdown list recommended 50% off everything for two years, often below cost. The [brief](brief.md) explains why and who depends on the list. This PRD says what "done" means, as four acceptance criteria a test can check.

**Readers:** store managers, the merchant and the developers ([brief: who it serves](brief.md#who-it-serves)).

**Out of scope:** changing the numbers (22%, 3 weeks, 20%, 10%), a dashboard, real store systems, and rewriting `legacy/`.

## Acceptance criteria

- **AC-1 — Margin on the sale price:** The markdown engine shall compute gross margin on the discounted price, never the list price.
- **AC-2 — Margin floor:** IF a discount would leave gross margin below 0.22, THEN the markdown engine shall not recommend that discount.
- **AC-3 — Minimum cover:** IF stock cover is under 3 weeks, THEN the markdown engine shall make no recommendation for that item.
- **AC-4 — House cap:** The markdown engine shall cap the discount at 20% when cover is 6 weeks or more, and at 10% under 6 weeks. Where the margin floor allows less than the cap, the floor wins: SKU 60031122 in Denver must come out at 19%, not 20%.

## Journeys and flows

**UJ-1 — The store manager gets a list they can trust.** On Monday, the manager runs the list for Denver. Each item with at least 3 weeks of cover gets the largest discount that keeps margin at 22% or more, within the house cap. Denver comes out as 49011038 20%, 51200477 20%, 60031122 19%, 70455901 10% (AC-1 to AC-4). The manager puts the list on the shelves without checking each price by hand.

## Rules, edge cases and failure modes

| Case | What the list does | AC |
|---|---|---|
| Cover exactly 3.0 weeks | Can be discounted, capped at 10% | AC-3, AC-4 |
| Cover exactly 6.0 weeks | Capped at 20% | AC-4 |
| Floor allows less than the cap | The floor wins (60031122 Denver: 19%) | AC-2, AC-4 |
| No discount keeps margin at 22% or more | Item is listed at 0%, so the manager can see it was checked | AC-2 |
| Cover under 3 weeks | Item is left off the list | AC-3 |

## Chunky story slice map

| Story | Outcome | Covers |
|---|---|---|
| **1.1 — Margin function** | A pure function gives margin at a given discount, with its own tests | AC-1 |
| **1.2 — Recommendation** | The list respects the floor and minimum cover | AC-2, AC-3 |
| **1.3 — House cap** | The cap applies, and the floor still wins | AC-4 |

**Coverage:** AC-1 → 1.1 · AC-2 → 1.2 · AC-3 → 1.2 · AC-4 → 1.3. No AC is uncovered.

## Open questions

- **OQ-1 — Why 20% and 10%?** The reason for the house cap was never written down. Owner: the merchant. Needed before anyone changes either number; blocks no AC.
