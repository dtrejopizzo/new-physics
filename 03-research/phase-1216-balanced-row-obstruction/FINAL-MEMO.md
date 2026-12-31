# CLOSED · Counting loss across the full overlap interval

## Record check

[Design](DESIGN.md), [screen](bibliography/), [sector equality](../phase-1214-shared-minor-bound/FINAL-MEMO.md), [weighted estimate](../phase-1215-weighted-shared-orbital/FINAL-MEMO.md). Use ideal matched complementary pairs with arbitrary vacuum ports. We impose equality in the **sector relaxation**, then study the actual counting reward H. No hidden branch label is given. Results apply to each fixed frame satisfying the conditions.

## BR1216A · PROVED · Normal form and imbalance test

By SM1214A before its eight-port rank step, each branch is a determinant of (a_i+c_i)/√2 and (b_i+d_i)/√2 for i=1,2. Here a,b are left columns, c,d right, each of unit norm. Within each side the first family is orthogonal to the second, b and d are orthonormal pairs, and ⟨a₁,a₂⟩=ρ, ⟨c₁,c₂⟩=−ρ with 0≤ρ≤1 after phase choices. This follows by singular decomposition of the rank-at-most-one cross block. Local signal columns s,t are unit and perpendicular to these families.

On the left assume ancillary columns vanish where s vanishes. Sample a row with law |s|² and define complex variables A_i=a_i/s, B_i=b_i/s. Set n_i=|A_i|²+|B_i|² and

    V = E[(n₁−n₂)²],      J = E[|B₁|² |B₂|²].

Use the analogous test on the right. Perfect row balance means n₁=n₂=2 almost surely, a condition on the sums of two intensities only. For finite frames all moments here are finite under the support condition. For limiting measures require the indicated moments finite. The score obeys H=(S_L+S_R)/2 with

    S_L ≤ (1/8) √{2 [2 + √(1 + V/8 + ρ²(1+J/2))]}.

Here S_L is the sum of absolute cross amplitudes on records with two left rows and one right row, before the reward factor 1/2. The right bound interchanges sides.

Proof. For an unordered left pair y form the column P_i(y)=(a_i∧b_i)_y and the right vectors

    m_i(y)=(s∧a_i)_y d_i − (s∧b_i)_y c_i.

The right singleton contraction of the two signal branches is bounded by ||Σ conjugate(P_i)m_i||/8 by Cauchy–Schwarz against t. The factor is the product of two 1/2 amplitudes and the 1/2 mixture weight. Thus

    8 S_L ≤ √(2 Σ_y λ_max(Gram(m₁(y),m₂(y)))),

since Σ_y ||P(y)||²=2. With an independent primed row the eigenvalue sum equals half the expectation of the largest eigenvalue of the matrix with diagonals D_i=|A_i−A_i'|²+|B_i−B_i'|² and off-diagonal modulus ρ |B₁−B₁'| |B₂−B₂'|. This uses ordered independent sampling, cancellation of the two signal factors and vanishing on coincident rows. The expected trace is eight.

Write Z_i=(A_i,B_i) as a column. It has mean zero and covariance I. With L_i=Re(Z_i* Z_i') the difference D₁−D₂ is the sum of two independent centered row imbalances minus 2(L₁−L₂). Cross terms of these two groups vanish by conditioning. Each E L_i²≤2 since E|Z_i*Z_i'|²=2. Moreover E L₁L₂≥0 since in real coordinates this is the squared Frobenius norm of the cross second moment. Hence E(D₁−D₂)²≤2V+16. Expanding the other term gives

    E |B₁−B₁'|² |B₂−B₂'|²
      = 2J+2+2|E B₁ B₂|²+2|E conjugate(B₁) B₂|² ≤ 2J+4,

by zero means, orthogonality and Cauchy–Schwarz. Using the two-by-two eigenvalue formula and Jensen on its square root gives the stated bound. The computation permits complex frames without assuming vanishing pseudo-covariance.

## BR1216B · PROVED · Overlap coverage

If ρ≤5/6 and on each side V≤1/8 and J≤2, the inner radicand is at most

    1+1/64+25/18 < 196/81.

Thus each S is strictly below 1/3. For ρ≥5/6 use WS1215B directly at second Gram I/2, t=1 and first normalized overlap ρ. Its estimate gives

    4H ≤ √(3/2 + √(1−ρ²)/2)
       ≤ √(3/2 + √11/12) < 4/3,

since 11/144<25/324. This part requires no row assumptions. Together these exclude one third uniformly for the specified class. Perfect balance suffices because |B_i|²≤2 pointwise and E|B_i|²=1. At zero overlap the J term drops out entirely. More generally the first test suffices whenever V/8+ρ²(1+J/2)<115/81 on both sides.

For nonvacuity, at ρ=0 use five Fourier columns per side for the signal and four orthonormal ancillary projections, all entries of modulus 1/√5. For arbitrary ρ choose instead eight equally weighted rows indexed by independent signs u,v,w. Take s constant, A₁=u, A₂=ρu+i√(1−ρ²)v, B₁=w and B₂=uw. These have the required Gram and unit pointwise moduli. Reverse the sign of ρ on the right. Combining columns with the prescribed normalization yields an isometry and hence a passive completion.

## OPEN

Row balance is an additional hypothesis. Neither the sector equality nor measurement blindness enforces it. In particular large intensity ratios near weak signal rows can make V or J ineffective. Arbitrary unsaturated frames with cross-family overlaps remain outside this proof. No general vacuum advantage, device feasibility or priority conclusion follows.
