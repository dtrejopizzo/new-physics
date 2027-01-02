# Balanced repair
## Question
Can a two-setting protocol with paid response calibration uniformly beat the fixed JS2650 receiver at 100000 trials even for biased estimates?
## Starting point
[Joint scores](../phase-2650-joint-scores/LAW.md).
## Closing criterion
Separate worst-case root mean squared trace distance on the full packet ball with a finite calibration budget, or report overlapping bounds. Test passive controls.
## Status
CLOSED

**Outcome** Two paid settings uniformly beat the fixed tilted receiver at 100000 shots even with bounded response mismatch.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).

## Reading order
[Design](DESIGN.md), [comparison](bibliography/), law, [checks](checks/), [output](experiments/), conclusion.
