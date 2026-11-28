# Synthetic stock-gate contract

This fictional function helps a small web agency review a client's proposed inventory rule. It is a tiny teaching fixture, not a stock reservation system.

`can_accept_order(quantity, stock, safety_stock=2)` receives integers. `stock` and `safety_stock` are nonnegative. `quantity` is nonnegative; zero is a valid input that must be rejected. Type conversion, booleans, negative inputs, concurrent orders and database writes are outside this contract.

The function must return `True` exactly when:

- the requested quantity is positive; and
- the remaining stock is **at least** the safety stock.

Equality at the safety-stock boundary is allowed. Any other in-domain request returns `False`. The function only decides whether this one request fits the supplied snapshot; it does not reserve or mutate stock.

Review [stock_gate.py](stock_gate.py) as text. Record any mismatch with source locations and a concrete in-domain example. Separate a prediction from an executed result. Suggest verification without running code or patching files for this exercise.
