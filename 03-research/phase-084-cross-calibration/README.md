# Cross-axis calibration

## Question

Does a strict joint minimax separation persist with unknown offsets, gains and nonzero axis mixing at a common shot budget?

## Closing criterion

Require a uniform estimator bound with all calibration shots charged and a passive lower bound on the same parameter square. Test a failure of stationarity. If the comparison fails, retain the obstruction.

## Starting point

[CD5](../phase-083-correlation-disk/) leaves a rotation ambiguity when calibration uses only its own axis.

## Status

CLOSED

**Outcome** A calibrated risk gap survives bounded cross-talk on a smaller square, but preparation-dependent drift defeats it.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
