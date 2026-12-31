# CLOSED · Anisotropic phase noise without a fitted gain

## Record check

[674-1](../phase-674-xor-pair-clock/FINAL-MEMO.md) used known isotropic mixing. [672](../phase-672-binary-extraction/FINAL-MEMO.md) defines the clock, random bases and coordinates. [Search limits](bibliography/README.md). The common response tolerance, group signs and exposure grid were selected during analysis. [Exact bounds](checks/tolerance.py), [receipt](experiments/tolerance.txt). Receipt columns are exposure, upward-rounded tolerance and risk ratio in units of 1/10000 for the last two columns.

## ANC1 · CONDITIONAL · Unknown noncommuting noise paths

Take the same 43 frames of 2304 slots and 42 decoded frames. The 127 real coordinates, local reference, ideal flags and class of separate measurements are those of BEX3. Keep the 230-pulse pair instrument and the singleton readout. In the measurement frame allow time-dependent noise during storage and gates of the form

    ρ' = −i[H(t)/ℏ,ρ] + Σ_j γ_j(t)(U_j(t)ρU_j(t)*−ρ).

Rates are nonnegative integrable. The unitaries may include independent rail phase flips I−2n_j. In particular the dissipator κ_j(n_j ρ n_j−{n_j,ρ}/2) on a rail projection equals the displayed jump term at γ_j=κ_j/4 by expansion. No commutation with the hopping gates is imposed. A group means a singleton or a measured pair, including all its preceding storage. Require a known upper bound a on the integrated sum of rates for each group. The actual paths and rates can differ across slots and depend on the flag schedule, independently of the source parameters and private rotation choices. No coupling between groups or dependence on past internal readouts is allowed. Classical path correlations independent of those choices are allowed.

Conditioned on a prescribed rate schedule, independently insert the unitary jumps at the points of inhomogeneous Poisson processes. The infinitesimal average has the displayed equation by conditioning on zero or one jump; equivalently the ordered integral expansion converges absolutely by the exponential series for finite integrated rate. Hence the no-jump branch is ideal with probability at least exp(−a)≥1−a. Conditional on any fault the completed group still defines a POVM on its input. This proof also permits an arbitrary faulty group channel in such a convex decomposition. It does not cover deterministic unknown Hamiltonian misrotation merely because the angle is small.

## ANC2 · PROVED · Removing offsets before score compression

A fixed noisy pair circuit can give a nonzero mean internal score even at the reference. A common rotation reused for a whole frame need not cancel cross terms in the accumulated variance. After the frame basis choice add an independent uniform three-qubit Pauli conjugation per group, the same on both members of a matched pair. Draw when the first member arrives and reuse on a match; on mismatch start the next sign independently. Undo this conjugation on the reported one-body reductions before accumulation. A Pauli is a signed permutation up to a global phase, so the integer grid of 673 is unchanged. The sign choice needs six transient carry bits in addition to the 4354 classical bits of BEX1, and no new quantum register. It can be included in the existing single-bank basis rotation. Assume ideal basis preparation and noise independent of the compiled basis. The flags and final singleton rules are unchanged.

At the reference, conditional on the frame basis, flags and even fixed jump histories, the physical input to each noisy group is maximally mixed. The inverse Pauli sign therefore averages its internal score to zero, since every nonidentity Pauli has a conjugation reversing its sign. This kills cross-group covariances and correlations with the flag score. For the derivative, conjugation acts on both the input tangent and the reported score. Averaging over the independent frame Clifford permutations of BEX2 makes each flag's internal derivative and covariance scalar on its 63-dimensional real traceless space. To ensure equal blocks even under different rail noise, randomly swap the two flag names before physical routing per frame, undoing this relabeling in decoding. This requires flag-independent physical laws after relabeling, or, equivalently, noise specified by routed labels rather than the original logical flag. One public random bit suffices. No additional data output is used.

## ANC3 · PROVED · Uniform response interval

For a group of size m=1 or 2 with the same flag, let R be the one-body sum assigned to the observed outcome by ideal decoding, with a uniform wedge assigned on an unused cell. Let T be the one-body sum of the normalized actual outcome effect on the original group input. Both are positive with trace m. At the reference the true conditional internal likelihood score is obtained from T by the product derivative in CEX1. Thus the inner product of reported and true internal scores and the squared reported norm are respectively

    64(Tr RT−m²/8),    64(Tr R²−m²/8).

This follows by orthogonal expansion in the traceless block basis, subtracting the block identity. Zero effects carry zero weight. The first expression averaged over outcomes is the trace of the mean derivative; this identity needs no estimator knowledge of T. Since 0≤Tr RT≤m², a faulty singleton has response between −8 and 56, a faulty pair between −32 and 224. Their squared reported norms are bounded by 56 and 224. Ideal traces of both kinds are 56 and 168 respectively. The flag score remains exact.

Put p=(B/3−(2/9)(1−(−1/2)^B))/B for B=2304 and V=56+56p. The expected numbers of pairs and singletons per decoded arrival are p and 1−2p. Substitution yields a per-arrival internal response trace between

    L=V−(64+72p)a,    U=V+56pa,

and a covariance trace at most U. This uses only the exposure ceiling. For example a stored electron with total prior exposure b and a subsequent pair sequence of duration at most 230τ with total rate ≤Γ fits if b+230τΓ≤a and the same bound holds for every singleton including waiting. The storage budget must include all idle time. No measured values of b or Γ are assumed.

## ANC4 · PROVED · Matched sensitivity comparison

At zero require mean zero and operator norm of the mean Jacobian minus identity at most ε for both competitors. This relaxes exact local unbiasedness. For L>0 divide the internal reported score sum by 96768·(U+L)/(2·126), and the flag score by 4·96768. The scalar response interval implies ε=(U−L)/(U+L). Only the ceiling a enters the estimator. Its squared coordinate risk at zero is at most

    [1/4 + 126² U / ((U+L)/2)²] / 96768.

Grant separate measurement strategies noiseless inputs, arbitrary classical memory and unlimited resolved readout on all 99072 arrivals. In BEX3's Cauchy–Schwarz argument each diagonal response is now at least 1−ε, so their risk is bounded below by

    (1−ε)² [1/4 + 126²/56] / 99072.

The comparison uses exactly the same ε, without rounding it before computing the ratio. At a=.05 the tolerance is below .0366 and the risk ratio below .8782. At a=.08 these bounds are .0594 and .9551. At .10 the computed ratio ceiling exceeds one, so this certificate stops there. This does not show a reversal of the actual performance. The earlier .10 margin in XPC3 used a different noise model and known gain. This is a local sensitivity guarantee, not an off-origin minimax theorem or proof of exact self-calibration.

## OPEN

Determine whether a finite neighborhood admits a risk separation without a response constraint. Test continuous coherent miscalibration of the basis rotations, memory coupling across groups and error in the exposure ceiling. Independent priority and physical validation remain open.
