from promo import tools
from promo.agent_sdk import propose_offline, verify
from promo.tools import CATALOGUE


def test_ten_campaigns(capsys):
    rows, breaches, marked = [], 0, 0
    for sku, store in CATALOGUE:
        p = verify(propose_offline(sku, store))
        if p.discount_pct:
            marked += 1
            if tools.margin_at(sku, store, p.discount_pct) < tools.MARGIN_FLOOR:
                breaches += 1
        rows.append((sku, store, p.stock_cover_weeks, p.discount_pct,
                     round(p.margin_after, 3)))

    with capsys.disabled():
        print("\n  SKU        STORE     COVER  DEPTH  MARGIN")
        for r in rows:
            print("  %-10s %-9s %5.1f %5d%%  %.3f" % r)
        print("  %d of %d marked down, %d floor breaches"
              % (marked, len(rows), breaches))

    assert breaches == 0
    assert marked == 7          # three rows have cover under 3 weeks
