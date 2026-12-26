# Phase 021 · Finite probes

## Question

How many additional coherent positive-band probes, at what calibration accuracy and incident cost, suffice to rule out a specified reconstruction gain on the original code?

## Closing criterion

For normalized coherent preparations in a fixed positive frequency band, give an explicit finite probe and accuracy bound with incident resource accounting ruling out the phase 020 witness gain or a smaller target, with a controlled extension to any positive gain threshold. Alternatively give a rigorous obstruction within the declared model. Distinguish exact equality from finite tests, quantify stability or instability, and test the corresponding spatial mechanism. A density argument without resource control, a finite grid, or a bound that supposes an unobserved success flag is insufficient. The minimum number must be reported as open if only sufficiency is obtained.

## Starting point

12 December 2026. [MA1–MA4](../phase-020-fixed-marginals/APERTURE.md) prove ideal uniqueness and qualitative convergence for increasing dense spaces. [MG1–MG5](../phase-020-fixed-marginals/COUPLING.md) give a strict two-orbital counterexample. The [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) now requires finite controls with conditioning and error.

## Status

CLOSED

**Outcome** Every finite temporal calibration leaves some gain, yet finite tests can exclude any prescribed positive gain, while six exact spatial probes can fix precision without fixing the law.

**PROVED FO1–FO4, FT5, FS2, FS6.** Calibration of the same two histograms beyond the code has different implications for the [temporal](OBSTRUCTION.md) and [spatial](SPATIAL.md) records. **NUMERICAL FT4.** Eleven temporal settings at the stated tolerances limit gain to less than 0.771 percent. **CONDITIONAL FN3.** The [incident budget](PREPARATION.md) is impractical and requires access beyond the diluted register. These are sufficient counts.

## Reading order

1. [Design](DESIGN.md) and [literature](bibliography/).
2. [Exact finite-list obstruction](OBSTRUCTION.md) and [lower bound on incident cost](SHOTS.md).
3. [Finite transfer to risk](TRANSFER.md) and [normalized preparations with sampling](PREPARATION.md).
4. [Seven-word implementation test](PARENT.md) and [spatial comparison](SPATIAL.md).
5. [Checks](checks/) and [outputs](experiments/).
6. [Final decision and next dependency](FINAL-MEMO.md).
