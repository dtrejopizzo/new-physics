# Sampling the moving register

## Question

Can a common zero-order hold clock preserve both WGC2 floors at pole time 0.46T, drive peak 32 and rotation cap 64/T?

## Closing criterion

Require a continuum error guarantee, a finite integer sufficient count and a clock obstruction or record a failure of the construction. Exact waveform matching is a separate test.

## Starting point

PLC1 allows continuous commands. UCR1 covers damping but assumes the desired command is synthesized.

## Status

CLOSED

**Outcome** A common 160-hold schedule preserves the conditional response floors despite a finite-sampling obstruction to exact synthesis.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
