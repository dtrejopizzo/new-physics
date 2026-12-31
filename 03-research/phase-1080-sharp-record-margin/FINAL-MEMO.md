# CLOSED · Stability of the winning measurement changes the exponent

## Record check

[1079](../phase-1079-linear-sharing-loss/FINAL-MEMO.md) used a tie. [1078](../phase-1078-shared-modular-transfer/FINAL-MEMO.md) controls separate scores and [1077](../phase-1077-modular-orbit-loss/FINAL-MEMO.md) supplies their spectral decay. [Search](bibliography/) incomplete. [Checks](checks/) test constants only.

## SRM1 · PROVED · Hypothesis and orbital regularity

Use the notation of SMT1–2, L=0, r bounded labels in [−1,1]. Suppose the restricted optimum is a joint spectral record of commuting self-adjoint contractions B_i. For every restricted cube POVM F require

    risk(F)−risk(B) ≥ κ Σ_i ∫ ||F(dx)^(1/2)(x_i−B_i)Ω||²,   κ>0.

The integral denotes the positive quadratic form of SMT2, not a density assumption. This is an observable margin in N alone. Write p_i=B_i Ω and ξ_i for restricted separate score vectors. All vector norms below sum squares across i. Put a=√A, b=√D for ambient and restricted modular operators, and E_j the band 2^j≤D<2^(j+1).

By MOL4, ξ=2(1+D)^(-1)η with ||η||,||D^(-1/2)η||≤√r. Thus ||(log D)² ξ||≤c√r for a universal finite c: split at one and use the bounded scalar multipliers 2(log x)²/(1+x) above one and 2√x(log x)²/(1+x) below. Rotate B by restricted modular time u. Its second moments are unchanged. Adding the two risk increments at ±u gives at most 2c r u² by moving the rotations to ξ in the cross terms and using 2−2 cos v≤v². Each margin distance is ||(D^(iu)−1)p||² by spectral sharpness. Fatou gives ||log D p||²≤cr/κ. Hence

    Σ_j ||E_j p|| ≤ C_κ √r,     Σ_j ||E_j b ξ|| ≤ C √r.

The first follows by Cauchy–Schwarz with weights 1+j² controlled by 1+log² D on each band up to a universal factor. The second uses 2√x/(1+x)≤2 min(√x,1/√x) and geometric summation. Also Σ_j 2^(j/2)||E_j p||≤√2 Σ_j ||E_j p|| by b p=J_N p and reciprocal bands (an endpoint may split a band between two, costing at most √2).

## SRM2 · PROVED · Second-order compression

Set Y=aV−Vb and G=b−V* a V on Dom b. For band vectors the form identity is

    bG+Gb = Y*Y.

Indeed both positive diagonal terms in the expanded square equal the b² form by QMR1. This equation is used only between bounded bands. By SMT1, ||Y E_j||≤C ε 2^(j/2). Therefore

    ||E_j G E_k|| ≤ C² ε² min(2^(j/2),2^(k/2)).

To see this integrate exp(−tb) E_j Y*Y E_k exp(−tb) from zero to infinity. The derivative of the corresponding damped G block gives the negative integrand and the two spectral lower bounds give denominator 2^(j/2)+2^(k/2). This avoids any assumption on the inverse modular operator at zero.

With W=J_M V J_N and Δξ=(V−W)ξ, we have

    |Re ⟨Δξ,Vp⟩| = |Re ⟨V bξ,Yp⟩| = |Re ⟨bξ,Gp⟩| ≤ C_κ r ε².

Here conjugating both slots uses J_M Vp=aVp and J_N ξ=bξ, and Re ⟨ξ,p⟩=Re ⟨bξ,bp⟩. Apply the block bound with the k weight on p, then SRM1. Truncate p in graph norm and bξ in Hilbert norm to justify summation. Also ||(V−W)p||=||Yp||≤C_κ ε√r by the same weighted sum. Constants C and C_κ may increase between lines.

## SRM3 · PROVED · Transfer

For any ambient record F let y_i be its first moments applied to Ω. Let h be the square root of the margin distance in SRM1 for its transpose compression W* F W. Then ||y−Wp||≤h by the POVM second moment inequality and WΩ=Ω. Since L=0, the full scores are Vξ. The second moments are preserved under compression, so

    risk(B)−risk(F) ≤ 2 Re ⟨Δξ,y⟩ − κ h²
      ≤ C_κ r ε² + 2K ε√r h − κ h² ≤ C'_κ r ε².

Use SRM2 to pair with Vp, its estimate on Wp−Vp, and SMT1 for ||Δξ||. Taking the supremum proves J(N)−J(M)≤C'_κ r ε² for arbitrary faithful inclusions including type III. No restricted spectral floor is used.

## SRM4 · PROVED · Sharpness and failure of mere uniqueness

Use the continuous phase states of LSL1, writing α,β instead of a,b for spin score amplitudes. Allow m=0 or 3/5 and 0<d≤1/10. Keep β=1/16 and α≤1/8, so 2α/√(1−0.7²)+2β(1+m)<1 preserves positivity. For g=α²−β²(1−m²)>0 the restricted X measurement with reports (±α,0) wins. Write the relative advantage as

    g/α².

Indeed the distance to that record is exactly the excess risk for the artificial task retaining only the first label and setting the second to zero. For posterior reports in the original task, write P for the first explained square and Q for the second. LSL1 gives P/α²+Q/[β²(1−m²)]≤1. For arbitrary reports let e₁,e₂ be their squared distances in outcome probability to the two posterior means. The true excess is α²−P−Q+e₁+e₂. The margin distance is α²−P+e₁ plus the second report's second moment, at most α²−P+e₁+2Q+2e₂. Thus a valid margin is

    κ=g/(3α²).

This forces uniqueness as a cube POVM: zero distance and faithfulness force the reports to equal the corresponding eigenvalues on each input eigenspace by scalar integration, and positivity eliminates all off-diagonal freedom.

At m=0, α=1/8 both blocks choose X. The gap is exactly β²d² and ε lies between d and 2d by LSL2, proving optimal quadratic order at fixed margin. At m=3/5 choose α=β(4/5+d/4). Then g=β²(2d/5+d²/16)>0 but the low block chooses Z since 2md−d²>g/β². The gap is β²d²+[β²(2md−d²)−g]/2, linear in ε by LSL2. Hence uniqueness alone does not improve the worst exponent.

## Next decision

The margin above forces a sharp optimum. Determine what survives for an intrinsically noisy optimal POVM with isolated first moments. Physical costs and priority remain OPEN.
