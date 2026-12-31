# Avoiding factorial calibration trees

## Question

Can sequential calibration avoid the factorial batch count for arbitrary positive mixtures?

## Closing criterion

Derive and verify a smaller batch bound. Separate actual finite sample precision from configuration count.

## Starting point

792-1 reopens at the scale-selection bottleneck.

## Status

CLOSED

**Outcome** Sequentially reweighted bases replace factorial calibration by at most 64 mixture batches at 100000 attempts.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
