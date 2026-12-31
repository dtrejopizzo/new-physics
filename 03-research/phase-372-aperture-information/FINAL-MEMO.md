# CLOSED · Incident information versus aperture recovery

## Record check

[371-1](../phase-371-positive-band/FINAL-MEMO.md) reopens with independent input. [Search](bibliography/). Priority OPEN. The active signal is the **entire** parameter-bearing input sector. Correlated source preparations such as PBL2 need not satisfy the hypothesis.

## API1 · PROVED · A channel comparison for arbitrary incident states

Let a finite-dimensional incident one-particle signal space S be injected by an isometry V into a possibly infinite field. Write E for its orthogonal complement. Assume a product in the graded sense with a parameter-independent even environment on E. A sharp sea below an electron-only S is allowed. Let Q be the accessible one-particle projection, for example a time window, and G=V*QV. Only the CAR of ran Q is observed.

Every finite-mode record in this aperture is simulated by an unrestricted POVM on the incident signal. Indeed include the finitely many environmental projections of the observed modes, use the finite occupation ordering with signal first, embed the record effects there and take the partial expectation with the fixed environment state. This preserves positivity and the identity and gives identical probabilities for every input label. Independent copies and adaptive finite protocols follow by including the whole finite tree of modes. More generally the same unital positive map extends by norm continuity to the CAR algebra because the finite restrictions agree and are contractive on self-adjoint elements. Therefore no bounded-reward decision advantage over arbitrary incident POVMs is possible under this hypothesis, including continuous estimation. This does not simulate a constrained passive receiver with free resources.

## API2 · PROVED · A counter-matched aperture penalty

Now assume a gauge-invariant Gaussian input covariance C=A⊕F in incident coordinates, with mI≤A≤(1−m)I for 0<m≤1/2 at the point studied. The Hermitian tangent T acts only on S. Take 0<lI≤G≤uI≤I, using l and u for the extreme eigenvalues. Let I₀, I_Q and I_s denote optimal directional Fisher information with at most k passive orthogonal counts on the incident S, on ran Q, and on ran QV respectively, before any additional readout noise. Write v=[m²+(1−m)²]/2 and v_l=[(ml)²+(1−ml)²]/2. Then

    m(1−m) l² I₀ / v_l ≤ I_s ≤ I_Q ≤ I₀ / [1+(m/v)(1/u−1)].

PSC1 applies to each chosen finite compression. If a selected covariance has kernel or unit eigenvectors, these modes lie in the global kernel of C or 1−C by positivity. They have no signal component by the strict signal bounds and remain fixed. Remove them for the upper bound. For the lower bound ran QV has strictly interior covariance by l>0.

For an aperture score H=QHQ of rank at most k write its incident blocks as X,Y;Y*,Z. Its numerator is (Tr TX)². Its variance is

    V_A(X) + Tr A Y(1−F)Y* + Tr(1−A)Y F Y* + V_F(Z),
    V_A(X)=Tr A X(1−A) X.

The middle terms sum to at least m||Y||²_HS, and the last is nonnegative even for a projection sea. Moreover

    ||Y||²_HS ≥ Tr X(G⁻¹−I)X.

Indeed HV has signal projection X in incident coordinates. Its projection onto ran QV is QV G⁻¹ X, of squared Hilbert–Schmidt norm Tr XG⁻¹X. Subtract ||X||²_HS. Diagonalizing A shows m(1−m)||X||²_HS≤V_A(X)≤v||X||²_HS by the symmetrized occupation weights of DPA3. This proves the upper bound by the rank of X. The sharper direction-dependent denominator V_A(X)+m Tr X(G⁻¹−I)X can be retained.

For any incident score X take H=QV G⁻¹ X G⁻¹ V*Q. Its rank is at most that of X, it has the correct signal block and ||H||²_HS≤l⁻²||X||²_HS. In general the symmetrized weights may exceed 1/4, so a bound by one quarter for arbitrary H would be invalid. On ran QV the covariance and its complement are at least ml I by polar decomposition of QV. Thus the valid upper weight is v_l=[(ml)²+(1−ml)²]/2. This proves the stated lower bound. For a single rank-one score the occupation variance is at most 1/4, so the larger factor 4m(1−m)l² holds for k=1. For general k it also holds when the compressed covariance is scalar. The estimates compare optima at a fixed local point. Uniform directional bounds pass to scalar efficient information under the recorded design conditions of PSC2.

## API3 · PROVED · Sharp half-filled upper envelope for arbitrary accessible projections

