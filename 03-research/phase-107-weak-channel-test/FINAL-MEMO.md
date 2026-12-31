# CLOSED · Testing a common instrument with weak inputs

## Record check

[Design](DESIGN.md), [Piani and search scope](bibliography/), [TBB1–3](../phase-104-two-bath-bases/FINAL-MEMO.md), [MIX1](../phase-106-mixed-disk-threshold/FINAL-MEMO.md). The statistical object is a family of unnormalized outcome laws indexed by trusted preparations. No statement concerns a CHSH violation.

## WCT1 · PROVED · Exact two-input classification

A parent is an arbitrary quantum instrument on the input with a classical response kernel from its outcome to each bath setting. The instrument and kernels are the same for every preparation. The signal output is tested with trusted planar parity. The hidden outcome probability may itself depend on the incident state through the instrument. Allow even positive linear subchannels summing to a trace-preserving map. No input label is supplied to the device. Use the TBB1 gate and axes, with one occupation-word-dependent parity axis in A and one common midpoint axis in B. Both bath outcomes and signs must be recorded.

For any two distinct known points on a diameter of the CD1 disk, a parent reproduces those two experiments exactly if and only if r=0 or α=ζ in the TBB1 range. Rotate the input convention so this diameter is real. For fixed setting, word and sign the model and target probabilities are affine functions of the signed coordinate because the input density is affine and all downstream decisions are fixed. Agreement at two points implies agreement at +1. There the normalized parent outputs give a common hidden disk by the anticommuting parity bound. TBB1 excludes it when r is nonzero and the angles differ. Conversely the commuting construction of TBB1 samples a common bath eigenvector and applies a phase unitary. This is a physical parent for all inputs. This proof uses neither conditional probabilities after division by word frequencies nor analytic continuation of a fitted noise model.

At a single weak input a parent can ignore the input, sample the MIX1 angle, and prepare its associated valid signal density with the stated classical response. It works at that input only. Thus two labels are minimal in the weak regime under these observables. The test needs trusted preparations and a closed preparation interface. A classical label leak lets the device switch between single-input parents.

## WCT2 · PROVED · Robust separation on antipodes

Let the inputs be ±R, 0<R≤1. For any joint event the extrapolation to +1 uses signed coefficients (1+R)/(2R) and −(1−R)/(2R). The sum of absolute coefficients is 1/R. This is the smallest possible amplification over affine exact extrapolators from points in [−R,R], since reproducing the coordinate function requires weighted sum one. At either setting total variation errors at most ε on both weak inputs therefore induce at most ε/R at +1.

Use f, M, q and c of TBB2. Write Δ=|r| sin² h. At the ideal endpoint f=0 and M−cq=Δ. If a parent approximates the four weak laws within ε, its endpoint satisfies f≤ε/R and M−cq≥Δ−2ε/R by the range-two score. The sharper Cauchy bound before completing the square in TBB2 yields

    Δ ≤ 2ε/R + 2 sqrt(ε/R).

Consequently ε ≥ R (sqrt(1+2Δ)−1)²/4. It is a lower bound on the worst joint-law error, not a shot guarantee. In the other direction, the instrument that samples the target bath marginal and replaces the signal by the disk center has error at most R/2 in each setting. Indeed the bath marginal is input independent, the two settings can be sampled independently in advance, and each conditional parity mean is bounded by R. This establishes linear scaling of the best common-instrument discrepancy at fixed nonzero contrast.

## Limits

The weak input result does not contradict MIX1. The common angular model there is positive for limited preparations but its vector rule does not extend to a physical channel on the full disk. In particular, the result does not show that a fixed readout's reconstruction gain requires steering. Next distinguish an infinite-data obstruction from what can be tested with finite weak shots.
