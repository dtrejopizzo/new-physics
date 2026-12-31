# CLOSED · Repulsive confined gates with an explicit classical control

## Record check

[755](../phase-755-collision-frontier/FINAL-MEMO.md) uses unbounded-below linear dispersion. Here change the source to confined rails, use a common randomized output permutation instead of coherent mask generation, and charge endpoint calibration. This is a different device model from the traveling positive-band packets of 720. [Search](bibliography/README.md) incomplete. Aspect ratio, efficiency range and allocations are post-design. [Exact check](checks/dots.py), [receipt](experiments/dots.txt).

## CCG1 · CONDITIONAL · Semibounded gate certificate

Assume six disjoint registers j=0,...,5 each with six identical parallel rails b=0,...,5. One spin-polarized electron per register, ordered by register in the fermionic wedge, has space L²(0,w) tensor the rail space. Free energy on the product is the positive Dirichlet Laplacian times ℏ²/(2m), m>0, on the six-dimensional box. Precisely its domain in the product sine basis consists of square-summable coefficients also square-summable after multiplication by the sum of squared frequency indices, with finite rail multiplicity. This diagonal real operator is self-adjoint. Use the lowest orbital in each register. The disk lives in two rails of register 1. Identical one-body rail mixing acts as the identity on spatial coordinates. Assume exact basis access and no tunneling between registers.

Use a rotation in register 1 mapping the chosen coordinate eigenbasis to s=0,1 and start the other rails at zero. Keep register 0 fixed. For each j=2,...,5 apply a positive-exponent six-point Fourier mixer to j, then a controlled phase, then inverse Fourier. For control s=1 and target label b apply the multiplication potential

    ℏ h(t) θ_jb D_jb / √(D_jb²+(x₁−x_j)²),
    θ_jb = (−2π j b/6 modulo 2π) in [0,2π),    D_jb ≥ 10w.

Otherwise apply zero. This assumes independently switchable screened rail pairs with repulsive Coulomb profile, including exact suppression of unused couplings. It is not derived from a particular electrostatic layout. Pulses of duration τ have h=(1−cos(2πt/τ))/τ on [0,τ], zero elsewhere. Their area is one, peak at most 2/τ and derivative at most 2π/τ². Each controlled layer has norm at most 4πℏ/τ and slew at most 4π²ℏ/τ² since b blocks are disjoint. Mixers have Hermitian logarithms of norm at most π with the same pulse shape. All perturbations are bounded self-adjoint on the free domain and generate unitary evolution by the norm-bounded interaction-picture Dyson series. A common scalar offset can lift any negative mixer energies without changing probabilities. This bounds slew, not strict spectral bandwidth.

Replace the spatial factor by one for the reference evolution. It commutes with free transport and the shifts put j s modulo six in register j. In the actual gates 0≤1−(1+z²)^(−1/2)≤z²/2≤1/200. Duhamel comparison of unitaries, integrating the norm difference divided by ℏ and telescoping four layers, gives vector error ≤4·2π/200. Projection onto the wrong rail patterns annihilates the ideal state. Their total probability is therefore ≤ε=(4·2·(22/7)/200)²<.016. This estimate allows orbital entanglement. The s=0 branch is exact. The calculation presumes arbitrary positive τ with available amplitude as stated. For peak pair energy E, τ≥4πℏ/E suffices under the independent control assumption.

Finish with an independent uniformly random cyclic permutation of all rail labels by the same offset, never retaining the offset. It can be a simultaneous rail mixer before readout. There are fourteen serial pulse slots including the initial rotation, four triples and the mask. Count each entire confined rail once at the end with independent common transmission q in [.09,.094], no dark counts. There are 36 binary outputs. This is a finite interrogation interval with ideal terminal occupation readout, not a microscopic detector response model. Individual means are exactly q/6 after averaging. They need not be blind conditional on the mask. Register 1 retains orthogonal s labels for each fixed mask, hence diagonal counts eliminate input off-diagonal terms in the chosen basis even after tracing orbital motion.

## CCG2 · PROVED · Conditional-model information and paid disk risk

Define Z=0 below two clicks, +1 when two or more labels are all equal, −1 otherwise. Ideal decoded signs are + for s=0 and − for s=1. Six occupied registers guarantee that the event of at least two survivors has probability L=L₆(q) of CLF1 independently of the pattern. Given s=1 and that event the probability e of a wrong sign is at most ε. For a chosen disk coordinate t,

    E Z = L e + L(1−e)t = a+g t,     E Z²=L.

The central Fisher information of the actual data at fixed apparatus is at least g²/L by score Cauchy–Schwarz. L is increasing by coupling. Thus g>.093 and information >.091 uniformly. At q=.092 the latter exceeds .092. These are known-apparatus information comparisons, not nuisance-adjusted Fisher bounds.

Use 25000 unknown inputs and 12500 pilots at each endpoint per coordinate, separately for both bases. Total 100000 trials or 600000 electrons, with stationary reset and exact pilot preparation. Let a_hat and g_hat be the half sum and half difference of pilot means. Divide the unknown sample mean minus a_hat by g_hat clipped below at G=L₆(.09)(1−ε), then project the coordinate pair onto the disk. For each t the absolute error before projection is at most

    (|sample mean−E Z| + |a_hat−a| + |g_hat−g|)/G.

If the floor is active the fitted error at t lies between the raw error at t and the midpoint error since the true slope is ≥G. Thus its absolute value is at most the larger absolute pilot error. The same holds without flooring by convex interpolation. Conditional on pilots the unknown sample mean is independent with variance at most L/25000. Squaring its signed residual against the fitted line at t removes the cross term in expectation. Bound the squared maximum by the sum of squared pilot errors, then use the slope floor and nonexpansive disk projection. Total squared risk is bounded by

    2 L₆(.094) [1/25000 + 2/12500] / G² < .0049.

The original exploratory calculation counted only one pilot variance. This corrected bound charges both.

## CCG3 · PROVED · What the comparison prices

For six-electron passive processing with five independent-of-signal ancillary electrons, allow random passive settings independent of the input, hidden from the record. Require individual means blind after that averaging. Common loss commutes to the input. The branch with surviving signal but no surviving ancilla is blind because the averaged signal-only means are blind by subtraction of the parameter-independent background and this branch probability is setting-independent. Without the signal nothing is learned. Revealing survival flags, but not the setting, bounds central information by q[1−(1−q)^5]<.037 by the endpoint-label argument of [751](../phase-751-background-budget/FINAL-MEMO.md). Require all six particles routed to counted rails, exactly common loss, and no auxiliary readout. Thus the controlled model exceeds twice this ceiling. The nominal eight-electron ideal value in CLF4 is .1634291 to seven decimals.

Conversely, an ideal pre-loss measurement of s followed by a classical draw from the corresponding conditional pattern law reproduces the entire count distribution, including orbital errors. This is a counterexample to interpreting the gain as a witness of nonclassical records. The comparison grants controlled interactions before loss but denies a noiseless early detector to the passive comparator. It does not resolve the grand hardware gate.

Next impose a common physical control network instead of independently programmable pair strengths. Test unavoidable spectator phases and direct readout on equal resources.
