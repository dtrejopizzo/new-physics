# Phase 020 · Fixed marginals

## Question

How much of the reconstruction gain survives if every reported pair must preserve both calibrated rotor marginals for every logical state, at the same yield, visibility, null and off budget?

## Closing criterion

Give a sharp bound or a converging necessary and sufficient characterization with recovery for the original joint output alphabet. Decide whether its unrestricted coupling can improve strictly on the adjacent rotor under exact marginal calibration or prove an obstruction. Treat every logical state, the whole countable spectrum and the continuous coordinates. A change in marginal effects, hidden flags, or a finite-grid improvement alone is inconclusive. Retain any unresolved weaker or stronger variants separately.

## Starting point

12 December 2026. [RD5](../phase-019-optimal-reconstruction/TRADEOFF.md) imposes one event. The [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) now requires both marginal operator measures. The [original output](../phase-012-joint-register/JOINT-TARGET.md) includes a shared weight.

## Status

CLOSED

**Outcome** On the two-orbital code a calibrated change of correlations strictly improves reconstruction, while the full ideal aperture calibration fixes the rotor uniquely.

**PROVED ML1–ML6, MA1–MA4.** A sharp characterization with recovery is available for the restricted problem. Increasing dense calibration spaces exhaust the gain in the ideal aperture problem.

**NUMERICAL MG4, MY6.** Under both conditional marginal constraints the best coefficient lies between 1909.54567 and 2104.63003.

## Reading order

1. [Design](DESIGN.md) and [literature](bibliography/).
2. [Paired construction and experiment](COUPLING.md) and [numerical proof](CERTIFICATE.md).
3. [Energy and angular converse](CONVERSE.md).
4. [Exact optimization](OPTIMIZATION.md) and [approximation with recovery](RECOVERY.md).
5. [Full aperture and increasing spaces](APERTURE.md) and [modular control](SPATIAL.md).
6. [Checks](checks/) and [outputs](experiments/).
7. [Final decision](FINAL-MEMO.md).
