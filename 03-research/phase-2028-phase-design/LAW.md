# Phase information over passive designs at the reflection point
## Record check
[Design](DESIGN.md), [sources](bibliography/), [ellipse](../phase-2024-passive-delay/LAW.md), [state](../phase-2025-two-ports/LAW.md), [finite compression](../phase-2026-span-frontier/LAW.md), [nuisance](../phase-2027-calibrated-clocks/LAW.md). The endpoint imbalance comparison and numerical margins were added after the design. No priority assertion.

## FD2028A · PROVED · A local calibrated design law
Keep the two outputs, passive parallel arms, clocks h₁,h₂ in [0,1] with separation at most s, and scalar background and gain box of CC2027. Work at θ=0, with squared phase in radians and Fisher information per incident preparation. Use SF2026B's feasible clocks, hull and contraction C. Write A,B for its selected response columns, r,Z,γ as in PS2023, and define
    w=√(gγ/Z)(A+rB),   z=√(gγ/Z)rB.
Then the captured covariance is bI+ww* at zero and its derivative is i(zw*−wz*). Put t_j=|w_j|², d_j=−2 Im(conj(w_j)z_j), t=Σt_j, d=Σd_j,
    λ=b+t,   V=λ(1−λ),   L=λ+b−2λb.
Here t≤gγ by one-particle contraction before the two gates (different spatial modes are orthogonal), so all density eigenvalues are bounded away from zero on this box. The direct-count objective is
    F_D=[(1−b)/(1−b−t)+b/(b+t)] d²
        +Σ_j (d_j−bd)²/[b(1−b)+t_j−bt].
Indeed the empty and double probabilities are (1−b)(1−b−t), b(b+t) and the single cells have the displayed denominators by TP2025B. Differentiate and sum squared derivatives divided by probabilities.

With coherent access the objective is
    F_Q=d²/V + 4 |det[w,z]|²/L.
For t>0 rotate w to (√t,0). The diagonal changes are those of independent occupations λ and b with rates d and zero, giving d²/V. Only the single sector changes off diagonal, by modulus √t times the perpendicular component of z, equal to |det[w,z]|. For density ρ and derivative ρ' the symmetric logarithmic derivative S solves ρ'=(ρS+Sρ)/2, hence S_ij=2ρ'_ij/(ρ_i+ρ_j) in an eigenbasis. The off-diagonal terms in Tr ρS² give the second term since the single sector mass is L. For t=0 the derivative vanishes. Cauchy–Schwarz on each effect bounds classical information by Tr ρS² and spectral measurement of S attains it. Here it suffices to rotate the single sector then count since the other sectors are scalar. Equality for direct counts requires and suffices that S be diagonal in the measured basis: equality in the effectwise inequality forces each measured basis vector to be an eigenvector since ρ is invertible.

## FD2028B · PROVED · Optimizing without a calibration oracle
The sharp local information for either record E at fixed b,g is max F_E over SF2026B, including arbitrary finite or continuous arm splitting. The same upper bound holds per shot with adaptive classical settings, and the local precision is attainable asymptotically with unknown common b,g. This is a pointwise local assertion, not a uniform finite-sample guarantee on the whole phase interval.

