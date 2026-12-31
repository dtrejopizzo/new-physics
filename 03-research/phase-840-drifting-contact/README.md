# Randomized calibration under contact drift

## Question

Can the single-contact disk achieve expected squared error below 0.01 with 100000 shots and unknown history-dependent port errors?

## Closing criterion

Accept with quantitative tolerances, finite-shot unconditional risk and a real port model. Reject by indistinguishability. Perfect stationarity alone leaves this open.

## Starting point

FBT3 leaves waveform cost open. INT1 interleaves a different schedule.

## Status

CLOSED

**Outcome** Private interleaving bounds disk risk below 0.0022 under specified predictable contact drift.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
