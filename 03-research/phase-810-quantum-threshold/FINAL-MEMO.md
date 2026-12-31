# CLOSED · Coherent storage does not remove the quarter-turn exponent

## Record check

[809 THF2](../phase-809-threshold-filter/FINAL-MEMO.md) cancels the third Fourier mode but THF3 differentiates a scalar likelihood. [804 PHT1](../phase-804-paid-phase-transfer/FINAL-MEMO.md) fixes the input before readout. [808 LRF4](../phase-808-long-reference/FINAL-MEMO.md) converts trace information bounds to field risk. [Search limits](bibliography/README.md), [check](checks/score.py), [receipt](experiments/score.txt). The instrument loss accounting was developed during analysis. Priority OPEN.

## QTH1 · PROVED · Matched-input comparison

At the memory entrance to readout each fresh state is a direct sum of a fixed phase-independent complement and a qubit of mass W with equatorial Bloch vector κ exp(i(θ+δ)), as in CPF1 before readout loss. Put τ=Wκ². Use the private pilot model MVR1 with m≥2. Allow arbitrary finite quantum memory and arbitrary finite-outcome quantum instruments choosing subsequent **classical** queries. No dimension bound uniform in N is needed. Inputs are independent given the predetermined nuisance path and selected queries. No coherent superposition of queries or entangled source preparations.

For 0<c=cos d≤1/(4·10⁸) with 0≤d<π/2 the scalar and field minimax orders are those of THF1 with budget

    B = N τ² c².

At d≥π/2 the worst risk stays of constant order. The small cutoff is sufficient for this asymptotic theorem, not a physical scale. A memory can still improve constants. The comparison gives both receivers ideal access to the same captured input. The upper rate needs only separate random X or Y measurements on the code with zero on the complement. Twice the signed outcome along the chosen complex axis has expectation Wκ exp(i(θ+δ)) and second moment 4W. Hence MVR2 paired ordering and its field construction apply with T=τ. A constant-budget case includes τ=0. This comparison does not replace a speed-limited readout by an equally priced unrestricted instrument.

## QTH2 · PROVED · Score calculus with an instrument

For a positive matrix R use J_R H=(RH+HR)/2. Use primal norm squared Tr H* J_R H and dual norm squared Tr E* J_R^+ E, denoted |H|_R² and ||E||_R². The plus is the inverse on the range. Tangents used below vanish in the kernel-kernel block. All vector derivatives use the sum of squared component norms. For a normalized record R, the symmetric logarithmic score S solves ∂R=J_R S and has squared primal norm equal to trace SLD information. For a Fourier matrix F of a positive ensemble averaging to R define

    E_F = ∂F − (SF+FS)/2.

The score is Hermitian componentwise. Write J_F S for the symmetrized product even when F is complex. The Fourier matrix factors as R^(1/2) C R^(1/2) with ||C||op≤1 by scalar Cauchy–Schwarz on the ensemble. For any such factorization with bound r,

    ||J_F H||_R ≤ r |H|_R   for Hermitian H,     ||F||_R ≤ r √Tr R.

Indeed pair against a complex test K. The two trace terms are bounded by r |H|_R times the Hilbert–Schmidt norms of K√R and √R K respectively. Average and use quadratic mean. Set H=I for the second claim. The primal and dual norms split orthogonally across diagonal and off-diagonal blocks for block diagonal R.

Under any parameter-independent channel the dual norm contracts by adjoint Schwarz on both K*K and KK*. For a channel from R to R' with score S', let e²=|S|_R²−|S'|_{R'}². Then

    ||E_{F'}||_{R'} ≤ ||E_F||_R + e.

To see this dilate by an isometry V and trace an environment, writing the dilated state and matrices with bars. The old score V S V* and the lifted S'⊗I differ in primal norm by e since their real inner product is Tr (∂R')S' summed over parameters. Subtract the two symmetrized products and use the preceding bounds before tracing. This includes instruments with retained classical labels. One may work throughout on the support at the parameter point. In this model supports are locally constant for fixed transcripts: the fresh marginal below is bounded above and below by constant multiples of the midpoint product, and parameter-independent channels preserve such comparisons. Fixed complement null spaces are harmless.

## QTH3 · PROVED · Two hidden modes and the visible increment

Use the same independent increment prior as THF2. With its notation 0<k≤10^(−8) and |l|≤1−1.49k since (1+l)/k=(6c+2c²−8c³)/(4c−4c³). Immediately before each query the joint record, averaged over the offset, has matrix R. Its unnormalized operator Fourier coefficients at orders 1,2,3 are kX,Y,0. The matrices X,Y have relative contraction bound one by prediction from the preceding posterior. At a reset both vanish. Records include the classical controls as direct sums. Use a parameter vector with query gradients of norm ≤D at every fixed transcript.

