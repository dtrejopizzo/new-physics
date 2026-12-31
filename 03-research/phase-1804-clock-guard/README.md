# Phase 1804 · Clock guard
## Question
Can a guarded static chain tolerate cumulative clock mismatch without losing the 100000-shot phase separation?
## Starting point
[1803](../phase-1803-private-sign-reset/) restricts absolute timing error. Test frequency robustness for pillar IV.
## Closing criterion
Certify joint risk below .01 and separate risk above 1 for at least .001 fractional period mismatch. Test adversarial line displacements.
## Status
CLOSED

**Outcome** A larger spectral grid tolerates accumulated common drift but independent line errors can refocus the endpoint.

## Reading order
[Design](DESIGN.md), [screen](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [output](experiments/).
