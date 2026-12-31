# CLOSED · Simultaneous counting at sector saturation

## Record check

[Design](DESIGN.md), [screen](bibliography/), [sector test](../phase-1213-sector-rank-budget/FINAL-MEMO.md), [complementary reduction](../phase-1212-matched-slater-reduction/FINAL-MEMO.md). Use the same ideal directional score H, optimized reports, and a fixed blind partition. We classify pairs saturating the **relaxed** bound, then bound their actual counting scores. No extra component label is released.

## SM1214A · PROVED · Classification with eight ports

Let the occupied planes of the equal complementary mixture be P,Q. In their ordered orthonormal bases write the ancillary left Gram K in blocks A,C,C*,B with A,B on the diagonal. If the sector trace bound equals 1/(2√2), every rotated diagonal bound of SR1213A must also equal it. Each of the two scalar terms must therefore attain 1/√2 for every choice of basis. Equality requires a=b=1/4 and c=1/2 in that notation. Polarization gives G₂=G₀=I/4 and G₁=I/2. Conversely these matrices suffice for relaxed equality.

Thus det A=det(I−A)=1/4, implying trace one and A=I/2. Likewise B=I/2. The off-diagonal minor forces det C=0. By unitary changes inside each plane, C=diag(r,0) with 0≤r≤1/2 by positivity. These changes preserve the determinants as rays. With eight outputs both sides must have four rows by SR1213B. The ancillary left rank is at most three, so the eigenvalues 1/2±r,1/2,1/2 force r=1/2. The occupied orbitals therefore have exactly the VF1210C form up to local isometries: the first vectors have equal left projections and opposite right projections, and the second vectors have mutually orthogonal projections of norm 1/√2 on each side. This classifies all relaxed saturators at eight outputs.

## SM1214B · PROVED · A common singleton bound

Allow any number of ports. More generally take the two Slaters

    [(a+c)/√2] ∧ (b₁+d₁),       [(a−c)/√2] ∧ (b₂+d₂),

with a,b_i on the left, c,d_i on the right. The vectors a,c are unit, perpendicular to the b and d families respectively. The two second orbitals are orthonormal with left Gram D and right Gram I−D. The signal columns s,t are unit on the left and right respectively and perpendicular to the local ancillary columns. Write l≤h for the eigenvalues of D, q=l+h. This permits asymmetric splitting of the second orbitals.

For a left row pair y put

    A_i(y)=(a∧b_i)_y,    U_i(y)=(s∧b_i)_y,    v(y)=(s∧a)_y.

For a right singleton row j the S₁ amplitudes on these triples are A_i(y)t_j/√2 up to a common sign. The S₀ amplitudes are [v(y)d_i(j) ∓ U_i(y)c_j]/√2, with opposite signs for the two preparations. After multiplying the amplitudes and averaging the two preparations, the absolute interference sum over j is at most

    (1/4) ||A(y)|| sqrt( (1−l)|v(y)|² + ||U(y)||² ).

Indeed first contract against the unit t by Cauchy–Schwarz. The d and c components are orthogonal, the d synthesis map has squared norm 1−l, and the signed scalar contraction with U is bounded by ||A|| ||U||. Crucially the v term is shared by both preparations before taking the norm. Parseval for wedges gives Σ||A||²=Σ||U||²=q and Σ|v|²=1. Summing by Cauchy–Schwarz bounds this sector by √[q(1+h)]/4. Swapping sides changes q to 2−q and h to 1−l (the relative signs have no effect on the estimate). Since H is half the absolute interference sum,

    H ≤ [√(q(1+h)) + √((2−q)(2−l))]/8
      ≤ √[2(3+h−l)]/8.

The second line uses scalar Cauchy–Schwarz. Thus h−l<5/9 suffices for H<1/3. In particular every relaxed eight-port saturator has D=I/2 and

    H ≤ √6/8 < 1/3.

This excludes the entire saturation class even after adding local vacuum rows that preserve this splitting. It also applies to convex combinations of covered pairs at a common frame by convexity. It does not show that the best Gaussian counting strategy saturates the sector relaxation.

## SM1214C · PROVED · A stable exclusion

For the same signal columns and decoder, replace the two ideal unit determinant vectors ψ_i by arbitrary unit ancillary vectors φ_i in the orthogonal signal complement. For every phase the signal wedge map is isometric there. The reward is bounded in absolute value by one, so a change in the mixed score costs at most

    Σ_i sqrt(1−|⟨ψ_i,φ_i⟩|²).

Indeed for each pure component the trace norm of the difference of the projectors is twice the displayed square root by diagonalizing on the span, and the weights are 1/2. This uniform bound survives decoder optimization. Around the classified saturators a sum at most 1/40 still gives strict exclusion, since √6/8+1/40<1/3 by squaring. The comparison is in state distance after the network, with matched signal columns. It is not a tolerance on arbitrary hardware parameters.

## OPEN

Unsaturated sector configurations may have larger actual scores. Optimize the common singleton estimate away from a shared first orbital or derive a competing count construction. The general matched Gaussian threshold at eight or more ports, drift, and independent priority remain open.
