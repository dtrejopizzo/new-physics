# CLOSED · Exact block length and worst-case rate without an absolute phase

## Record check

[412-1](../phase-412-band-reference/FINAL-MEMO.md) reopens with repeated unknown phase resets. [Search](bibliography/). Priority OPEN. The [enumeration](checks/) checks small weights independently of the proof. This is a result for the [translated-band continuum embedding](../phase-408-curved-records/FINAL-MEMO.md), with the calibrated local response of [CBR2](../phase-410-causal-band-router/FINAL-MEMO.md). The calibration and source hypotheses below are essential.

## Model

There are n≥2 bands and G groups of fixed size b. In each group the input seen by the local detector is (R_α ρ) tensor-powered b times. The phase increment α is fixed within that group and unrestricted between groups. It may be selected from the past before the fresh group. Copies are independent given the phase and past. No ancillary system carries information about the external phase. Use all density matrices on the specified span and loss

    d(ρ,σ)² = min_α ||ρ−R_α σ||²_HS.

This is a metric squared on orbits by compactness and unitary invariance. It deliberately gives no price to a change of absolute origin. The one-particle coherent ramp is on band labels, not a random shift of the aperture envelope. Each electron can use the same finite passive receiver with a calibrated unit-efficiency response A and unknown constant common η≥η₀>0, including null outcomes. Lower bounds grant arbitrary joint processing of the rotated copies.

## BLK1 · PROVED · Complete invariants and a finite degree bound

Write m=n−1 and D=max(2,2m−1). Give the upper entry X_ij for i<j weight j−i under the action exp(−iα(j−i)), and its conjugate the opposite weight. Retain the diagonal and all monomials of degree ≤D with total weight zero. A monomial uses entries with repetition. This description works also on X=ηρ.

Every invariant monomial factors into these. Remove zero weights and split any nonminimal zero-sum multiset into two shorter zero-sum lists. For a minimal list with largest positive P and largest negative magnitude Q, start positive and subsequently take a term opposite to the current partial sum. The required sign is available since the remainder sums to the opposite amount. Proper partial sums are nonzero and distinct by minimality. They lie in [1−Q,P], so length is at most P+Q. If P=Q=m the opposite pair alone is minimal. Otherwise P+Q≤2m−1. In particular no assumption of nonzero nearest-neighbor entries is used.

## BLK2 · PROVED · Uniform stability all the way to zero

Suppose the maximum absolute discrepancy of the listed complex moments between X,Y is ε≤1. Entries have modulus ≤1. Put δ=ε^(1/D), initially positive. The moduli of corresponding upper entries differ by at most sqrt ε≤δ by the squared-modulus invariants. Retain only pairs for which the smaller modulus exceeds δ and sort them in decreasing order of this smaller modulus w_j. Write k_j for the positive weight and u_j for the unit phase of X_j divided by that of Y_j.

For any integer relation among the first l weights, the corresponding product of u_j with signed integer powers differs from one by at most 2 times the relation's ℓ¹ length times δ/w_l. Indeed split into minimal lists. For a piece of degree h≤D the complex products have moduli at least w_l^h. Normalizing their phases costs at most 2ε/w_l^h ≤ 2δ/w_l. Telescope unit products. This applies to relations of arbitrary length.

We now construct a single phase β satisfying |u_j−exp(i k_j β)|≤C_n δ/w_j. Fit the first phase exactly. Given a fitted prefix through l−1 let g be the gcd of its weights and p=g/gcd(g,k_l). Choose integers a_j with Σ_{j<l} a_j k_j=p k_l by Bézout. The relation estimate and prefix errors imply

    |(u_l exp(−i k_l β))^p−1|
      ≤ [2(p+Σ|a_j|)+C_previous Σ|a_j|] δ/w_l.

Adding 2π times an integer divided by g to β leaves the prefix unchanged and gives every pth root of unity on the next coordinate. The distance to the nearest such root is at most the displayed left side: reduce the angle to [−π/p,π/p] and compare the two half-angle sines. This proves the induction, taking the maximum with the preceding constant. Only finitely many ordered weight lists occur at fixed n, so fixed choices of Bézout coefficients give a finite uniform constant independent of all amplitudes.

The discarded pairs have both moduli ≤2δ. Each retained discrepancy after alignment is at most the modulus difference plus w_j times the angular error. Together with the diagonal this bounds the orbit distance by C'_n ε^(1/D). At zero discrepancy take a decreasing positive tolerance and use compactness. For subnormalized states trace determines η; normalization multiplies the bound by at most (1+sqrt n)/η₀ by the trace inequality. This proves orbit separation and a uniform modulus without a spectral or coherence lower cutoff.

