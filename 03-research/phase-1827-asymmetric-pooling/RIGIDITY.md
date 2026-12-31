# A two-sided stability law for the independent equality family

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CY](RECENTER.md) by replacing the balanced deficit hypothesis with a measurable property of the chosen one-particle projection. [PW1825C](../phase-1825-pooling-window/FINAL-MEMO.md) already excludes a limiting premium at vanishing mixing by compactness. Here the estimates are quantitative in both directions. Rank cutoffs and constants were chosen after exploration. [Arithmetic replay](checks/rigidity.py), [margins](experiments/rigidity.txt).

## AP1827CZ · PROVED · Inverse stability

Use the continuous two-electron disk center, independent copies, common η=4/5 and a literal retained signal plane of dimension 2N. Let R be its missed projection, Q_i the local blocks, and J the mean of the two directional SLD informations divided by Nη². Assume 3 divides N. Define

    b = Σ Tr(Q_i−Q_i²)/N,     d = Δ²/N,

where Δ is the least Hilbert–Schmidt distance from R to a plane missing one balanced orbital on 2N/3 copies and all four on the rest. Then

    b ≤ d ≤ 60(b+5/9−J).

The normalized balanced deficit D/N of CY is at most d/2, since each comparison plane contains one balanced orbital per site and half the squared distance is its total missed overlap deficit. The first inequality follows by dropping the diagonal blocks from the squared distance and using idempotence.

### Local accounting including the rank budget

Use the coupled local majorant F from [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md), so NJ≤Σ F(Q_i). At one site write t=Tr Q, B=Tr(Q−Q²), q=max ⟨u,Qu⟩ over balanced unit u, and k the number of eigenvalues at least 1/2. Assign rank h=1 for k≤2 and h=4 otherwise. Use a maximizing balanced line or the whole site as the corresponding projection E. Put

    e=t+h−2Tr(QE)+|h−t|
     = 2(max(1,t)−q) for h=1, or 2(4−t) for h=4.

We prove F≤(5/18)(4−t)+B−e/60. Once summed, switching enough sites to meet the exact rank costs at most Σ|h−t|. Indeed a switch changes the first three terms by at most three since the line is contained in the full site. The total rank discrepancy is divisible by three. The corrected sum without the absolute terms is the squared distance to that comparison plane.

Write c=1/60, α=43/25, and x≥y≥z≥w for the eigenvalues.

* k=0. Use F≤1, t≤2B and e≤2+2t throughout. The intercept 1/9−2c and slope 1−2(5/18+2c) are positive.
* k=1. Let s be the first eigenvector's branch weight, v=2√(s(1−s)), X=(1−x)/x and l=t−x. Testing only that eigenvector with the [A](TRACE.md) score row gives F≤1−1/(1+5v²+2αX). Indeed scale the projected vector by 1/x, so the exterior cost is αX and the unit projector cross mass is v²/2. The tangent at denominator six gives F≤5/6−5(1−v²)/36+αX/18. Matching both branch directions gives q≥x(1+v)/2. Hence e≤2(1−x)+2l+1−v. Now X≤4x(1−x), 1−x≤2x(1−x), and l≤2[B−x(1−x)]. The one-site margins in the replay absorb these three costs separately.
* k≥2 and B≥1/10. Here e≤2(4−t) for k≥3. For k=2 use e≤2t. To avoid any comparison between t and 4−t, note that k=2 implies both t and 4−t are at most 2+2B. For k≥3 the same upper bound on 4−t holds. By [BU](ANGLE-COST.md), the required excess is at most (36/125−5/18+2c)(2+2B)≤B.
* For the remaining cases B<1/10, every large eigenvalue exceeds r=.88 and every small one is below 1−r, since r(1−r)>.1. Total deviation from rounding is at most B/r.
* k=2. Set a=((1−x)/x+(1−y)/y)/2≤B/(2r²). On either axis a unit test on each of the two leading directions has combined cost at most 7+2αa by A (trace two and cross mass at most one). Thus F in one direction is bounded by 1−2/(7+2αa). On the distinguished other axis use [BQ](HIGH-RATE.md) with tilt zero and g=2/3, giving Z/(1+Z) with Z=5/18+(α+4·536/(9·75))a. The trace average is invariant under axis rotation. Tangents at a=0 give the mean bound (5/7+5/23)/2+s₀B with

      s₀ = [4α/49 + (α+4·536/(9·75))/(1+5/18)²]/(4r²).

  Since q≥x/2, e≤3+2B/r (use t=x+y+z+w and the total rounding error). Also t≤2+B/r. The resulting affine margin is positive at B=0 and 1/10 by the replay.
* k=3. The leading three-plane intersects each branch plane in at least one line. In [AX](SPECTRAL-DONORS.md) each compressed block therefore has a largest eigenvalue at least w(z) in AX notation. This yields F≤α(1−z)/(z+α(1−z))≤α(1−r), below (5/18−2c)r. Here 4−t≥r.
* k=4. Use all four C tests with unit local weights. They reproduce twice the score before division by two, because the intact swap has two occupied orbitals. Thus F≤α Σ_j (1−x_j)/x_j /8 by the exterior cost in score units h₀=η²/2, dividing by 2h₀ and by four for the squared multiplier. Even the weaker α(4−t)/(2r) fits since B≥r(4−t).

