# Global phase stream
## Question
Can compatible interleaved counters beat all collective contiguous signal/reference allocations for global contrast without lock or resets?
## Closing criterion
Separate worst-case half-circle failure probabilities at equal total cell count, or retain an open comparison if the bounds overlap. No conditioning away silent runs.
## Starting point
[Local contrast](../phase-2224-hidden-phase-information/LAW.md). Keep its transition probabilities but remove resets and nominal lock.
## Status
CLOSED

**Outcome** Interleaved counters beat every predetermined single cut for global half-circle risk on the same correlated stream without resets.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [screen](bibliography/), [checks](checks/), [results](experiments/).
