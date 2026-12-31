# CLOSED · Which branch versus corrected phase on weak probes

## Record check

[Design](DESIGN.md), [precedents](bibliography/), [WCT1](../phase-107-weak-channel-test/FINAL-MEMO.md), [NE1](../phase-069-normal-envelope/FINAL-MEMO.md). The complementary experiment changes both the bath basis and the trusted signal observable. Ordinary fringe visibility with the bath discarded is a separate quantity.

## BCD1 · PROVED · Exact common-instrument score region

Let X,Y,Z be Pauli reflections, with Z positive on the empty control rail. In CD1 one may use Z=1−2n_1 since X and Y exchange occupation and anticommute with it. Orient the planar axes by the CD1 convention. Prepare ρ_σR privately with fair σ=±1, 0<R≤1. The affine disk has endpoints ρ_±1. A common parent instrument acts before the choice of setting, with arbitrary classical processing of its outcome for each setting. Neither σ nor the setting is leaked to the parent. The trusted signal measurement can receive a prescribed axis label only.

* A reports a planar unit axis u from the bath and returns σ times the trusted parity along u. Let C be its mean divided by R.
* B reports a sign from the bath and returns its product with the trusted Z outcome. Let D be its mean.

Then C²+D²≤1, with every point attainable for the two scores. Indeed sample hypothetical endpoint sign τ fairly and apply the parent to ρ_τ. Couple both response labels conditionally on its outcome. Affinity gives C as the expectation of τ times the conditional planar mean and D as the expectation of the reported sign times the conditional Z mean under this same endpoint ensemble. Each vector is in the unit disk by anticommutation, since every unit real combination of the two reflections squares to identity. Equality on the boundary requires and suffices that these signed conditional vectors coincide with a fixed unit vector almost surely, by the variance identity. Conversely measure X on the input, prepare a logical qubit of coordinates (τ C,0,D) for the measured sign τ, and report fixed X and positive labels. This attains both means. The converse concerns scores alone.

## BCD2 · PROVED · Accessible scores for controlled evolution

Let ω be a normal bath state on any von Neumann algebra M, U a unitary in M applied on occupied signal only, and N a unital accessible von Neumann subalgebra. Define normal functionals on N

    d(E)=ω(E U),    l(E)=[ω(E)−ω(U* E U)]/2.

For a label effect E the unnormalized planar vector on the signal is σR d(E) in complex notation and its Z component is l(E), by expanding the two control blocks. With separately chosen accessible POVMs the simultaneous pair of supremal scores is

    C_* = ||d||,    D_* = ||l||,

where the norms are predual norms. For B use the positive and negative supports of the Hermitian functional l. For A take finite effects E_j summing to identity and maximize the real part of d(sum z_j E_j) over scalar phases z_j. The sum is a contraction by compression of a diagonal unitary using the column of square-root effects. Conversely each contraction K in N is the upper left corner of the unitary with rows

    [ K, sqrt(1−KK*) ], [ sqrt(1−K*K), −K* ].

Multiplication verifies unitarity by polynomial approximation in the positive contractions. Approximate by spectral step unitaries in the two-by-two matrix algebra over N and compress their spectral projections. This gives the required POVMs with norm convergence and proves the formula. No trace, finite dimensionality or spectral gap enters.

For a shared bath POVM the disk follows even without the parent argument, since |d(E)|²≤ω(E)ω(U*EU) by Cauchy–Schwarz. Together with l(E) this bounds the vector length by the mean of the two probabilities. Summing gives the disk again. Thus separate settings certify failure of a common instrument whenever the squared norms sum to more than one. For any fixed nonnegative game weights the optimal common score is their Euclidean norm by BCD1, whereas the separate score is their dot product with the norm pair. This is a quantitative comparison for the two-score game, not a complete criterion for all restricted assemblages.

## BCD3 · PROVED · Full access and counterchecks

If N contains U then C_*=1 by testing U*. For full access the disk is exceeded exactly when ω changes under conjugation. If ω is invariant then U is in its centralizer, since substituting U E into the invariance identity gives ω(EU)=ω(UE). Spectral projections of U are also in the centralizer by functional calculus and normality. In the finite spectrum case one may then sample the projection weights, apply the phase and use the normalized compressed bath state for every reported setting. For general spectrum step approximations give such simulations uniformly in event probabilities in the limit. No exact disintegration is required here. On the scalar algebra D_*=0 and C_*=|ω(U)|. These checks also show why the ordinary discarded visibility need not increase.

For the two SCI1 modes, branch discrimination vanishes on the empty and double sectors. On the single sector the difference of the two density blocks has zero diagonal and off-diagonal modulus 2|r| |sin h|. Thus D_*=2|r| |sin h| by diagonalizing this difference, attained by the balanced basis aligned with the difference, a quarter-turn from the TBB1 interference basis. A uses the original gate eigenbasis and phase correction. This reopens the observable choice but does not lift the WSC3 budget by itself.

## Next dependency

Raise branch discrimination by capturing a filled and a vacant continuum mode coherently. Test whether a bounded passive register and repulsive phase pulse can do so with a finite shared shot count. The price of changing the gate and discarding information on purpose must remain visible.
