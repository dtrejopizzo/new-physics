# Calibration outputs

Deterministic outputs of [local calculations](../checks/) for the [phase design](../DESIGN.md). Read the corresponding derivation and program before each output. No device observations.

## Reading order

1. [Search and separation](separate.txt) gives the retained parameters, scaled sector and probe tables and eigenvalue intervals in units of 10 to the power −15.
2. [Recovery](recover.txt) compares the base cubics, two-axis reconstruction, exact Grams, two visibility settings and the threshold signs.
3. [Precision](precision.txt) preserves failed radii as well as passing boxes, the rare-word controls and illustrative sampling requirements.

All three records are stdout from CPython 3.9.6. All probability and information values are dimensionless per incident preparation. Trial counts are design quantities only.
