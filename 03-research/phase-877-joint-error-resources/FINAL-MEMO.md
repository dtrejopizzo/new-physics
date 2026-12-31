# CLOSED · The cost of independent information

## Record check

[876](../phase-876-branching-phase-memory/FINAL-MEMO.md) BPMR4 finds a common error component for a specific tree. [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) SRMC3 fixes it at exact marginal saturation. Here impose neither architecture nor saturation. [869](../phase-869-confidence-square-bound/FINAL-MEMO.md) concerns squared loss rather than independence. [Search limits](bibliography/), [rational check](checks/cost.py), [receipt](experiments/cost.txt). The finite comparison was selected after deriving the growth laws.

## Experiment

Take N independent uniform angles θ_i encoded by charge rotations of D-level sine signals, D≥2. The independent initial standard σ has integer generator G supported on M consecutive possible energies, allowing arbitrary finite multiplicities, mixed states and holes. Count all initially asymmetric auxiliary systems together. Neutral or charge-diagonal independent supplies are free here. Require the final classical POVM to be invariant under the common charge rotation of signals and standard. Covariant networks with invariant outcomes and arbitrary delayed processing satisfy this by composition. Kinetic coherence outside the integer representation is excluded. All upper constructions below permit immediate reporting. This prices initial coherent span, not maximum live capacity, dimension of all work registers or reset work.

Let Z_i=exp(i(φ_i−θ_i)) for reported angles φ_i. Write μ=E Z and Γ=E[(Z−μ)(Z−μ)*]. All lower bounds concern the joint law including the prior. They therefore apply to phase-independent conditional error laws as well. Independence conditional on parameters with arbitrarily varying biased means need not imply prior independence. The decorrelation condition is Γ diagonal, weaker than independence and weaker than requiring all harmonics to be uncorrelated.

## JERC1 · PROVED · A matrix floor for every invariant receiver

Let L be the longest consecutive occupied charge run of σ and C_L=cos(π/(L+1)). Then

    μ μ* ≤ C_L² (Γ + μ μ*),
    μ μ* ≤ 4 Var_σ(G) Γ.

For the first inequality, reveal for analysis the relative phases δ_i=θ_i−θ₁. The common angle t=θ₁ remains uniform. Invariance moves the entire common rotation to the standard with sign reversed. At each fixed δ the observation is now a POVM on exp(−itG) σ exp(itG), because the relative signal states are fixed. Invariant supplies can be absorbed into that POVM. Purify σ with an uncharged spectator and decompose the vector into charge components v_n. For any outcome density E the posterior first harmonic has modulus bounded by sum a_n a_(n+1) / sum a_n² with a_n=‖√E v_n‖, by Fourier integration and Cauchy–Schwarz. The path Rayleigh bound of [859](../phase-859-shared-phase-budget/FINAL-MEMO.md) applies separately to each occupied run. Use a trace dominating measure on the span of the vectors and ignore null events. Given δ and the record, Z is a known vector of unit phasors times exp(−it). Thus for any complex vector u,

    |E u*Z|² ≤ C_L² E|u*Z|²

by conditional expectation and Cauchy–Schwarz. This proves the first assertion even with arbitrarily degenerate charge sectors. For L=1 it forces zero means.

For the second assertion let S be the real likelihood score in t given δ. Its mean is zero. Its second moment is at most 4 Var_σ(G): differentiate the purified likelihood, subtract the mean generator inside the imaginary part, apply Cauchy–Schwarz for each effect and integrate, as in [860](../phase-860-product-phase-pilots/FINAL-MEMO.md) PPP1. Zero-density points have zero derivative. Periodic integration by parts at fixed δ gives E[(u*Z) S]=i E[u*Z]. Centering and applying Cauchy–Schwarz proves the second inequality. These are preparation-resource constraints on the joint classical error covariance. Equality in the first scalar test with nonzero mean requires maximal posterior harmonic on the contributing outcomes and a constant conditional mean of u*Z. Equality in the second requires the centered test to be proportional to the score and saturation of the information bound.

