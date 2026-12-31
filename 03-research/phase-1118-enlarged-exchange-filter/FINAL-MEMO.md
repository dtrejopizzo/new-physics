# CLOSED · Absorbing the two-register sector

## Record check

Reopen [1117-2](../phase-1117-matrix-unit-obstruction/FINAL-MEMO.md) after mixing head and register leakage. Its witness acts before the exterior payoff map. Here the filter itself includes two-register configurations. [Search](bibliography/) incomplete. [Checks](checks/) test first variations and Schur identities.

## EEF1118A · PROVED · Family

Use 1117 notation with any orientation of the Weyl isometry V. Put λ_j=2^(−M−j), j=1,...,M, λ=λ₁ and A=diag(λ_j). On tail T and head plus register H⊕B use the odds

    F = [ A       A Y* ]
        [ Y A    4λ I  ],     G=F(I+F)⁻¹.

Each column of Y=(Y_H,Y_B) in vertical block notation has norm at most one. Require only rank Y_B=s=o(D). Thus H can now mix with every tail coordinate. The estimates and realization of [1114D](../phase-1114-relative-transverse-budget/FINAL-MEMO.md) apply: YAY*≤2λ I, ||F||=O(λ), Tr G=O(Dλ). Linear optimal coherence contrast requires S=Ω(M), R=Ω(log(1/δ)). This is a necessity for the specified family, not all odds spectra.

In particular take the 1117 columns scaled by 1/√2 in the register and add the same unit head direction scaled by 1/√2 to each. The old witness still gives at least 1/(4√2)−o(1) by projection to its original register outputs, while the head no longer splits. Thus neither the small transverse estimate nor the independent-head proof is used below.

## EEF1118B · PROVED · First-order columns with the correct exchange sign

Let C=ran Y_B, B₀=B minus C orthogonally, E=T⊕C, and J:E⊗B₀→∧²(H⊕T⊕B) be the isometry x tensor y ↦ x wedge y. This is isometric because the factors are orthogonal. Define

    K = [ A          A Y_B* ]
        [ Y_B A       8λ I_C ],      H₁=[Y_H A,0].

Use the truncated W and D_i of [1112B](../phase-1112-extensive-noise-filter/FINAL-MEMO.md). For each O=W,D_i,

    D O J = a_O J(K ⊗ I) + L_O(H₁ ⊗ I) + O_op(D λ²),

where the scalar a_W=a₀ of 1112B stays bounded away from zero, a_Di=0, and L_O is uniformly bounded.

Indeed the occupied input frame consists of one register vector b with or without a head vector h. Choose a register basis adapted to C and B₀. With P its occupied projection, r=p/(1−p), N=I+rP, the odds are rP+NFN+O_op(λ²) by the resolvent identity. The vacuum determinant equals det(I−G)(1−p)^rank(P)+O(λ). The zeroth exterior term vanishes since P maps the two inputs into one register line. Write x=x_T+x_C and y∈B₀. The first variation divided by r is

    NFN x wedge P_b y + P_b x wedge NFN y.

The first summand only uses b in B₀ and there NFN x=Fx+r P_h Fx, omitting the head term if absent. The second only uses b in C and there NFN y=4λ y. Summing over b therefore gives

    (Fx+r P_h Fx+4λ x_C) wedge y.

Both contributions have the same exterior ordering. On E this gives K, with the remaining head part a bounded multiple of H₁. Averaging the rail states cancels the E term in signed columns by tracelessness. The scalar determinant errors multiply a first-order term. All remainders have the stated uniform operator norm by tensor multiplication and normalized averaging before scaling by D.

## EEF1118C · PROVED · Relative rank and cutoff

The Schur complement on C is J_c=8λ I−Y_B A Y_B*≥6λ I. Block inversion gives

    H₁ K⁻¹ = [Y_H + Y_H A Y_B* J_c⁻¹ Y_B, −Y_H A Y_B* J_c⁻¹].

Its rank is at most three and squared Hilbert–Schmidt norm O(M), since ||Y_H A Y_B*||≤2λ and both Y blocks have squared Hilbert–Schmidt norm ≤M.

Keep the spectral subspace of K with eigenvalues ≥b*=D³ λ², and call the restriction K₊. Interlacing with A discards at most s plus the number of λ_j below b*. The latter is O(log D) because λ_M=4λ². This costs o(M) dimensions. Relative head estimates on K₊ persist by right compression. For an aperture bound, it suffices later to use b*≥exp(−O(M)), together with S=Ω(M), rather than identifying b* with a physical sea eigenvalue.

## EEF1118D · PROVED · Filter and decision

Embed V into E⊗B, initially supported on T⊗B. Its first partial density there is (D/M)P_T≤(D/M)I_E, and its register density is I_B. Thus truncation to K₊ and B₀ loses o(D) squared Hilbert–Schmidt mass. Apply the ordered construction of [1115B–C](../phase-1115-ordered-leakage-cancellation/FINAL-MEMO.md) on the retained eigenbasis to Y'=H₁ K⁻¹ restricted to it. For explicit bookkeeping use block weight cap μ=√D. The rank-three kernel projections discard O(1+M/μ)=o(M) dimensions. Call the resulting column map V₁. Any prefix of the trimmed relative rows has squared Hilbert–Schmidt cost ≤μ. All partial trace bounds used for an individual row remain upper bounds after the projections.

Let a=min spec K₊, Z the positive Lyapunov contraction of 1115C formed with K₊, a, V₁. Each threshold mask after multiplication by Y' has squared Hilbert–Schmidt norm at most (M+s)D²μ/M² by the prefix estimate, and rank at most 3D. Hence ||(H₁ ⊗ I) Z||₁/(2aD)≤√(3Dμ(M+s)/M²)=o(1), with Z extended by zero. No restriction on the orientation of V was made.

Now Tr Z≤D. The absolute O_op(λ²) error in O J costs O(Dλ²)=o(a) in trace norm since a≥b*. Extending Z by J gives the trace estimates of 1115D with Π₁=JV₁V₁*J*. The attenuation I−zJZJ* with zero failure report therefore gives dephased deficit ≥c a q²−o(a), q=Tr Π₁Q/D: the first variation is 2z a_W a q−z o(a) and positivity bounds the quadratic cost by O(z²a). Replacing the coherent range by JV₁ costs o(t) by its squared error o(D) and rank ≤D. The coherent increment is at most O(t√q)+o(t) by bounded moments and dilution. Hence linear contrast forces a=O(δ). Since D³ λ²≤a, this implies log(1/δ)≤2(M+1)log 2+O(1). Independently [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) requires S=Ω(M), and R≥S, proving A.

## Next decision · OPEN

If C fills B the isometric embedding J is lost. Test the antisymmetric quotient directly or derive a general spectral criterion for non-geometric profiles. The family above has exponentially small noise in M, and no realistic device or novelty conclusion follows.
