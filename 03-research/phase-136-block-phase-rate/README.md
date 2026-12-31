# A minimax cost of short phase stability

## Question

How does squared overlap risk scale with the number of pairs sharing a differential phase?

## Closing criterion

Match upper and lower rates uniformly including dark inputs, or record a gap. Test single-pair resets.

## Starting point

PCA2 with arbitrary deterministic phase per block and independent matched input pairs.

## Status

CLOSED

**Outcome** For blocks of L at least two the squared risk scales as one over the square root of nL, and isolated resets erase the target.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
