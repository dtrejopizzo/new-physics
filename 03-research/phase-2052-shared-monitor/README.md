# Shared monitor
## Question
Can concurrent references certify both drift budgets with imperfect coupling, and what is the minimum equal per-sign cap for reference-only tests?
## Closing criterion
Match a worst-path protocol to a lower bound or identify residual resource slack. Require .95 clean acceptance and at most .01 false acceptance with 100000 signal uses.
## Starting point
[Paid calibration](../phase-2051-paid-coherence/LAW.md) leaves concurrent monitoring open.
## Status
CLOSED

**Outcome** Concurrent reference-only certification needs exactly 14109 probes per sign at ten percent gain mismatch and .996 survival.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [screen](bibliography/), [law](LAW.md), [checks](checks/), [results](experiments/).
