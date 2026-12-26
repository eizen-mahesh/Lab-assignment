"""Weekly markdown (discount) list, one small function per rule.

See docs/architecture.md. Each rule is a pure function so it can be tested alone.
"""


def margin(cost, price, pct):
    """Gross margin at a discount, computed on the sale price (AC-1).

    `pct` is a whole percent (50 means 50% off, not 0.5). Callers pass 0 to 50.
    Returns a fraction: 0.398 means 39.8% margin.
    """
    sell = price * (1 - pct / 100)
    return (sell - cost) / sell
