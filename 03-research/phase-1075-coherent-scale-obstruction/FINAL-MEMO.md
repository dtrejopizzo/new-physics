# CLOSED · A uniform reference test misses coherent accumulation

## Record check

[1074 QMR1–2](../phase-1074-qubit-resolvent/FINAL-MEMO.md) reduce finite product references to a ratio and give a square-root band bound. We test its necessity on actual inclusions. [1073 MST2](../phase-1073-modular-stability/FINAL-MEMO.md) alone fails this test because a tuned qubit detects that example. [Search](bibliography/) incomplete. [Rational checks](checks/) concern constants only.

## CSA1 · PROVED · Uniform small defect

Let n be positive even. In dimension n+1 put λ_i=4^(-i) for i=1,...,n+1, Λ=diag λ, u=(1,...,1,0)/√n, v=Λ^(1/2)u, B=Λ+vv*. Use M the direct sum of two full matrix algebras, N their common copy X ↦ (X,X), and faithful density (Λ ⊕ B)/Tr(Λ+B). Thus Λ ≤ B ≤ 2Λ. For every finite faithful product reference of 1074 the normalized mixed defect is at most

    ε_n = 4 √(8/(3n)).

Proof. For a reference transition of ratio s>0 use matrix coordinates X on each block of density H, with graph norm squared

    ||X||_H² = Tr X* G_H(X),   G_H = L_H + s R_H,

where L and R multiply on the left and right. Indeed the GNS coordinate X H^(1/2) after the graph map (s+Δ)^(1/2) has exactly this norm, up to common normalization. The polarizer is 2T_H−I with T_H=G_H^(-1) s R_H by commutation of L and R. The accessible graph consists of equal X in both coordinates. To bound the off-block norm approximate the polarizer output by the common (2T_Λ−I)X. Its residual in the second block has norm 2||(T_B−T_Λ)X||_B. With Y=T_Λ X and Z=X−Y,

    G_B (T_B−T_Λ)X = s Z vv* − vv* Y.

Measure the right side in the dual graph norm G_B^(-1), bounded above by G_Λ^(-1). For the second term fix column j, a=s λ_j. The squared dual norm contribution is

    (Σ_i |v_i|²/(λ_i+a)) |Σ_i conjugate(v_i) a X_ij/(λ_i+a)|²
    ≤ (Σ_i |v_i|² a²/(λ_i+a)³) Σ_i (λ_i+a)|X_ij|².

The first factor on the left is at most one. The coefficient on the right is at most 8/(3n), since with z=λ_i/a the summand is z/(1+z)³ divided by n on the support, bounded by min(z,1/z)/n. Each side of one sums to at most 4/3 before division. The first term s Z vv* has the same estimate rowwise by taking adjoints and replacing s by 1/s. Explicitly G_Λ(s) becomes s G_Λ(1/s) under adjunction, Z* becomes T_Λ(1/s)X*, and the squared dual and input norms both acquire factor s. Summing, taking the triangle inequality and dividing by the common input norm (at least ||X||_Λ) proves the claim for every ratio. Apply QMR1.

## CSA2 · NO-GO · No vanishing modulus even at fixed time

Take t=π/log 4. In the real GNS metric of 1073 the norm of the inaccessible component of the evolved unit input below exceeds 1/10 for every even n. This is a norm statement, not an error probability.

Use the Hermitian X with last row X_(n+1),i=1/√(n λ_i) for i≤n, last column its adjoint and zero elsewhere. Write |X|_H²=Tr H X² for self-adjoint X, dropping common normalization. Then

    |X|_Λ²=1+a,   |X|_B²=2+a,   a=Σ_{i≤n} λ_(n+1)/(n λ_i) < 1/(3n).

Write Y and Z for its modular evolutions under Λ and B respectively. The diagonal evolution alternates signs along the row up to a common sign, hence Yv=0 by evenness. Thus |Y|_B²=1+a whereas |Z|_B²=2+a by invariance. For any common Hermitian approximation W,

    √(2+a)−√(1+a) ≤ |Z−W|_B + √2 |Y−W|_Λ.

Cauchy–Schwarz and division by the initial pair norm give relative distance at least

    (√(2+a)−√(1+a))/√(3(3+2a)) > 1/10,

using a<1/6, √2>141/100, √(7/6)<109/100 and √10<16/5. Projection onto the real accessible space minimizes this distance. Thus even the supremum over all finite independent reference tests tending to zero does not force uniform stability.

The restricted density is proportional to Λ+B, of condition number at most (3/2)4^n. Its modular spectrum consists of eigenvalue ratios, hence meets at most 4n+4 dyadic bands. QMR2 bounds leakage by C(t)√(4n+4) sup_s d(s). Consequently the square-root band dependence is optimal in order for this worst-case formulation. The exponentially large row coefficients preclude interpreting this as a fixed bounded-label sample advantage.

## CSA3 · PROVED · Type III extension

Tensor the inclusion with the identity inclusion of any σ-finite type III factor in a faithful normal state. These algebras are type III with the ambient central split retained. The same lower bound holds on X tensor identity. Slicing any self-adjoint common approximant by the factor state contracts both GNS norms by Schwarz and fixes the target pair. Product modular evolution fixes the extra identity.

For the upper bound the product modular operator is the tensor product of the modular operators (here the first component is finite dimensional, so the Tomita graph splits into finitely many scaled factor graphs in density matrix units). Decompose the factor modular operator spectrally at μ>0. In each fibre the graph maps of 1074 are those for s/μ times √μ, on both ambient and restricted sides. The inclusion before graph transformation is V tensor identity. Thus its graph isometry and polarizer decompose into the matrix tests at s/μ with unchanged multiplicities. This also follows first on spectral intervals bounded away from zero and infinity and then by dense exhaustion, since the isometries and polarizers are bounded. CSA1 is uniform in that ratio. No type III trace is used.

## Next decision

The counterexample prices neither the prior probability of rare probes nor physical preparation. Determine whether a bound uniform over restricted self-adjoint contractions survives without counting scales, using absolute GNS leakage. Priority remains OPEN.
