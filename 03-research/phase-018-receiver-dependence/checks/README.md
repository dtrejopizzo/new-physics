# Receiver checks

These local calculations test the [design](../DESIGN.md) using earlier calibrated formulas. Read the source before replaying and compare [saved results](../experiments/).

These original Python 3.9.6 standard-library programs need no network or data dependencies. Run from the phase directory in order.

1. `python3 -I -S -B -W error checks/receiver.py` runs the [integer enclosure](receiver.py) for the pulse, eight raw probabilities, supporting planes, effect box, both residuals, pointwise budgets, costs and 24-bit thresholds. Read [FOUR](../FOUR.md) and [PARITY](../PARITY.md) for the algebra and units.
2. `python3 -I -S -B -W error checks/independent.py` replays the [seed check and numerical recomputation](independent.py) using temporal quadrature, ordinary sine coefficients and direct allocations. [INDEPENDENT](../INDEPENDENT.md) gives the search limits and errors.
