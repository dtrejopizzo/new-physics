# Retained computations

Read the [design](../DESIGN.md), then the [check programs](../checks/). This folder records their outputs for the aperture model. There are no experimental measurements or fitted inputs.

## Rejected calculations on 2026-12-12

- Initial threshold implementation stopped at the branch-selection check. At the chosen a, the upper cap on the losing branch was a itself. Requiring a trial to beat that cap by a strict amount was unjustified. Use an intermediate threshold and a negative optimized threshold objective for the losing branch.
- With the extra check at 1.18 the separation test rejected the putative retained success 0.68280744 against 0.66873421 free. This violates set inclusion. The first sea moment had used $(1+t)M(t)$ instead of $(1+t)M(t)/2$, which would give unit occupation for a constant aperture function instead of one half. It doubled the mean sea from about 0.18157 to 0.36314. The free formula uses a difference and never reads that moment. Fixed the normalization, moved the diagnostic threshold to 1.07 inside the corrected gap between branches, and required independent quadrature for the mean and both full count tables. Both earlier outputs are invalid and excluded from the accepted runs.

## Accepted outputs on 2026-12-12

1. [certificate.txt](certificate.txt) records outward intervals from [certificate.py](../checks/certificate.py), including exact trial parameters, residual norms scaled by 10^18, score bounds and count probabilities. See [proof and units](../SPECTRAL-CHECK.md). Read each pair of endpoints inclusively.
2. [independent.txt](independent.txt) records the [separate quadrature](../checks/independent.py). Each setting lists the + and − preparations in order with columns 11, 10, 01, 00. Both meshes passed, including the mean sea check. Finite rotations, a flat control and label reversal are diagnostics.

Run details and seeds are in [checks](../checks/). The saved runs used CPython 3.9.6, arm64 macOS, isolated imports and warnings treated as errors.
