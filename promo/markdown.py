"""Weekly markdown (discount) list, one small function per rule.

See docs/architecture.md. Each rule is a pure function so it can be tested alone.
"""


def margin(cost, price, pct):
    """Gross margin at a discount of `pct` percent, computed on the sale price (AC-1)."""
    sell = price * (1 - pct / 100)
    return (sell - cost) / sell
