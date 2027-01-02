# Causal combiner
## Question
Can a causal output combiner with occupied ports and imperfect reset preserve the finite tagged separation?
## Closing criterion
Account for combiner delay, signal overlap, background counts and occupied reset faults on both sides. Require tagged risk below .001, hidden risk above .0015 and both witness errors below .002.
## Starting point
[2350](../phase-2350-delay-reset/LAW.md) route 1 reopens with finite convolution; its reset route reopens with a mixed dump.
## Status
CLOSED

**Outcome** Finite causal mixing and reset occupancy up to 10^(-5) retain tagged risk below .001 versus hidden risk above .001576.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [screen](bibliography/), [law](LAW.md), [checks](checks/), [results](experiments/).
