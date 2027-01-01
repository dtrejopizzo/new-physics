# Batched readout
## Question
Can two parallel batches per bank preserve the finite power separation below three million pointers?
## Closing criterion
Exhibit a rational certificate or exclude all two-batch policies under SQ2202 assumptions. Failed searches alone leave this open.
## Starting point
[Sequential law](../phase-2202-sequential-budget/LAW.md). Feedback latency limits physical access.
## Status
CLOSED

**Outcome** Two rounds with four lanes per bank preserve the finite separation at a cap of 2810000 pointers under conditional channel bounds.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).

## Reading order
[Design](DESIGN.md), [background](bibliography/), [checks](checks/), [outputs](experiments/).
