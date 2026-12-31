# Projection transform
## Question
Can projected loss be computed from scalar record laws while retaining all tag and pointer dependence?
## Closing criterion
Derive an exact reduction, test boundary and singular cases, and certify truncation or identify a specific obstruction. No minimax ordering from transform error alone.
## Starting point
[PR2130H](../phase-2130-projected-replacement/LAW.md) shows the insufficiency of covariance.
## Status
CLOSED

**Outcome** Scalar slice laws recover projected risk with shared calibration. The retained angular and mask integrals remain unevaluated.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [screen](bibliography/), [proof](LAW.md), [checks](checks/), [results](experiments/).
