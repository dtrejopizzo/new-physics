# CLOSED · What every proper mode algebra misses

## Record check

[Design](DESIGN.md), [sources](bibliography/), [HCR2](../phase-061-higher-correlations/FINAL-MEMO.md), [PA1](../phase-040-publication-audit/RECOVERY.md). Reopen 061-1 on larger algebras and 061-2 with a pair-dependent test. The sharp contraction and rank-two example are post-design refinements.

## PAC1 — PROVED · Exact kernel

On n≥2 complex fermion modes take any gauge-invariant Hermitian difference X. Allow all passive unitary changes of one-particle basis, then restriction to any proper mode subspace. The common kernel is precisely the real span of total parity Π=(−1)^N, with N the total occupation. Indeed in an adapted ordered occupation basis tracing even one omitted mode annihilates parity. Passive rotations preserve N.

Conversely for every k<n the expectation against X of every normal-ordered monomial with k creations and k annihilations vanishes. To see this, first take the creators from arbitrary columns z₁,…,z_k and the annihilators from the same columns in reversed order. Their span is proper. The expectation is a polynomial in the independent complex column entries and their conjugates. Its vanishing for all columns forces every coefficient to vanish, since the change from real and imaginary parts to formal z and conjugate z is invertible over the complex numbers. Selecting one entry per column on each side yields every mixed monomial expectation, including disjoint lists. For k=0 use the trace. For k=n only one independent monomial remains by antisymmetry. These monomials span the number-preserving algebra, since occupation matrix units within a sector are products of creators, the vacuum projector (product of empty-mode projections), and annihilators, expanded and normally ordered. The trace pairing on this algebra is nondegenerate. Hence the kernel has dimension at most one. Gauge invariance and arbitrary complex rotations matter here.

## PAC2 — PROVED · Sharp hidden distinguishability

If two gauge-invariant states agree on all proper subspaces their difference equals aΠ. With independent vacuum loss of transmission η_i on each mode it becomes a times Π times the product of the transmissions. Indeed on diagonal operators each single-mode loss sends diag(1,−1) to η_i times itself and the occupation transition law factorizes. The full trace distance (half trace norm) therefore becomes
$$
 2^{n-1}|a|\prod_i\eta_i\le\prod_i\eta_i .
$$
For positive product equality holds precisely for orthogonal input supports, equivalently the normalized even and odd projectors in either order. Indeed orthogonal supports force the states to be the positive and negative parts of the difference. Zero product erases the distinction. All n compatible counters attain the distance by parity. With uniform loss the ceiling is ηⁿ for every passive basis. This ceiling concerns pairs with identical proper restrictions, not every gap in a general binary experiment.

## PAC3 — PROVED · Same rank-two data, hidden gain

For n≥3 use modes e,v and n−2 spectators. Set D=n_e−n_v. Take
$$
 \rho_\pm=2^{-n}[I\pm(2dD+c\Pi)],\qquad d>0,\ c\ge0,\ 2d+c<1 .
$$
The density matrices are faithful by the displayed bound, normalized by zero traces and invariant under particle number. The midpoint is tracial. The one-body contrast is d times the difference of e,v projectors by summing the diagonal words. Every proper restriction is independent of c by PAC1, even after common loss. At c=0 the full pre-loss contrast consists of signed signal words 10 and 01 with masses ±d times the uniform spectator law. Signal loss cancels the empty-sector contributions and leaves ±ηd times the spectator law with independent occupation η/2. Thus the best proper-mode distance is ηd for every c, reached on the signal plane. No rotated proper measurement can improve on the full c=0 bound.

At unit transmission the full distance is
$$
 V_{full}=c/2+\max(2d,c)/2 .
$$
Half the words have D=0 and contribute c/2. The rest see both parities equally often. More generally at positive common η the parity contribution alone gives cηⁿ/2 on equal signal bits. The two opposite signal orientations at each fixed spectator word have opposite base contrasts and identical parity, hence their absolute sum cannot decrease. It is unchanged precisely when the parity magnitude 2^{1−n}cηⁿ is at most ηd times every spectator word probability. The smallest is (η/2)^{n−2}, so
$$
 V_{full}-V_{proper}\ge c\eta^n/2,
 \qquad \text{equality iff } c\eta\le2d .
$$
Full counting is optimal by diagonality. The improvement in success is half this gap. At zero transmission all scores vanish. Thus even complete tomography on all two-mode subspaces can miss a strict gain. This does not challenge PA1 under Wick factorization. Classical occupation mixtures suffice for this effect.

## PAC4 — PROVED · Which modular information matters for a fixed prior?

For faithful commuting densities with probabilities p_i,q_i in a common basis the relative modular operator on Hilbert–Schmidt matrices is left multiplication by the first density and right multiplication by the inverse second. On diagonal units its eigenvalues are p_i/q_i. At prior λ in (0,1), a classical coarse record preserves optimal success precisely when the ratios within each cell lie weakly on one side of (1−λ)/λ. This is equality in the triangle inequality for the cell sum of λp_i−(1−λ)q_i. All priors require constant ratios per cell, which permit recovery by drawing the common conditional law.

For general finite matrices the fixed-prior criterion instead asks whether an accessible effect equals identity on the positive support and zero on the negative support of λρ₊−(1−λ)ρ₋. Indeed the deficit is the sum of the positive-part trace against the complementary effect and the negative-part magnitude trace against the effect. Each term vanishes exactly by the indicated support condition. The optimizer exists on the compact effect set. No identification of a noncommuting relative modular spectral projection with this effect is assumed.

For a strict separation use HCR2 at unit transmission with d=1/10 and c=1/20. At equal priors the signal plane retains everything. Choose λ=(1−2d)/2 instead. On signal word 10 the signed probabilities for the two spectator values are (2λ−1)/8+(d±c)/4=±c/4. Coarse summation now loses strictly. A common recovery channel would preserve every prior by pulling tests back, so none exists.

**CITED.** [Jenčová, Theorem 4](bibliography/) gives the converse for preservation at all priors in the density-operator channel setting. The single-prior recovery implication in PA1 depends on its model.

## Decision

062-1 and 062-2 delimit the scalar decision and all-prior questions. Next compare the operational criterion to relative modular data for noncommuting states and test which statements survive a local algebra without density matrices.
