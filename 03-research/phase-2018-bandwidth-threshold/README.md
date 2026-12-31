# Bandwidth threshold
## Question
How does calibrated ray risk scale when the rms gate bandwidth approaches its minimum?
## Closing criterion
Require matching minimax orders including variable caps or a counterexample to consistency above the threshold. A fixed-cap upper bound alone leaves the phase open.
## Starting point
[Fixed pilot](../phase-2017-calibrated-rate/LAW.md) left gate resources unpriced.
## Status
CLOSED

**Outcome** Consistency holds exactly when N times squared clipped excess bandwidth energy diverges. At excess at most 1/25 and up to 100000 attempts worst expected ray loss exceeds 0.29.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).

## Reading order
[Design](DESIGN.md), [screen](bibliography/), [checks](checks/), [output](experiments/).
