# Experiments
Deterministic certificate and drive after checks.

## Table format
Skip the first six lines including the header in control.txt. For each segment h in 0 through 159, sum the 17 entries in ascending degree j times x^j and divide by 16777216, where x=160(1−t)−h in [0,1] and t is forward time in aperture units. The four entries are the real and imaginary parts of d₁ and d₂ in order. Outside [0,1] set d=0. See [generator convention](../LAW.md). The cubic is the readout estimator, not the drive degree.

[Output](control.txt) from [script](../checks/control.py). No sampled data.