## JERC2 · PROVED · Square-root price of diagonal complex covariance

Suppose every |μ_i|≥s>0. If Γ is diagonal and L≥2, phase-align the equal-weight mean of Z using μ. Its mean has magnitude at least s and its variance is at most (1−s²)/N. Thus

    s² ≤ C_L² / [1+(N−1)(1−C_L²)],
    Var_σ(G) ≥ N s² / [4(1−s²)].

The first bound requires L+1≥π/arctan(√((1−s²)/N)/s). Hence at least order √N distinct occupied levels are necessary at fixed s, even without counting the degeneracies.

For sufficiency take M consecutive levels in the sine state and use the [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) growing ladder receiver. Its uniform grid offsets give E Z_i=C_D C_M and E Z_i conjugate(Z_j)=C_D² for i≠j at each fixed phase vector, by summing the 2D roots. Now independently of the experiment choose a uniform permutation of N deterministic unit phasors whose mean is √v, where

    v=1/[1+(N−1)(1−C_M²)].

For N≥2 such lists exist by continuously shrinking the angles of the regular N-gon to zero and rotating the resultant to the positive real axis. Multiply each report phasor by its assigned factor. Draw the permutation before the first measurement. Each factor has expectation √v and each distinct pair has conjugate product mean (Nv−1)/(N−1)=v C_M². Therefore all off-diagonal entries of Γ vanish exactly and the new common mean is C_D C_M √v. This uses deliberate classical randomization and leaves higher correlations unconstrained. At fixed 0<s<C_D a sufficiently large constant times √N initial levels therefore suffices. The live memory of this implementation grows by D−1 levels per reading. No square-root upper bound on live memory is claimed.

## JERC3 · PROVED · Linear price of exact independence

For any nonempty subset I, E product_(i in I) Z_i vanishes when |I| exceeds the initial charge span. Indeed after revealing relative phases the posterior harmonic of order |I| requires two occupied charges separated by |I|. With independent errors and nonzero means this moment is the nonzero product of the corresponding μ_i. In particular M≥N+1 and every separation one through N must occur. This proof bounds span; it does not force all intervening levels to be populated. It relies on exact independence, since the product of means can be exponentially small.

For a matching order at fixed s<C_D prepare N independent sine references of constant length m with C_D C_m≥s. Apply independent single-use Fourier readouts. Even the conditional error distributions can be made phase independent by using independent continuous uniform offsets for the Fourier grids. The joint standard has span N(m−1). Equivalently a single nondegenerate ladder with the total charge probabilities of this product can be mapped into the product by a charge-preserving isometry using neutral degeneracies: send each total-charge basis vector to its normalized product-state projection. Thus Θ(N) initial coherent span suffices and is necessary. For s≤C_D/2, length two per signal attains the exact minimum span N.

## JERC4 · CONDITIONAL · Finite illustration

Take D=6144, N=100000 and require a common phasor mean exceeding s=√(1−3.94/100000) after bias correction. With a constant report radius equal to that mean, this is precisely the isolated squared-error threshold. It is not a converse for arbitrary confidence reports. The rational check with the alternating cosine enclosures from 868 yields:

* Diagonal complex covariance requires at least 158268 consecutive occupied levels. The randomized design suffices with 158795. The reference charge variance must exceed 634492766 in squared spacing units.
* Exact independence requires span at least 100000. A product of 502-level references suffices with span 50100000.

The second lower bound alone is weaker numerically here than the diagonal bound, which also applies. These statements concern different reference resources from the carried memory in 876. They do not describe a threshold in the number of distinct independent experimental samples from a common unknown state.

## OPEN

Determine the price of approximate statistical independence using a stable metric, and whether diagonal covariance can be obtained at comparable peak memory without unbounded charge accumulation. Link this common-orbit obstruction to finite-temperature and kinetic references. All gates and priority remain open.
