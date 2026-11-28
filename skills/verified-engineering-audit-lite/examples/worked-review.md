# Worked static review: stock-gate boundary

**Method:** source reading and arithmetic against [the supplied contract](contract.md). The function and tests below were **not executed**. This is one fictional review, not an evaluation score or production finding.

## Supported contract mismatch

[stock_gate.py, line 5](stock_gate.py#L5) uses `stock - quantity > safety_stock`. The contract allows remaining stock equal to the safety stock, which requires the comparison to include equality.

For `quantity=2`, `stock=4`, `safety_stock=2`, the request is positive and leaves exactly 2 items. The contract therefore expects `True`. The source instead evaluates the remaining-stock comparison as `2 > 2`, predicting `False`. This is a static, in-domain mismatch at the boundary.

The finding is limited: it does not imply that every request fails, that stock changes, or that a live checkout is affected. No callers or deployed application were supplied.

## Predicted cases to verify

| In-domain input `(quantity, stock, safety_stock)` | Contract result | Result predicted from source | Purpose |
|---|---|---|---|
| `(2,4,2)` | `True` | `False` | Equality boundary; supported mismatch |
| `(1,4,2)` | `True` | `True` | Positive request above the boundary |
| `(3,4,2)` | `False` | `False` | Remaining stock below the boundary |
| `(0,4,2)` | `False` | `False` | Zero quantity is rejected |

These are proposed checks with statically predicted results, **not pass/fail test records**.

## Proposed repair and verification

A narrowly scoped candidate change is to include equality in the remaining-stock comparison. It has not been applied. Before calling a fix verified, an authorized developer would execute the boundary and contrasting cases, compare the results with the contract, and inspect the actual caller's input validation and stock snapshot assumptions.

Negative values, non-integer inputs, booleans, concurrent orders, database writes and real inventory reservations were outside the supplied contract. No conclusion about those behaviors, overall application readiness or security certification follows from this review.
