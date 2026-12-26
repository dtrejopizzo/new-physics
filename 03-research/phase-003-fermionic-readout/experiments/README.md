# Calculations

Read the [design](../DESIGN.md) and [checks](../checks/) first. Retain numerical predictions, controls and errors here. Inputs are model parameters, independent of any fitted detector trace.

[readout.txt](readout.txt) contains the deterministic 2026-12-12 run with Python 3.9.6. Read the two exact finite distances, cross-method checks, mode coefficients and then the input-conditional count laws in order 11, 10, 01, 00. Both resolutions passed. A negative signed zero in the vacuum coincidence column comes from subtracting equal terms in floating point. The rank-one determinant is exactly zero. No clipping, failed runs, measured data or fitted parameters. See [interpretation](../ELECTRON-TEST.md).

[enclosure.txt](enclosure.txt) is the 2026-12-12 post-simulation precision run. The rational bounds passed the [decision rule](../DESIGN.md). See [rounding history](../ENCLOSURE.md) before using differences of the displayed probabilities.
