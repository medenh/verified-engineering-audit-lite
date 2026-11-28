# Synthetic teaching fixture for static review; no external effects.


def can_accept_order(quantity, stock, safety_stock=2):
    return quantity > 0 and stock - quantity > safety_stock
