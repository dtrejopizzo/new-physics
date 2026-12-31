# CLOSED · Reusing the calibration stream to reacquire sign

## Record check

[Stationary budget](../phase-163-adaptive-masks/FINAL-MEMO.md), [phase-step counterexample](../phase-164-drifting-masks/FINAL-MEMO.md), [bypass](../phase-159-bypass-calibration/FINAL-MEMO.md), [sources](bibliography/), [check](checks/). Route 164-2 reopens with blockwise processing. Priority OPEN.

## JGR1 · CONDITIONAL · One unknown boundary

Use AMK1 with 4000 training pairs and underlying mean modulus at least 0.96. In the next 46000 pairs allow one extra persistent π step on a physical logical rail after pilot mixing and before exchange. This multiplies all three differential characters by −1. The boundary is fixed independently of fresh experimental randomness. A step before the first post-training pair and absence of any step are allowed. All other baseline trials are independent and stationary. Use random order reversal for data, with stable order-independent differential law. Detection is retrospective, requiring only recorded counts after each pair.

Split the post-training window into 50 consecutive blocks of 920 pairs, each with 160 BPC1 calibration pairs and 760 data pairs equally split between axes. The pilot score for deciding the block sign is Z on exchange trials and zero on bypass trials. Choose the sign of the sum, breaking ties positively. For exactly one boundary between adjacent estimated signs discard the two adjacent blocks. With no boundary discard the first and last blocks. With more than one boundary return zero. On retained blocks correct the data sign and the exchange pilot sign by the estimated block sign **before** forming the BPC1 negative-event indicator. Bypass totals do not change. Fit the remaining 48 blocks as in AMK3 with the same 0.93 floor. All 100000 source slots are charged. No fresh pilots are spent on change detection.

## JGR2 · PROVED · Sign errors including training

Write a for the compensated stationary gain of AMK2. Except with probability at most three times the AMK2 wedge tail at angular loss 0.06, a≥0.90. On a pure block conditional on such training the expected correct-signed Z is at least 0.225. Its exchange second moment is at most 0.2515: by SPT2 and BPC2, 4 E Z² ≤ 1+0.06 E(1−|g C|), and E|g C|≥0.96 by the mean modulus promise. Even using 0.90 gives the stated bound.

For a correct-signed pilot score W including bypass zeros, expansion on {−1,0,1} yields

    E[4^(−W)] ≤ 1+(7/8)[(9/8)·0.2515−(15/8)·0.225].

The probability of a nonpositive sum is at most the 160th power by independence. The union bound including training over all pure blocks is below 10^(−6) by the exact check. There is no correctness requirement for a block containing the jump.

## JGR3 · PROVED · Selection-safe risk

Couple the receiver to an auxiliary rule replacing each pure block sign by its true sign while keeping the mixed block decision unchanged. The two agree except on the preceding error event. The auxiliary rule always drops the mixed block: if interior its two neighbors have opposite signs, and if at an endpoint either a boundary is seen there or both endpoints are dropped. With no mixed block the dropped pair is deterministic. Given training the auxiliary retained indices depend at most on the mixed block's randomness, independent of all pure block records. This avoids conditioning the estimation error on correctly classifying the pilots used in the estimate.

A corrected pure block has the same sign means and second-moment bounds as AMK3. Indeed each nonzero exchange product uses opposite flips, the step negates its signed mean, and the diagonal flag laws are unchanged. For the pilot this statement also follows directly from 4 E Z = a before the step and −a afterward and the unchanged E F and E J. Thus the auxiliary mean squared risk is bounded by

    [24/(48·760) + 12(0.04+2·18.56/(4000·0.88))/(48·160)
      + 0.06²·10^(−4)+4·10^(−11)] / 0.93².

Add four times the coupling failure probability for the projected estimator. Total risk is below 0.00086, beating FMG1 with the same AMK3 comparator. The block length bounds localization only when both adjacent regimes are represented by pure blocks. No exact event time or identification of an endpoint change is claimed.

## Boundary

Two changes within a block can evade the sign rule. Next bound the price of changes without a minimum separation assumption, and distinguish π steps from general phase changes.