For the upper bound grant b,g. Conditional scores of classical experiments add with zero cross terms. Even a retained memory cannot beat the coherent sum: the symmetric information equals the supremum over measurements as above, is nonincreasing under channels by effect pullback, and adds for a fresh tensor product since the two centered scores add on different factors. For a classical history with conditional quantum memories the information is the classical history information plus the average conditional information by the block score formula. Thus appending a fresh state selected by classical history adds at most the maximum single-use value. For general history spaces this also follows directly from the quadratic variational form sup_X(2 Tr ρ'X−Tr ρX²) over bounded Hermitian tests. Completing the score square proves it in finite dimension. Under a common channel the pullback square inequality proves contraction. On a classical field adding the fresh bounded centered score increases the bound by at most its maximal squared norm: split a joint test into its partial expectation in the fresh state and the residual with zero partial expectation. The square cross term vanishes, the old derivative sees only the expectation, and the fresh derivative sees only the residual, bounded by completing its square. This argument applies pointwise with the nominal fresh state fixed in the split, so it requires no derivative of the feedback policy.

For attainment pair each design with its complex conjugate, conjugating the measurement too. At zero the outcome probabilities and nuisance derivatives agree and phase derivatives reverse for every b,g. Consequently the phase score is orthogonal to both nuisance scores. Use an even number m of order N^(2/3) of preliminary signal trials in the synchronous endpoint splitter (delays 0 and 1, common clock 0), with two output counts. At zero the total count roots identify b and b+g times the known positive total excess per unit gain, by the same sum and product argument as CC2027B. Here total excess is independent of recombiner and even in phase, since the two arm responses are real. The roots remain separated uniformly. Clip estimates to the box. Under θ=h/√N for bounded h these estimates converge in probability uniformly by bounded sampling variance and the nonzero gap. This training respects even s=0.

Use the remaining trials equally in a near-maximizing design at the estimates and its conjugate. Finite increasingly fine nets of the compact feasible set suffice. For Q choose the spectral basis of the estimated score. For D use the specified counts. Average the estimated scores and divide by their predicted per-shot information. At θ=0 the paired means cancel exactly conditional on training even with misspecified b,g. Near zero the conditional mean after division is θ(1+o_P(1))+O(θ²), and conditional variance times remaining sample size converges to the inverse optimum. Indeed probabilities are uniformly positive for rank-one readouts, first and second derivatives uniformly bounded, and the derivative of the score mean is the cross product of estimated and actual probability derivatives weighted by the estimated inverse probabilities. Uniform continuity on all bases gives the assertion without requiring continuous eigenvectors. The optimum is bounded away from zero by the synchronous construction below, so the estimates can use a fixed positive denominator floor below this bound. Bounded scores and the paired mean cancellation give convergence of scaled mean squared error to the inverse optimum on bounded local shifts. This does not give a lower bound against pointwise superefficiency at a single phase. For locally unbiased estimators the reverse inequality follows by pairing the error with the known-nuisance score and applying Cauchy–Schwarz.

## FD2028C · PROVED · A smaller positive optimization for direct counts
The maxima in B are attained since A is continuous on the compact reduction. At most thirteen arms suffice by SF2026B. For direct counts one may further use four real scores u_k, one per count cell. Maximize Σ(2u_k p'_k−u_k² p_k) over scores as well as apparatus. This equals F_D by completing the square. Scores can be restricted to a common finite interval by the uniform probability floor and derivative bound.

For fixed clocks and scores, write each cell probability as its value at zero excess plus Σ_j m_kj t_j. In order 00,10,01,11 the rows of m are
    (−(1−b),−(1−b)), (1−b,−b), (−b,1−b), (b,b).
The derivative is Σ_j m_kj d_j. Each row c_j of C therefore contributes the Hermitian form Σ_k m_kj(2u_k d_j−u_k² t_j). In the two selected coordinates this is a real multiple of the rank-one form |w_j|² plus a real multiple of the imaginary cross form. It vanishes on the complex line w_j=0, hence has at most one positive eigenvalue, also when padded to four coordinates. Thus replacing c_j* c_j by positive X_j with sum bounded by the hull matrix is exact by the rank reduction of SF2026C. The same separating argument gives a four by four positive dual dominating both forms, plus the constant term from the off probabilities. The score and clock maximizations are still required. No local numerical extremum is used as a certificate.

## FD2028D · PROVED · Exact optimum with a common clock
Let W(a)=√(gγ/Z)(k₁(a)+r k₂(a)), Z₁(a)=√(gγ/Z)r k₂(a) for the two real components of PD2024's k. Put t₀=W(0)², t₁=W(1)², Δ=|W(0)Z₁(1)−W(1)Z₁(0)|, and L_j=2b(1−b)+(1−2b)t_j for j=0,1 here only. Both W endpoints are positive by H. For s=0 both optimized values are
    4 Δ²/(√L₀+√L₁)².
Indeed give the experimenter every arm's gated mode before recombination. With synchronous gates the induced output is a unitary mixing of these modes followed by discarding unused modes, since the background is scalar and the excess vectors transform linearly. For a continuum arm distribution only the span of the two derivative columns matters, with an independent common scalar spectator on every finite complement. Equivalently first reduce to the finite arms of B. The arm columns are real after absorbing splitter phases, so d=0. Let M be the mean outer product of the real endpoint coordinates (α_a,β_a) in PD2024B under splitter probabilities for absolute relative delay a. The squared area of the two real columns is Δ² det M, by their two by two Gram determinant. The formula in A applies on their span.

The ellipse gives Tr M≤1 and M₀₁≥0, hence L≥L₀ M₀₀+L₁ M₁₁ by positivity of W endpoints. Also
    (√L₀+√L₁)² det M ≤ (L₀ M₀₀+L₁ M₁₁) Tr M
by dropping the squared off-diagonal and expanding a square. Equality is achieved at clock zero with arms 0,1 and weights proportional to 1/√L₀,1/√L₁. The single-sector score is purely imaginary off diagonal in the real arm basis, so a balanced quadrature combiner diagonalizes it. It can precede the common gates, giving direct counts the full coherent optimum.

## FD2028E · PROVED · All splitter and combiner angles for two endpoint arms
Now keep exactly two arms at 0 and 1 and both centers at 0 and 1 respectively. Let p be the first splitter probability, q the first combiner probability, φ the relative phase. Up to irrelevant output phases the two rows have coefficients in the endpoint coordinate basis
    (√(pq), exp(iφ)√((1−p)(1−q))),
    (−exp(iφ)√((1−p)q), √(p(1−q))).
This follows by reversing the order of relative delays in the second row. Set e=4p(1−p)sin²φ. Then
    t=q t₀+(1−q)t₁,    d₁=d₂,    d²=4Δ² q(1−q)e,
    |det[w,z]|²=Δ² q(1−q)(1−e).
These identities follow by expanding the two rows, whose complex determinant is √(q(1−q))(p+(1−p)exp(2iφ)). Therefore F_Q=4Δ² q(1−q)[e/V+(1−e)/L]. Since L−V=b(1−b)+t²>0, e=1 maximizes it.

For D, put u=t₁^{port}−t₂^{port} for the two row excesses. Their difference is
    (2p−1)(qt₀−(1−q)t₁)+4√(p(1−p)q(1−q)) W(0)W(1)cos φ.
Cauchy–Schwarz gives u²≤(1−e)t². In A the two single denominators are (L±u)/2. Thus
    F_D=d²[(1−b)/(1−b−t)+b/(b+t)+(1−2b)² L/(L²−u²)].
Because L>t, e/(L²−u²)≤1/L². At e=1 the imbalance vanishes, attaining all bounds. Both readouts optimize the splitter and phase at p=1/2, φ=±π/2. The remaining exact one-dimensional objectives are
    F_Q(q)=4Δ² q(1−q)/V,
    F_D(q)=F_Q(q)[1−b(1−b)/L]=4Δ² q(1−q)(1+t²/V)/L.
For Q the maximizing q is proportional to 1/√V₀ versus 1/√V₁ with V_j=(b+t_j)(1−b−t_j): divide V by q(1−q) to get V₀/(1−q)+V₁/q+(t₀−t₁)². For D take the largest objective among the interior roots of the derivative after clearing the strictly positive denominators. There are finitely many since it is rational and nonconstant. The direct endpoint maximum strictly exceeds the synchronous maximum by evaluating at D's synchronous weight from the preceding section.

## FD2028F · PROVED · What survives reoptimization
In the two-arm endpoint family even the best direct design has less than 0.93 times the information of the fixed coherent design q=1/2. Write x=|q−1/2|. The endpoint excess bounds in H give
    V(q)/V(1/2) ≥ 1−0.43x.
Indeed λ<1/2 throughout this family, so increasing t only helps V, and for decreasing t the fractional drop is at most g·0.092x/(b+g·0.214). Thus F_Q(q)/F_Q(1/2)≤(1−4x²)/(1−0.43x)<1.013 by a quadratic discriminant. Meanwhile b(1−b)/L>0.09 because (1−2b)/[b(1−b)] decreases and t<0.261. Multiplication proves the claim. The 2027 fixed-geometry ratio is not being asserted unchanged.

## FD2028G · OPEN · Scope of the global comparison
For all parallel paths and arbitrary clocks within span 1.5T the exact maxima in B exist and Q dominates D pointwise. Equality of global values is equivalent to a maximizing Q design with diagonal score in the original count basis, by compactness and A. D and E prove opposite behavior on two constrained subfamilies. They do not exclude an intermediate clock or a larger network surpassing the two-arm values. The next decisive dependency is a uniform direct dual certificate or a saturating design, not further decimal refinement of the endpoint comparison.

## FD2028H · NUMERICAL · Rational checks
[Output](experiments/control.txt) and [script](checks/control.py) give t₀/g in (0.259,0.261), t₁/g in (0.169,0.171) via the same cosine moments as [PD2024E](../phase-2024-passive-delay/LAW.md). Each moment error is below 10^(−12), positive combinations were bracketed by rational square-root bounds, and 10^(−8) padding covers polynomial and π error. The remaining checks test the ratio bounds and 261 rational Fisher identities. They are not a numerical search over passive hardware.