Append the fresh sample before applying the next instrument. For each label write the sample as M+exp(iδ)U+exp(−iδ)U*, where M has code block W I/2 and fixed complement, U is one off-diagonal code entry of modulus Wκ/2 carrying the query phase. Write juxtaposition below for tensoring within a classical label. With R₀=RM, the new marginal and predicted moments before the next instrument are

    P = R₀ + k X U + k X* U*,
    X₊ = k X M + Y U + R U*,
    Y₊ = l (Y M + k X U*).

The absent term uses the zero third coefficient. These identities follow by multiplying the harmonics before independently shifting the offset. A channel can act before or after this shift since it does not see the hidden variable. For d≥π/2 use independent ±π/2 increments instead. The first predicted coefficient is then always zero, so by induction every visible output is independent of the field.

Put a=||E_X||_R, b=||E_Y||_R, s=√τ D. In product dual norm tensoring by M is isometric, while tensoring by U or U* multiplies the norm by √(τ/2). This follows entrywise in an eigenbasis of R and the code basis of M. The three slots M,U,U* are orthogonal. Also ||X||_R²≤2τ before every shot. Indeed after appending, its squared norm is at most (k²||X||_R²+τ)/(1−k) by the X₊ formula and P≥(1−k)R₀. Then use channel contraction and initialization. The order bound follows from the off-diagonal contraction of P−R₀ relative to R₀, at most k. Throughout, P and R₀ norms compare by factors √(1±k) on primal norms and their reciprocals on dual norms.

Let Δ be the score of P minus the old score tensored by identity and g=|Δ|_P. The old score is still the marginal score, so the increase in visible information is exactly g² by orthogonality. The residual J_P Δ contains only off-diagonal terms k(E_X U+X ∂U) and their adjoints. Consequently

    g ≤ 1.01 k √τ (a+√2 s).

Write a₊,b₊ for the residual norms using the score of P. For X₊ the raw derivative after subtracting the old score, then correcting by Δ, gives

    a₊ ≤ 1.01 k a + 0.72 b + 2s + g.

Indeed the two off-diagonal contributions have total norm at most √(τ/2)(b+2D) before norm comparison, and the score correction costs at most g.

For Y₊ we need a finer estimate. In product primal norm |Δ|_{R₀}≤1.01g. Its part diagonal in the fresh code basis (including the entire complement) has norm ≤1.01kg, since J_{R₀}Δ=J_P Δ−J_{P−R₀}Δ and the first term is off diagonal. The diagonal part of J_{Y₊}Δ therefore costs at most 2.02kg in product dual norm: the diagonal multiplier has relative bound one and the off-diagonal multiplier at most k. Its off-diagonal part costs at most 2g by the same bounds. Here projecting on the code diagonal preserves Hermiticity, and the product basis may diagonalize the complement separately. The raw derivative has diagonal norm |l|b and off-diagonal norm at most k√(τ/2)(a+√2 s). Thus with Z=a+2s,

    b₊² ≤ [(|l|b+5k²Z)²+(6kZ)²]/(1−k)
         ≤ (1−0.9k)² b² + 40 k² Z².

Apply (x+y)²≤(1+k/20)x²+(1+20/k)y² to the first square. The coefficient of b² is at most (1−0.9k)² and the remaining coefficient divided by k² is bounded by [25k(k+20)+36]/(1−k)≤40.

## QTH4 · PROVED · Charging the loss of each adaptive decision

For nonnegative time norm A=√Σ a², C=√Σ b², G=√Σ g², E=√Σ e², S₀=√N s, summing before the instrument and applying QTH2 and triangle gives

    G ≤ 1.01 k √τ (A+√2 S₀),
    A ≤ 1.01 k A + 0.72 C + 2S₀ + G + E,
    C ≤ √[(1−0.9k)² C² + 40 k²(A+2S₀)²] + E.

Initial values vanish and resets can only delete terms. To control C, if C≤E there is nothing to prove. Otherwise square after moving E to the left. This gives (1.8−0.81k)k C² ≤ 2CE + 40 k²(A+2S₀)². The positive root and √(x+y)≤√x+√y yield

    C ≤ 1.12 E/k + 5√k (A+2S₀).

Substituting and using k≤10^(−8) yields A≤0.82 E/k + 3 S₀ and G≤0.85 E + 5 k √τ S₀. In particular the sum of visible gains minus instrument losses satisfies

    G²−E² ≤ 25 k² τ S₀²/(1−0.85²).

This follows by maximizing the right quadratic in E≥0. No derivative of the hidden posterior was discarded when a quantum decision became classical. The final trace information is precisely this telescoping difference, including any final measurement as a channel. It is O(Nc²τ²D²). Applying the prior argument of LRF4 proves the two lower bounds, including the simultaneous weak-capture limit.

The receipt checks moment and conservative recursion coefficients on a rational grid. The analytic argument handles arbitrary finite memory size. No hardware, priority, or universal quantum uncertainty claim follows. Next test whether repeated records with higher harmonics evade the quarter-turn obstruction under explicit preparation costs.
