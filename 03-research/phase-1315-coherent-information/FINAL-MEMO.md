# CLOSED · Perfect two-mode memory has a strict information ceiling

## Record check

[Coverage](bibliography/). ITR1 counts outgoing observables. Here the incoming state derivative selects directions and a compressed Slater inequality controls the rest. PD1314C gave only the unrestricted ceiling at perfect retention. Constants derived during analysis. DERIVED, priority OPEN.

## CI1315A · PROVED · A two-row Slater instrument

Use SI1300A on the L-particle sector of 2L orbitals, dimension D=2m, c=2^(1−L). Write ρ=(I+rU)/D where U is the direct sum of equatorial Pauli matrices U_j with independent angles, 0<r<1. Put X_j=∂_j U. Consider a fixed passive instrument with known Slater ancillas, complete occupation measurement on discarded modes and at most two unmeasured modes. Classical feedback is allowed. Refine all hidden counts and outgoing total charge. This charge is already determined by input charge and all counted occupations. Each branch has one Kraus operator K to a space of dimension at most two.

Every vector in ran K* is zero or decomposable. Indeed any outgoing vector in one fixed charge sector of two modes is simple. Pull it through the branch by adjoining measured occupation words, applying passive adjoints and occupation projections, then contracting the known ancillas as in AR1302B. Each operation preserves simplicity up to zero. This includes deferred counts on discarded modes. Thus for an isometry W onto ran K*, the compressed matrices Z_j=W*X_jW satisfy

‖Z_j‖ ≤ c,    Σ_j tr Z_j² ≤ c rank K,    Σ_j |(Z_j)₁₁|² ≤ c.

For the first inequality use the complementary determinant bound 2|a_j b_j|≤c on every unit vector of the range. Indeed the squared moduli are det H and det(I−H) for the compression H of the first word's orbital projection to the occupied plane, and each eigenvalue contributes at most 1/4 to their product. For the second, Z_j is a sum of two outer products of the compressed word vectors, so its trace norm is at most the sum of their squared norms. Sum over the orthonormal words and use tr Z_j²≤c‖Z_j‖₁. For the third use Σ_j 2|a_j b_j|≤1 for the first column and the first inequality.

## CI1315B · PROVED · Information emitted by one fresh copy

Use the SLD quadratic form F(σ,h)=sup_A [2 tr(hA)−tr(σA²)] over Hermitian A as in ITR1, including subnormalized branches. It decreases under channels by the adjoint Schwarz inequality (compressing a dilation gives a positive omitted square), adds on direct sums and is convex in the pair by the supremum. In a diagonal basis completing squares gives Σ_ab 2|h_ab|²/(σ_a+σ_b) on support. All states here are smooth on fixed branch support because the source is faithful and branch maps are parameter independent. Zero branches may be dropped.

For σ=KρK* use σ≥(1−r)KK*/D in the negative quadratic term. Write d₁≥d₂ for squared singular values, S=d₁+d₂, t=d₁/S. Choose W in A from right singular vectors. With A_i=Σ_j |(Z_j)ᵢᵢ|² and B=Σ_j |(Z_j)₁₂|² the trace of branch information is bounded by

(r² S/[D(1−r)]) [t A₁+(1−t)A₂+4t(1−t)B].

Pad rank one by zero. Since 1−t≤2t(1−t)≤t and A₁+A₂+2B≤2c, the bracket is at most

[t−2t(1−t)]c + 4t(1−t)c = c[9/8−2(t−3/4)²].

Summing S over branches gives D by completeness. Therefore output classical plus quantum Fisher trace is at most r² 9c/[8(1−r)]. The same holds on any orthonormal subset of directions by positivity. A fixed mixed memory in a known charge sector of two modes is allowed by convexity, since each eigenstate is a Slater vector.

## CI1315C · PROVED · Amortization for arbitrary retention time

Allow N independent inputs, passive operations as in A, arbitrary classical history and only two fermionic modes crossing each cut. Initial memory is parameter independent and charge invariant. Resolve its charge and each subsequent charge as in MC1313A. Hidden refinements may always be ignored by the policy. Condition on a refined history of positive probability. The normalized incoming memory μ has derivative map from real phase space to traceless Hermitian matrices of dimension at most three. Choose a pointwise orthonormal basis splitting its kernel from the orthogonal complement of dimension d≤3. This is a tangent calculation only, with no parameter-dependent physical control.

On the complement, monotonicity bounds the output information by incoming information plus d r²/m. Indeed SLDs on a product add as tensor summands, with zero cross term by normalization, and each unit fresh direction contributes r²/m by MC1313B. On the kernel the incoming derivative vanishes, so freeze μ at this point and apply B. Its spectral decomposition need not be differentiated. The output trace thus increases by at most r² times

α = min{1, 3/m + 9c/[8(1−r)]}.

The first alternative follows by product monotonicity on all directions. A Slater calibration input adds no information. For each history of weight p the subnormalized trace splits as ‖∇p‖²/p plus p times normalized trace, by adding the scalar score to the normalized SLD. Summing over histories therefore telescopes, giving classical transcript Fisher trace ≤ N r² α, even after final memory measurement. Random seeds can be revealed at the start. The proof covers finite protocols and mixtures thereof. It does not allow indefinite external quantum storage or number-changing controls.

At L=3 and r=.3 the fraction is 393/560. The unrestricted local ceiling r² per copy is attained at any prescribed point by resolving the label and measuring each block perpendicular to its Bloch direction. This is a local comparison. At fixed r the upper fraction tends to zero with L since m≥2^(L−1) by counting transverse words. The dependence on L is within a family of increasingly large finite experiments.

## CI1315D · NO-GO · Scope of the ceiling

The hypothesis that perfect two-mode storage restores the full local Fisher trace is false for the ten-phase family by C. The memoryless local construction AR1302A still attains fraction 1/4 at zero phase. The optimum between these bounds is OPEN.

For MA1312's physical fixed ports use the fresh comparison conditional on potential paths. The passive dilations there fit A. Transfer bounded loss only, without claiming Fisher continuity. The periodic risk argument gives

R ≥ 1/(1+98667 r² α/10) − 4·50·10^(−9) > .001601.

This is below the interacting upper bound .004415 and does not order the two risks. A simulator obstruction, a local Fisher ceiling and a finite minimax separation are distinct statements.

## OPEN

Test whether the incoming derivative directions can be charged jointly with the outgoing compressed effects to lower the fraction, or construct a passive strategy exceeding 1/4. Priority and experimental applicability remain open.

## Scope clarification · 2026-12-29

RETRACTED as a passive lower bound: the 1/4 attainment in CI1315D is for abstract Slater POVMs only. [PA1316](../phase-1316-passive-attainment/FINAL-MEMO.md) proves the direct-count obstruction and supplies 416/3125 for a realizable mixer. CI1315C is unchanged.
