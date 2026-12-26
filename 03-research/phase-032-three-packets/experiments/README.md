# Outputs

Read the [design](../DESIGN.md) and [programs](../checks/) before these records of deterministic calculations. No measured data.

All files are complete stdout from the listed [programs](../checks/), with inputs and rounding conventions in [the construction](../NINE.md), [marginal transfer](../MARGINALS.md), [calibration](../CALIBRATION.md) and [converse](../CONVERSE.md).

1. [nine.txt](nine.txt) contains the response rows including the old grouping, pair floors in millionths, and the two superposition tests. Label 9 is rejection.
2. [marginals.txt](marginals.txt) gives dimensionless moment rows and both shift matrices.
3. [calibration.txt](calibration.txt) gives the completion and recoding margins.
4. [converse.txt](converse.txt) gives the unrestricted grouping lower test for the given raw law.

The [offline check](../../../05-meta-and-planning/verify.py) verifies digest, isolated replay and numerical relationships. All stored results are model calculations.