## BLK3 · PROVED · A single passive setting suffices at b≥D

Use A⁻¹ on the retained one-hot letter and zero on null. By CBR2 this bounded matrix Z has conditional mean η R_α ρ. For a degree h invariant, multiply the appropriate entries from h distinct shots of the same group. Its conditional mean is the invariant of ηρ independently of the phase. Average across groups. The centered products are martingale differences, so each complex mean has expected squared error at most L^(2D)/G where L≥1 bounds all absolute entries of Z. With J listed moments the expected squared maximum error is at most J L^(2D)/G.

Fit a subnormalized state of trace in [η₀,1] minimizing maximum moment discrepancy. Existence follows by compactness, and for finite alphabets and fixed sample size only finitely many datasets need choices. Its true moment error is at most twice the empirical error. Extend BLK2 above tolerance one by bounded diameter. Jensen then gives worst expected squared orbit loss O(G^(−1/D)), constants depending on n, response and η₀. This is an existence rate, not a useful numerical error guarantee at 100000 shots. CBR2 calibration is assumed; reuse of MAT1's linear update for nonlinear products has not been justified.

For three bands the two neighboring upper entries form a weight-one vector v and the remote entry is w of weight two. In addition to populations, vv*, |w|² and the entries of vvᵀ conjugate(w) supply the required invariants. If v vanishes the lone phase of w is arbitrary and irrelevant. With a single fixed unknown phase for the entire run one can instead average Z directly, project onto positive matrices of admissible trace, and normalize. The expected squared orbit loss is then O(1/N) for N electrons by the bounded second moment and the same trace inequality.

## BLK4 · NO-GO · Short groups and the cost of weak coherences

Use independent uniform phase resets as a least favorable prior on phase schedules. The average b-copy density has matrix entries equal to the weight-zero products of the original entries, all other products integrating to zero. Lower bounds for these averaged states apply to worst schedules since the target orbit does not depend on the schedule. With b=1 only populations survive.

For m≥2 set ρ±=I/n+τ H± where H± has real upper entries 1 at (0,m) and ±1 at (0,m−1), their adjoints below and all else zero. Choose instead to change the sign of the weight-m entry when m is even, keeping the weight-(m−1) entry positive in that case. Thus the changed entry has odd exponent in the primitive relation (m−1)·m−m·(m−1)=0. Since the weights are coprime, every relation with nonzero net multiplicity uses at least D=2m−1 factors. The primitive invariant changes sign. Hence the two matrices H are in distinct compact orbits at some distance c_n>0; the density orbits are separated by τ c_n. For m=1 take H₊ with the single real unit coherence and H₋ zero; squared modulus first distinguishes them at D=2. For all cases 0<τ≤1/(4n) gives minimum eigenvalue ≥1/(2n) by row sums. At b<D the averaged densities are identical, so worst squared risk is at least τ² c_n²/4 by the triangle inequality and averaging the two losses. No number of such groups suffices.

## BLK5 · PROVED · Matching rate even against collective measurements

For fixed b≥D call the two averaged block states P,Q. They satisfy Q≥(2n)^(−b) I. Each entry of P−Q is at most 2τ^D in modulus by the same relation argument (a changed product with equal positive and negative multiplicities cancels). Consequently

    χ=Tr[(P−Q)² Q⁻¹] ≤ 4 n^(2b) (2n)^b τ^(2D).

The squared trace norm of the difference is at most χ by factoring through Q^(−1/2) Q^(1/2) and Hilbert–Schmidt Cauchy. On G independent blocks the corresponding χ is (1+χ)^G−1 since 1+χ=Tr(P² Q⁻¹). Choose τ=c G^(−1/(2D)) with c>0 small enough for positivity and 4 n^(2b)(2n)^b c^(2D)≤log 2. Half trace distance is at most 1/2. Any measurement's outcome TV is at most this by the positive/negative decomposition. Integrating the common part of the two outcome laws and using the metric triangle inequality gives worst squared orbit risk at least τ² c_n²/8. Combined with BLK3 the fixed-block minimax rate is Θ(G^(−1/D)). The binary subfamily certifies a lower bound only; the upper procedure covers the full continuous mixed-state space.

## OPEN

[Enumeration](experiments/blocks.txt) checks minimal-weight lists through length 2m for n≤8. It does not certify the statistical constants. Find a practical estimator and nonvacuous orbit risk at the paid budget, or demonstrate why longer coherent groups are necessary. Priority must be checked against orbit recovery and invariant estimation beyond the quantum physics index.
