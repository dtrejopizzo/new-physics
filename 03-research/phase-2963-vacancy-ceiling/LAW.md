# The complete captured state at rare vacancy
## Record check
[Design](DESIGN.md), [screen](bibliography/), [source](../phase-2961-rank-power/LAW.md), [tagged bit](../phase-2962-sector-power/LAW.md), [earlier crossover](../phase-2902-loss-crossover/LAW.md), [flag calculus](../phase-2959-herald-tangents/LAW.md). Reopen 2962-7. LC2902E already establishes the rate obstruction for a simpler contaminating bath. Test the additional fully occupied branch, all reference outcomes and internal nuisance estimation.

## VC2963A · CONDITIONAL · Access
Use RP2961D independently on each attempt with locked axes, fixed unknown v in (0,.99), fixed unknown t in (0,1), known mixture rule and disk |x|≤R≤.15 with R>0. Equal vacuum loss on all four modes includes aperture mismatch and any additional common attenuation. Keep the injection flag and the complete four-mode quantum output on success. Hide the source mixture label, failed state and loss drains. This is the finite-aperture chiral embedding there, not the full incident line. Grant collective access across trials for the lower bound. The upper procedure uses the four raw occupation readings after rotations, not the noisy product bit. No detector errors beyond the specified loss.

## VC2963B · PROVED · Exact reduction
Write l=1−t and measure reference B in its +X,−X modes. Before loss the successful components have weights v, (.99−v)/2, .01/4. They carry respectively (signal qubit ρ_x, plus), (full A, plus), (full A, full B), where ρ_x=(I+x₁X+x₂Y)/2. The two full-A branches have no residual disk dependence because successful addition to a maximally mixed single occupation gives the unique full state with probability half. Success probability is d=.4975+v/2.

All components are block diagonal in A total number and both reference occupations. The only informative flag G is A single and B minus empty. The reference plus orbital is occupied initially in every successful component and survives independently with probability t. It can be measured without disturbing A. The unnormalized weights contributing to G are vt, (.99−v)tl and .005tl²: the last term requires losing B minus. Full A after losing one particle leaves I/2. Thus

    L=v+(.99−v)l+.005l²,   q=Pr(G)=tL,   β=v/L,
    state given G = ρ_(βx).

All other blocks are independent of x. Resolving these commuting flags and retaining the one qubit on G is sufficient even for unknown v,t: the other states can be restored by preparing fixed empty, full or maximally mixed A and the recorded reference string. There are no interblock coherences to exploit.

## VC2963C · PROVED · Local limit including nuisance
For an interior qubit vector y the symmetric logarithmic derivative for variation u is u·σ+(y·u)(y·σ−I)/(1−|y|²), by substitution into the symmetrized product equation. Its squared norm is |u|²+(y·u)²/(1−|y|²). Let F be the classical flag information for (v,t), summing gradient outer products divided by probabilities for failure and all successful number flags in B. It is positive definite since success and conditional plus survival separately identify d and t. For disk direction h and nuisance direction b put u=βh+x(∇β·b), y=βx. The efficient SLD quadratic form is

    hᵀJ h = min_b { bᵀF b + q [ |u|²+(y·u)²/(1−|y|²) ] }.

This follows by separating the scalar flag scores and centered qubit derivatives. All mean commutators vanish: the Pauli cross product points along Z and y is equatorial. Thus the local Holevo trace functional equals tr J⁻¹. Indeed the inverse efficient Gram times projected SLDs satisfies all derivative constraints and has real Gram J⁻¹, while real least squares bounds every feasible trace below by the same number. No finite-copy joint attainability is assumed.

At x=0 the directional information per unit vector is exactly I=t v²/L even with unknown v,t. Measuring the corresponding A axis on G attains it for that direction. Any POVM obeys the same upper bound by Cauchy–Schwarz on each effect against the SLD, summed over outcomes. Independent copies have additive SLDs with zero cross means. For comparison the SP2962B uniform tagged product information divided by I equals κ²tL/[4(L+.005l²)]. This ratio includes axis randomization and bit errors. It is not a pure compression loss.

## VC2963D · PROVED · Finite collective lower bound
Compare x=(±h,0), h=min(R,1/(2√(nI))). These states commute in a common number and X basis. Any collective POVM on n copies is a stochastic processing of the corresponding diagonal strings. Single-copy affinity is 1−q+q√(1−β²h²)≥1−Ih². Product affinity and Cauchy–Schwarz imply TV ≤√(2nIh²)≤1/√2. On the common mass average squared loss is at least h² by the midpoint identity. Therefore worst risk is at least (1−1/√2) min(R²,1/(4nI)), even with oracle nuisance. Independent standards carrying no disk dependence do not help this pair. This is a two-point lower argument for the whole continuous disk.

## VC2963E · PROVED · Self-calibrated count upper bound
Choose X or Y fairly on A and measure B in its plus/minus basis. On G record twice the signed A outcome in the chosen coordinate and set the other coordinate to zero. Else record zero. The vector mean is g x with g=tv, and the empirical mean M has squared error around that mean at most 4q/n in expectation. Use empirical frequencies Q of G and D of delivery. For at least one delivery let T be the fraction of deliveries retaining B plus. Use

    ĝ = Q + T(1−T)[2D−1.985−.005(1−T)].

At population values this equals g by B. Its correction term is Lipschitz in T with constant 2 for 0≤D,T≤1 by differentiation. At fixed t its slope in D is 2tl. On positive delivery count K, conditional variance of T is tl/K and its mean is t. Since 1/K≤2/(K+1) and binomial averaging gives E[1/(K+1)]≤1/((n+1)d), its truncated mean square error is ≤5tl/n. Using Var D≤1/(4n), Var Q≤q/n and the squared three-term sum bound gives

    E[1_{K>0}(ĝ−g)²] ≤ 3(q+20tl+t²l²)/n ≤ 66t(v+l)/n.

Minimize ‖M−ĝz‖ on the disk, returning zero at ties or no delivery. By optimality g times the disk error is at most twice (‖M−gx‖+R|ĝ−g|). Thus squared risk is bounded by the smaller of 4R² and

    8(4+66R²)t(v+l)/(ng²) + R² exp(−nd).

Since (v+l)/3≤L≤v+l (use vl≤(v+l)/2), this matches D in order uniformly. No oracle values enter the estimator. This charges one pair of additions per attempt and retains both arm occupation totals and the necessary signs.

## VC2963F · NUMERICAL · Check
[Rational replay](checks/control.py), [output](experiments/control.txt) sum branch weights and verify the gain identity and directional comparisons at twelve points including the formal lossless endpoint. These finite checks do not establish the continuum argument.

## VC2963G · NO-GO · Scope of recovery
For fixed t strictly between zero and one, I is quadratic in rare vacancy. Even collective measurements cannot restore linear order in this model. For t bounded below and l=O(v), I is of linear order. The missing source label matters: if the prior vacuum event were revealed, the surviving signal on that branch would give directional information vt at zero. This changes the accessible algebra. The calculation neither prices such a label nor proves that every interacting bath has the same obstruction.
