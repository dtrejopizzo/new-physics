# Sharp recovery from one finite classical record

## Record check

[Design](DESIGN.md), [curvature](CURVATURE.md), [405](../phase-405-finite-repreparation/FINAL-MEMO.md), [406](../phase-406-sharp-alphabet/FINAL-MEMO.md), [071](../phase-071-recovery-risk/FINAL-MEMO.md), [screen](bibliography/). Reopen EC1828C for the composite channel including the classical measurement. Use the unrotated reference preparation and measure the error in the symmetric score norm first. The exact slack formula was added after deriving the bound. Priority OPEN.

## EC1828E · PROVED · A record-specific recovery identity

Keep the faithful reference s on M and a centered order-bounded tangent ℓ as in A, scaled if needed. Let E_j be any finite POVM in N⊂M, p_j=s(E_j)>0 after deleting zero effects. Use the standard cyclic separating representation of M, inner product linear in the second variable. Write J for modular conjugation. For each outcome prepare the normal state

    τ_j(X) = ⟨Ω, X J E_j J Ω⟩ / p_j.

This is positive by commutation and sums with weights p_j to s. Write Λr=Σ r(E_j)τ_j on the predual. No hypothesis-dependent correction is used. Define I_E(ℓ)=Σ ℓ(E_j)²/p_j. Then

    ||ℓ−Λℓ||² ≤ ||C−TPC||²_s ≤ K_M(ℓ)−I_E(ℓ).

Here the left norm is the full predual norm. The middle is the squared norm of the symmetric score of the error. All three quantities are homogeneous of degree two. We define the operators and prove the two bounds below.

Use the real Hilbert closure of XΩ for bounded self-adjoint X in M, with scalar product Re⟨·,·⟩. Identify the full symmetric score with C=C_M Ω. The map V from real L²(p) sends a to Σ a_j E_j Ω. It is a contraction by the second moment inequality. Thus P=VV* is a positive contraction, V*C has entries ℓ(E_j)/p_j and I_E=⟨C,PC⟩. Set

    u=(log Δ)/2,   T=sech u,   D=u coth u−1,   D₀=(1−T)/(1+T),

with continuous values at zero. Real even bounded functions of u preserve this real space. Indeed it is the fixed space of the closed Tomita involution S=J√Δ: approximate in the graph core and take self-adjoint parts for the reverse inclusion. Reflection by J preserves even multipliers.

For self-adjoint X,Y the real inner product of XΩ and YΩ equals the real form pairing with (1+Δ)/2 because √Δ XΩ=J XΩ and likewise for Y. Apply this to XΩ and T E_j Ω. Since (1+λ)sech(log λ/2)/2=√λ, the result equals Re⟨XΩ,J E_j Ω⟩=p_j τ_j(X). All bounded self-adjoint columns are in the square-root domain and the multiplier product on E_j Ω is square integrable. Thus TPC is precisely the score of Λℓ. Taking the supremum over self-adjoint contractions proves the first inequality.

By A and B the score C=2(1+Δ)⁻¹ξ satisfies

    K_M(ℓ) = ||C||²_s + ||√D C||²_s.

Indeed for bounded even multipliers h the spectral integral on C is ∫ 2h(u)/(1+λ) dμ by the same real form identity (or the reflection identity in A). Apply monotone truncation to h=u coth u, using 2u coth u/(1+λ)=log λ/(λ−1). This supplies the form domain without a modular gap.

Pointwise D≥D₀ with strict inequality away from u=0: for u>0 this is u≥2 tanh(u/2), strict by integration. Put R=(1−P)C and B=√(1−T²). Then T R+B√D₀ C=C−TPC. The block rotation with rows (T,B),(B,−T) is orthogonal. Expanding yields the exact identity

    K_M−I_E−||C−TPC||²_s
      = ||√(P−P²) C||²_s
        + ||√(D−D₀) C||²_s
        + ||B R−T√D₀ C||²_s.

No commutation between P and T is assumed. Thus the score inequality saturates exactly when P²C=PC and both C and PC are modular fixed vectors. The predual inequality also saturates exactly when the residual score is zero or a real multiple of a self-adjoint unitary column: the polar sign of a Hermitian normal functional, extended on its kernel, attains its norm, so equality forces Cauchy equality. Conversely such a unitary tests the full residual norm. A fair classical bit with sign tangent measured by the trivial effect saturates both at one. A nonzero-preservation example is obtained by adjoining an independent fair bit and reading that bit, taking the tangent score to be half the sum of both signs. Hence the constant one cannot be decreased even with positive retained information.

## EC1828F · PROVED · One alphabet for all directions

For the d directions of B let K and I_E now denote the full curvature and record Fisher matrices by polarization. E gives a quadratic K by the linear score representation. For r_θ=s+Σ θ_i ℓ_i in the state space,

    ||r_θ−Λr_θ||/2 ≤ √[θᵀ(K−I_E)θ]/2.

This holds simultaneously with a single decoder, including boundary states by linearity. It depends on the full algebra and the actual effects. It does not require separate records at different tag scales.

Start with an optimal shared measurement of B in N and bin its posterior score vector in [−1,1]^d into m intervals per coordinate. The resulting E has at most m^d outcomes. Each conditional variance is at most 1/m² by comparison with its bin midpoint. By conditional expectation the Fisher trace falls by at most d/m². Hence with L=tr K−F, uniformly on the model,

    ||r_θ−Λr_θ||/2 ≤ ||θ||₂ √(L+d/m²)/2.

For a prescribed finite alphabet the matrix version also applies directly without binning. The scalar constant 1/2 is sharp by E. No optimal alphabet exponent is claimed. Tensoring the saturated classical example with an untouched faithful type III factor gives the same norm ratios by adjoining and forgetting the spectator.

## EC1828G · NO-GO · Symmetric Fisher preservation alone

Take s=diag(2/3,1/3), tangent density X/3 for Pauli X and measure X. The score 2X/3 is read exactly, so W=I_E=4/9. No decoder preserving s and this tangent exists. Indeed equal reference weights and tangent weights ±1/3 require prepared densities s±X/2, whose determinants are 2/9−1/4<0. For the decoder in E, T multiplies the off-diagonal by 2√2/3, leaving a strictly positive error. This control is consistent with the insufficiency of the symmetric logarithmic derivative discussed in the [401 literature comparison](../phase-401-tagged-recovery/bibliography/). It rules out replacing K by W in the bound even with a single optimally read direction.

OPEN. For a noncommutative output the classical proof no longer identifies the recovered score as TPC: the output has its own modular operator. Test the constant and saturation for hybrid records separately.
