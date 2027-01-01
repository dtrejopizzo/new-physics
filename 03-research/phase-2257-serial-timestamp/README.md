# Serial timestamp
## Question
How much phase resolution is lost when each bit of a time stamp requires an extra coherence interval?
## Closing criterion
Match upper and lower risk exponents allowing adaptive resolution, quantify the infinite-data floor and test a record-order counterexample. Leave unresolved any gap in constants or hardware.
## Starting point
[Coarse experiment](../phase-2256-decaying-phase-field/LAW.md).
## Status
CLOSED

**Outcome** Serial hold changes the Lipschitz risk exponent to 2/(3+log₂(1/h)) while retrospective timestamping restores 2/3.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [sources](bibliography/), [checks](checks/), [results](experiments/).
