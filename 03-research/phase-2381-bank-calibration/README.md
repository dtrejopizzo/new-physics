# Bank calibration
## Question
Can crossed bank assignment tolerate arbitrary static lane phases within 100000 total preparations?
## Closing criterion
Remove common bank offsets without pilots. Test arbitrary lane offsets with charged references, forced risk below .04 and each delay error below .00001 or record the gap.
## Starting point
[2380](../phase-2380-sliding-cycle/LAW.md) route 6 reopened by controllable lane assignment.
## Status
CLOSED

**Outcome** Row switching cancels common offsets and local references tolerate static lane disorder within 99960 preparations.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [screen](bibliography/), [law](LAW.md), [checks](checks/), [results](experiments/).