At A=I/2, the upper factor is u/(2−u). To test sharpness take one incident mode f with occupation 1/2+θ and independent filled and empty modes p,h. Write d=(p+h)/√2, e=(p−h)/√2. Give access only to s=√u f+√(1−u)d and e for 0<u<1. Their covariance has diagonals 1/2+uθ,1/2 and cross √(1−u)/2. Counting s alone gives I_s=4u² at θ=0. The centered score with weights 1,1−u on their counts has variance [1−(1−u)²]/4 by Wick and derivative u. Its quotient attains 4u/(2−u), the API2 ceiling for two counters. Thus

    I_Q / I_s = 1/[u(2−u)],    I_Q / I₀ = u/(2−u).

A large relative recovery can coexist with vanishing retained information as u tends to zero. This is a projection example, not a proof of saturation for a sharp temporal window. The upper bound itself applies without a finite-mode truncation of that window.

## API4 · PROVED · The sharp temporal sea approaches the same envelope

This additional sharpness test was developed after API3. Fix a bounded time interval Q, negative-frequency projection P₋ and P₊=1−P₋. For any fixed 0<u<1 and finite signal dimension d, there exist positive-energy incident isometries V with G=uI for which, at A=I/2 and k≥2d, for every nonzero Hermitian direction T,

    I_s/I₀ → u²,     I_Q/I₀ → u/(2−u).

The construction uses the same source spaces for all directions. Receiver bases may depend on direction. No independent Gaussian state on the positive complement is needed other than vacuum. The global covariance is P₋+V A V*. The input can vary over a whole neighborhood of I/2.

**Construction.** Use [G6a](../phase-004-global-modes/SPECTRAL-CHECK.md), the single-interval spectral representation of QP₋Q as multiplication by λ on (0,1) with Lebesgue measure, reversing the spectral coordinate if required. Select d orthonormal profiles a_j in disjoint subintervals of width at most ε within ε of λ₀=1−u/2, and d more h_j in disjoint subintervals of (0,ε). All 2d supports are disjoint. Take ε sufficiently small at fixed u. For a normalized profile z write

    Rz = P₊ (1−QP₋Q)⁻¹ z,    ||Rz||² = ∫ |z(λ)|²/(1−λ) dλ,    QRz=z.

The inverse acts on the aperture space only and is bounded on the selected supports. The identities follow by compressing P₊, and images of disjoint profiles remain orthogonal. Set α_j=||Ra_j||² and β_j=||Rh_j||². These tend to 2/u and 1 respectively. Put

    w_j=(1/u−β_j)/(α_j−β_j),
    s_j=√w_j a_j+√(1−w_j) h_j,    e_j=√(1−w_j) a_j−√w_j h_j,
    V_j=√u R s_j.

Weights lie in (0,1) and tend to (1−u)/(2−u). Thus V has orthonormal columns in positive energies, QV_j=√u s_j exactly, and e_j are accessible orthogonal references with zero incident signal component.

**Limit and control.** All entries of the compressed sea between distinct pairs vanish. Within each pair in order s,e the entries tend to

    [ (1−u)/2    √(1−u)/2 ]
    [ √(1−u)/2      1/2   ].

Indeed only the a contribution survives, with multiplier λ₀. Errors are O_u(ε) by bounded derivatives of the reciprocal on these supports and of the mixing formulas near the interior limiting weight. Adding the signal gives the limit of API3 on every pair at the center, with derivative uT in the signal block only. Rotate both banks by the same unitary diagonalizing T. In the limit the covariance is unchanged at the center and the derivative is diagonal in the first bank. The score with weights t_j and (1−u)t_j on each pair, for eigenvalues t_j of T, has derivative u Σ t_j² and variance u(2−u) Σ t_j²/4. The ratio tends to the upper bound since I₀=4 Σ t_j². For finite ε the variance error is O_{u,d}(ε) Σ t_j² by the quadratic trace formula. On the signal bank alone the covariance tends to I/2, so PSC1 gives I_s=4u² Σ t_j²+O_{u,d}(ε) Σ t_j². The estimates are uniform after normalizing the tangent. No point spectrum or singular generalized eigenmode is used.

For example u=1/4 gives a limiting factor 16/7 over the aperture signal bank but only 1/7 of incident information. This is recovery of otherwise lost information. It is not an increase over the unrestricted incident experiment. The construction works for three imaginary skew directions as well, but imposes no equality of the physical marginal densities. A common multiparameter measurement does not follow from separate directional optimality.

## OPEN

Price spectral concentration in physical frequency and control bandwidth. The constructed positive-energy orbitals need not have finite energy moments. Test a shared finite-copy reconstruction against all matched signal and marginal strategies. Thermal robustness, calibration and hardware feasibility remain open.
