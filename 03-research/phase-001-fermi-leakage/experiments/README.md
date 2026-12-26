# Finite calculations

Read the [design](../DESIGN.md), then the [local checks](../checks/) and their preserved outputs. These are test cases of the stated model. No measured data are present.

## Record check

[001-1 and 001-2](../../../05-meta-and-planning/ROUTES-INDEX.md) supply the target identities. A search of the record and context for earlier finite cases and sign-pattern quadrature found no archived data. This test reproduces selected formulas, without reopening the analytic routes. See the [precedents](../bibliography/).

## Run on 2026-12-12

[Saved stdout](leakage.txt) from [the script](../checks/leakage.py). **NUMERICAL N1.** All 153 discrete polynomial examples, 459 exact rational transform comparisons and 24 binary64 amplitude tests passed. For W = N = 64 the 16-panel estimates through x = 8192 are 0.00034074 (block signs) and 0.00000035764 (alternating signs). These are dimensionless weights. The monotone endpoint comparisons including the omitted tail are approximately [0.00033518, 0.00034642] and [0.00000035152, 0.00000037913]. The last column bounds the tail alone. Rounding is to nearest for display. See [protocol](../DESIGN.md) for precision and slack. No tolerance changes or failed cases. These tests do not certify the asymptotic limit.
