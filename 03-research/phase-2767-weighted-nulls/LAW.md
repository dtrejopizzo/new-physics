# Two sharp nulls for a single signed count record
## Record check
[Screen](bibliography/), [RW2633 C–F](../phase-2633-repulsive-witness/LAW.md), [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md). Change the conditional setting law, retain the continuum preparation and analyzers for the intended experiment. No modification to the Paper 02 receiver.

## WN2767A · CONDITIONAL · Contract
Condition on the past, trained axes, current dithers and shared classical information λ including any variable correlating preparation with settings. The conditional law p_xy of the two analyzer bits may depend on all these, with p_xy≥q, 0≤q≤1/4. No subsequent communication. For the local model outputs are local stochastic kernels given λ and own setting. For the trusted model the four-mode state conditional on λ is a convex mixture of parity-invariant quasifree states independent of the realized bits, with the specified ideal rotations and number readout. Include zeros outside one electron per station. Neither model requires station independence of the incoming physical state. The statistic remains H=(−1)^(xy)ab without reweighting.

## WN2767B · PROVED · Local maximum
Extrema are deterministic local tables with entries ±1 since a zero can be randomized without changing the mean. The four signed products multiply to −1. Losing only a least probable pair is possible: the desired unsigned sign matrix has product +1 and therefore factors by row and column signs. Thus the exact ceiling is 1−2 min p, and 1−2q over allowed laws. This covers arbitrary shared parity, positive mixtures and independent draws under the contract.

## WN2767C · PROVED · Trusted Gaussian maximum
In the one-per-side sector the two axes on each side are orthogonal Pauli axes even after dithering. The weighted coefficient matrix in those bases is

    C = ((p00,p01),(p10,−p11)).

The score vanishes elsewhere. Real singular vector changes extend to proper three-dimensional rotations by choosing the third axis sign, implemented by local number-preserving mode rotations. The two remaining Pauli products commute with joint Bell eigenbasis and eigenvalues of the sum ±s₁±s₂ for singular values s₁≥s₂≥0. Each Bell weight is at most 1/2 unconditionally by GW1, including anomalous pairing and mixed parity. The two largest nonnegative eigenvalues therefore contribute at most (s₁+s₂+s₁−s₂)/2=s₁. Product one-particle spinors aligned with the leading singular directions attain s₁ as a Slater determinant. This is a pointwise optimum for fixed conditional axes. The uniform upper bound remains valid if the source does not know the dithers.

## WN2767D · PROVED · Worst law
The spectral norm is convex. For q<1/4 the weights (p_i−q)/(1−4q) decompose the law into vertices with one entry 1−3q and three q. All have the same squared Frobenius norm F=(1−3q)²+3q² and absolute determinant D=q(1−2q), so the sharp worst conditional Gaussian mean is

    sqrt((F+sqrt(F²−4D²))/2).

Continuity includes uniform inputs, recovering 1/(2√2) against the local 1/2. Sharpness over contracts allowing public axes follows from C. A trusted Gaussian ceiling is not a score bound on arbitrary superconducting devices with interacting preprocessing.

## WN2767E · NO-GO · Marginal fairness
Randomize uniformly which of the four setting pairs gets the high vertex weight, revealing that index to the preparation. Observed settings are exactly uniform. Conditioned on the index choose a losing low pair by B. This gives local mean 1−2q, reaching .55 at q=9/40 and exceeding it below that floor. Thus public setting frequencies cannot certify the required conditional floor. If both bits reach a central device it can instead draw the whole output string from each prescribed conditional law.

## WN2767F · PROVED · Finite control
For q≥.24 the local ceiling is ≤.52. At .24 the Gaussian ceiling is below .40 by G and larger floors restrict the feasible set. For 16000 validation trials and threshold .55 the probability of false rejection under either null is at most exp(−16000·.03²/2)<.00075. Indeed the conditional exponential moment of H minus its conditional mean is bounded by exp(t²/2), since the tilted variance on [−1,1] is at most one and the centered log moment starts with zero value and slope. Iterate and optimize at t=.03. This is a sensitivity analysis, not evidence for q in a device. The uniform alternative success calculation of 2633 is not extended to biased inputs.

## WN2767G · NUMERICAL · Checks
[Control](checks/control.py) enumerates deterministic tables, verifies the rational characteristic polynomial test at every vertex and bounds the exponential by a positive partial sum. It does not test laboratory independence.
