# Phase 1755 · Drifting aperture risk
## Question
Can a drifting aperture clock achieve lower finite Bayes squared error than every ideal disjoint-pair protocol within 100000 slots?
## Starting point
[1754](../phase-1754-calibrated-aperture/) only controls scores. Test an explicit estimator.
## Closing criterion
Separate integrated risk bounds for a continuous disk prior or report overlap. Exclude oracle estimators.
## Status
CLOSED

**Outcome** A bounded-drift aperture clock beats ideal disjoint pairs in finite disk Bayes risk for specified priors.

## Reading order
[Design](DESIGN.md), [screen](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [output](experiments/).
