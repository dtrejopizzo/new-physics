# CLOSED · What one incident electron adds to a correlated counting law

## Record check

[288-1](../phase-288-occupied-plate/FINAL-MEMO.md) reopens without a vacuum projection. Compare [SLD1](../phase-256-sea-disturbance/FINAL-MEMO.md) and [TIE2](../phase-287-tied-transmission/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## THR1 · PROVED · Exterior generating identity

Let a passive canonical terminal row [A,B] map source and environment to k modes. Inject exactly one source electron with density ρ independent of an arbitrary even environmental state. Let σ_j be the unnormalized j-charge blocks at the terminal with the source empty. They include all effects of source scattering. For a k by k matrix Z put

    G(Z)=Σ_j tr(σ_j ∧^j Z),    D=Z−I,    X=AρA*.

Here ∧⁰ Z=1. Then the output count generator with the electron present is exactly

    G(Z) + tr(XD)G(Z) − dG(Z)[D X D].

This is a polynomial identity at singular Z too. It does not assert a Gaussian bath. Only the finite span of terminal input rows is required on the environment. Since the probe has fixed number and the tested operator preserves number, off-diagonal environmental charge sectors do not contribute.

**Proof.** Complete the row to a unitary on the finite input space. Measuring the direct sum of exterior powers of Z at the terminal and identity elsewhere pulls back to exterior powers of I+[A,B]*D[A,B]. On an equal-particle bath matrix element between wedges with orthonormal column frames U,V the empty-source expression is det M with M=U*(I+B*DB)V. For a pure input vector ψ the added row and column, source ordered first, give the bordered determinant with corner 1+ψ*A*DAψ, top row ψ*A*DBV and left column U*B*DAψ. Expansion is the corner times det M minus the determinant derivative in direction U*B*D X DBV, by cofactor expansion. This is precisely the stated derivative. The empty wedge gives the same rule with zero derivative. Extend by linearity.

Write s_j=tr σ_j. Define the linear map C₂ by

    tr(Z C₂(X)) = d[tr(σ₂ ∧² Z)][X].

Reading the degree-one term gives the unnormalized one-electron block

    σ₁ + s₀ X + σ₁ X + X σ₁ − σ₁ tr X − C₂(X).

For a retained spectator R use X=(A⊗I)ρ(A*⊗I), extend each map by identity and replace the two standalone σ₁ terms involving scalar factors by σ₁⊗(ρ_R−tr_terminal X). This follows by applying the identity to every matrix element on R. Only three empty-source sectors enter, though obtaining them may require arbitrarily high input correlations as k grows.

## THR2 · PROVED · A reference-safe occupation bound

For any k the trace norm difference of the one-charge block from the vacuum prediction X is at most 4ν, where ν=Σ j s_j is the expected empty-source count. To bound C₂, for a normalized pure two-particle vector write its antisymmetric coefficient matrix W in the wedge basis, so ||W||_F²=2. Then its exterior expectation is tr(W* Z W Zᵀ)/2 by expanding the two by two minors. Differentiation gives C₂(X)=W Xᵀ W*. For a normalized pure joint input |ψ⟩ with coefficient matrix P on terminal by spectator, the partial transpose of |ψ⟩⟨ψ| sandwiched by W and W* has trace norm ||W conjugate(P)||₁² (matrix trace norm). Indeed in components the resulting entry at (i,r),(j,s) is Y_is conjugate(Y_jr) with Y=W conjugate(P). This is the spectator partial transpose of the pure matrix associated to Y. Schmidt expansion gives eigenvalues the squared singular values and both signs of pairwise products. By Hilbert-Schmidt Cauchy in trace-norm duality this norm is at most 2. Thus by mixing, the C₂ term costs at most 2s₂ tr X even with R.

In fact 3ν suffices. The spectator difference ρ_R−tr_terminal X is positive since A is contractive. The full triangle bound is therefore

    s₁(1−tr X) + (1−s₀+2s₁+2s₂) tr X ≤ 3ν.

The numerical receipt conservatively uses 4ν. In particular ν is computed from the environmental one-body density F alone as tr(BFB*), even when the exact output cannot be inferred from F.

## THR3 · NO-GO · Equal covariance need not give equal counts

Pass one source mode perfectly alongside two unchanged bath modes. Compare independent fair occupations with an equal mixture of empty and doubly occupied bath states. Both have one-body density I/2 and zero anomalous terms. With the source occupied the one-charge probability is respectively 1/4 and 1/2, since that event requires both bath modes empty. The latter bath violates Wick factorization. It is itself a classical correlated mixture, so this is not a contextuality witness.

## THR4 · CONDITIONAL · Relaxed auxiliary occupation at the unequal plate

Keep OPL2–3 with the upper auxiliary band occupation replaced by f=10⁻⁷ in operator order. Let B_h denote the row on those band inputs and B_l the remaining environment including the incident line. Empty initial capture dots can be omitted in the occupation calculation. The OPL2 row estimates give ||B_l||<.0000005. The signal matrix differs by at most 10⁻¹³+.000000031 from the diagonal amplitude with squared singular values ≥.85. Thus ||B_h||²≤||I−AA*||<.150001. For each unit output direction the F-weighted norm of its environmental row is at most

    ||B_l|| + √f ||B_h|| < .0000005+.000123,

by the triangle inequality after applying √F. No cross-correlation is set to zero. Thus ν≤3(.0001235)². The [check](checks/thermal.py) adds 4ν and the vacuum substate amplitude penalty, giving at most .000000245028 in trace norm, below TIE2's .00000027 allowance.

The [receipt](experiments/thermal.txt) verifies that Fermi fields at chemical potential zero satisfy the new cap for k_B Θ T/ℏ≤100 by exp(−1620/100)<f. Here T is aperture duration. This is a sufficient value, not a critical temperature. The cold submodel remains available, so OPL3's integrated upper .000224633 and separable lower .000224826 rad² survive without changing the 100000-attempt estimator. The numerical increase concerns only auxiliary band occupancy, with the same independent resets and passive scattering assumptions.

## OPEN

Can the count generator distinguish genuine non-Gaussian correlations from all positive mixtures of Gaussian preparations across several settings? A single diagonal count discrepancy cannot do so.
