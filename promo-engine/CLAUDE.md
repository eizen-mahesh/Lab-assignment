# CLAUDE.md

Weekly markdown (discount) list for a grocery retailer. `legacy/markdown.py`
reads `data/promo.db` and prints SKU, store, weeks of cover and discount.

## Commands

- Tests: `python -m pytest` from the repo root, with `.venv` active
- Run for one store: `python legacy/markdown.py Denver`
- Rebuild the database: `python data/seed.py`

## Rules

- Gross margin is always computed on the DISCOUNTED price, never the list price.
- The margin floor is 0.22 and the minimum stock cover is 3 weeks.
- Never change `legacy/` and `promo/` in the same commit.
