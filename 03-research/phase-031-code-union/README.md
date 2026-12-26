# Phase 031 · Reconstruction without a code label

## Question

What is the minimum number of simultaneous reports needed for stable reconstruction on the union of the delayed and translated codes while preserving the orbital rejection test?

## Closing criterion

**Positive.** A matching necessary count and constructive sufficient count at the same resources for the unchanged verifier, with uniform error bounds on all pairs of states in the union including the shared pure state. Distinguish a finite inverse for a perfectly known map from a uniform inverse for the declared calibration neighborhood. Give the ideal and robust counts separately or leave the missing case explicitly unresolved. Preserve the rejection flag, all shots, timing and controls.

**Negative.** A rigorous obstruction for the entire reader including its uncompressed records and any classical processing. State a sufficient resource change.

**Inconclusive.** Remain OPEN for two separate qubit inversions, a numerical minimum over a sample grid alone, or a construction that reads a hidden code label. Explicitly delimit any secondary comparison still without a matching optimum.

## Starting point

[LR5](../phase-030-local-readout/REPORTS.md) gives an ambiguity with four reports for the two codes even when the individual inversions are stable. The [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) calls for increasing the alphabet in 030-27. The code label is now unavailable at preparation readout and decoding. This resolves a dependence on prior information in U, C and D.

## Status

CLOSED

**Outcome** Six reports suffice at exact calibration and seven are necessary and sufficient for stable recovery throughout the stated calibration neighborhood.

Opened and closed on 13 December 2026. **CONDITIONAL UR2.** The count includes the rejection. **NUMERICAL UW3, US3.** At six the amplification exceeds 22,200. At seven it is below 6.65 even allowing the calibration error. **NUMERICAL UM2.** A separate seven-message signal uses motion alone at fixed spin.

## Reading order

1. [Design and extension](DESIGN.md) and [priority comparison](bibliography/).
2. [Geometry of the union](GEOMETRY.md) gives necessary directions, counts and conditioning.
3. [Seven reports](SEVEN.md) gives the shared Gram bounds and stable construction. [Six reports](SIX.md) gives an almost optimal nominal table and a fixed-flag obstruction.
4. [Robust counts and finite shots](ROBUST.md) and [a dimensional test at fixed spin](MESSAGES.md) give observable predictions.
5. Check [programs](checks/), [receipts](experiments/) and the [decision](FINAL-MEMO.md) before proceeding.
