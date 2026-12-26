# Phase 038 · Accuracy before the request is known

## Question

Can the same nine-message table, fixed before learning which pair is requested, keep both energy–time and positive momentum–position within .0005 marginal TV at .08 contrast?

## Closing criterion

Count every raw trial including rejection. A positive answer requires one fixed encoder, normalized nonnegative decoders and a uniform guarantee over the entire state space, both requested pairs, every allowed calibration, and all outcomes including both Fourier tails. A negative answer requires a strict lower witness for all common nine-message encoders, including singular and randomized ones, preferably using finite bins. A gap crossing the threshold or a sampled failure leaves the question OPEN. Eight has already been excluded by [XME1](../phase-037-marginal-error/EIGHT.md) and ten suffices exactly by [ALT6](../phase-035-alphabet/ASSIGNMENT.md). Include a finite electronic comparison and limits of interpretation.

## Starting point

13 December 2026. [Phase 037](../phase-037-marginal-error/FINAL-MEMO.md) establishes nine for each request in advance at the stated tolerance. Reopen route 037-27 by asking for a common table. [Phase 035](../phase-035-alphabet/FINAL-MEMO.md) excludes nine for the exact version. Whether a late request adds a communication cost at the prescribed accuracy matters for the [operational goal](../../05-meta-and-planning/05-GOAL.md).

## Status

CLOSED

**Outcome** At .08 contrast and .0005 error, one nine-message encoder is minimal for both late requests, even with calibration withheld.

**CONDITIONAL JXQ1.** Calibration and the transmitted word have different roles. A calibrated rule reaches below .000025. Under the allowed TV perturbations no single frozen rule reaches .000070.

## Reading order

Start with the [design](DESIGN.md), [source comparisons](bibliography/), [checks](checks/) and [computational receipts](experiments/). The packet and detector definitions are inherited from phases 030–037.

1. [Certificate](CERTIFICATE.md) gives the three-axis construction, tails and both upper bounds.
2. [Calibration](CALIBRATION.md) separates decoder information from message size and specifies three tests.
3. [Final decision](FINAL-MEMO.md) compares the early and late requests and identifies the pending calibration budget.
