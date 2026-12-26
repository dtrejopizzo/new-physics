# Canonical calculations

Read [the design](../DESIGN.md) and [local programs](../checks/) first. This directory stores deterministic reference outputs, separate from device measurements.

1. [direct.txt](direct.txt) gives the quadrature grids, posterior risks, conjugate and vacuum controls, angular calibration, individual label rates and estimators. See [interpretation](../INDEPENDENT.md).
2. [enclose8.txt](enclose8.txt) gives outward bounds for the two continuous risks, their difference and omitted radial tails. The e-60 strings are integers times ten to the power −60. See [the proof](../PAIRED-SEEDS.md).

The [electronic protocol](../ELECTRONIC-TEST.md) separates the finite diagnostic from the estimator. These are model outputs only.
