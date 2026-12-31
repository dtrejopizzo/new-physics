# Minimal pure memory on the disk

## Question

Can the balanced blind pilot use a single pure qubit of memory and avoid an exposed identity branch?

## Closing criterion

Accept with explicit two-Kraus interpolation, a lower bound and a test of the binary flip attack. Reject with a rank obstruction. Distinguish arbitrary leaks from this attack.

## Starting point

BDC2 requires seven flags for its exact channel, but only the three-dimensional affine input span matters.

## Status

CLOSED

**Outcome** A pure qubit is minimal for disk interpolation. A flag reflection still defeats single-harmonic estimation.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
