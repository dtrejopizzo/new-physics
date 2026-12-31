# Mask leakage
## Question
Can the occupied test tolerate imperfect preparation rotations and leakage of a nominally independent secret?
## Closing criterion
Certify a joint operating point and exhibit a leak defeating marginal-only validation or establish a converse. Otherwise stay open.
## Starting point
Reopen 1461-3 with a noisy private encoder.
## Status
CLOSED

**Outcome** A conditional leakage bound protects the test but one marginally independent bit can defeat it.

## Reading order
[Design](DESIGN.md), [coverage](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [output](experiments/).
