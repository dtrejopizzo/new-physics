# Phase 1826 · Balanced compressions
## Question
Can intermediate pooling beat 5/9 when every missed block has equal branch diagonals and equal cross singular values?
## Starting point
[1825](../phase-1825-pooling-window/) leaves intermediate contractions open. This class includes fractional balanced planes and scalar dilution.
## Closing criterion
Prove a uniform exclusion or give a physical counterexample. If only the relaxation fails, isolate the failure and keep the physical question open.
## Status
CLOSED

**Outcome** Balanced pooled planes retain at most 55.4 percent per axis on average, below the independent 5/9 benchmark.

## Reading order
[Design](DESIGN.md), [screen](bibliography/), [proof](BALANCED-BOUND.md), [checks](checks/), [output](experiments/).

[Physical trace](PHYSICAL-TRACE.md) excludes the candidate. This left the balanced problem open.

[Reverse transitions](REVERSE-TRANSITIONS.md) excludes one fractional plane per site at arbitrary batch size. [Final proof](FINAL-MEMO.md) covers both fractional planes. General unequal blocks remain open.