## AP1827DA · PROVED · Direct stability

In the same model,

    J ≥ 5/9 − 300d.

This concerns the two SLD directions, without a simultaneous finite-sample optimality claim.

### A fourth-degree representation

Write σ for the actual product center and τ for the auxiliary independent-mode state of occupancy ν=2/5. Both have the same one-body matrix νI. At one site σ has weights 1,2,8 in units 1/25 on vacuum, each single and each of the two intact pairs, respectively, and zero elsewhere. Hence σ_site≤κ τ_site with κ=50/9 by the pair ratio. Write v=ν(1−ν)=6/25.

For a Hermitian coefficient matrix W on the two-particle wedge, let Q(W) be its normal-ordered two-creation two-annihilation operator projected off constants and quadratic operators in the τ inner product. Its τ norm is v||W||_HS. Indeed a matrix unit between disjoint pairs gives a four-distinct-mode word. With one shared orbital it gives a signed hopping word times the centered occupation of that orbital. A diagonal unit gives the product of two centered occupations. These are mutually orthogonal by independent occupations and charge changes and each has squared norm v². The construction intertwines orbital rotations since τ and the lower-degree space are invariant.

For all such W,

    Var_σ Q(W) ≤ κ² v² ||W||²_HS.

Group words by the set of sites they touch. Every nonempty local factor of degree below four has zero σ mean by parity or the common one-body matrix, so different supports are orthogonal after centering. For one or two sites use the density bound directly before centering. For four sites each factor has degree one, with identical local inner products under both states. For three sites the degree-two site is determined by local parity, so distinct choices are orthogonal. On that site use the density bound and on the two others use equality of the degree-one Gram matrices. Graded ordering changes only the fixed parity signs in these factorizations. This proves the variance comparison without a constant exponential in N.

### Rotation of an accessible trial

Fix a nearest equality plane. On its active triples take the exact directional score Y from [the partial trace](PARTNER-ODDS.md) at balance. It is the sum of (2/3−5n_z/3)H, with H the one-body partner swap and z the retained flag. Thus Y=Q(W) with W supported on the direct sum of the local wedges and ||W||op≤5/3, since 2/3−5ν/3=0. This formula also vanishes on doubly occupied partners. Let S be the full directional score. The residual S−Y is a sum of centered local terms of norm at most η each by orthogonal projection onto the retained state columns.

Choose a skew-Hermitian generator K taking the ideal plane to the given one via exp K. Principal-angle rotations in the mutually orthogonal two-planes give ||K||²_HS≤(π²/8)Δ² since θ≤π sin θ/2. Write H₂ for its infinitesimal wedge action, W_t=exp(tH₂) W exp(−tH₂). For the projection P onto all local two-particle wedges,

    ||H₂P||²_HS ≤ 6||K||²_HS.

Expand on the six wedges per site, use the two-term square bound, and count each orbital three times. The same bound holds on the transported support by commutation with exp(tH₂). Hence ||W'_t||_HS≤2√6(5/3)||K||_HS.

Set f(t)=⟨S−Y,Q(W_t)⟩_σ in the real state inner product. This linear functional of W_t has a Hermitian block-diagonal representative B on local wedges only. Indeed all multisite words have another centered factor. Each block has operator norm ≤η√κ v<1/2 by the one-site bound and Hilbert–Schmidt duality. We have f'(0)=0. Off-site rotations have no local diagonal wedge block in the commutator. On a single active site the score trial rotated locally cannot improve the rank-three directional optimum at balance (SD1819A gives v_branch² times the balanced value for both axes). The directional variational objective therefore has derivative zero there, equal to twice the corresponding residual pairing. On omitted sites the trial is zero.

Expand f'' using the double commutator. Each of the four signed products in the trace is bounded by 6||K||²_HS ||B||op ||W||op by Hilbert–Schmidt Cauchy on the two factors adjacent to H₂, using the two support bounds. Thus |f''|≤12(5/3)||K||²_HS. In the SLD variational formula use Q(W_1) centered in σ, which is accessible. Relative to Y the loss is at most

    2|f(1)−f(0)| + Var_σ Q(W_1−W)
    ≤ [12(5/3)+24κ²v²(5/3)²] ||K||²_HS.

The ideal sum per direction is Nη²5/9. Division by Nη² and π²<10 proves DA.

## Consequence and boundary

For sequences with b→0, approaching or exceeding 5/9 up to o(1) forces d→0. Conversely d→0 forces b→0 and J→5/9. These implications also give J≤5/9+59b/60. Thus a persistent premium needs mixing on an extensive scale. This does not rule out that regime. In particular high J alone has not yet forced b→0.
