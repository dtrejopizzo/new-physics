# CLOSED · Randomized standards after the first count

## Record check

[631-1](../phase-631-split-loss-frontier/FINAL-MEMO.md) reopens with differential time dependence. [628](../phase-628-connected-port-law/FINAL-MEMO.md) gives the correlated-loss warning. [Search limits](bibliography/README.md). Substitution rate, quotas and numerical alternatives were selected after design. [Exact checks](checks/marks.py) give the [receipt](experiments/marks.txt). No priority claim.

## RMS1 · PROVED · A drift-free conditional mark

Keep the fresh inputs, stable first transmission a, supplied tag and uniform signal readout of SLF1. The first click Z has probability u=am. At each live attempt, given z, request the second bath port with probability r_z, otherwise measure signal. On a bath request randomly replace the second input with a known occupied mode with probability r, independently, 0<r<1. This consumes that read opportunity. Let M=1 denote a real, unreplaced input. At each request allow a different efficiency b, depending on the entire past, current first bit and request, committed before the private substitution coin. Assume no false counts and independent thinning of an occupied input with that same b whether real or substituted. No condition on the range of variation inside [0,1]. The first-stage read must not perturb the other bath number beyond the conditioning in SLF1.

The true conditional occupations are p₁=m+κ/m and p₀=m−aκ/(1−u). Given a bath request the click probability is b[r+(1−r)p_z]. Conditional on a click of positive probability,

    P(M=1 | click,z,past,request)=G(p_z)=(1−r)p_z/[r+(1−r)p_z].

Hence the two mark means coincide precisely at κ=0. This tests independence without estimating the absolute scale. Arbitrary adaptive thinning can terminate a stream. To bound a fixed quota, generate the click indicator first with the displayed probability and then draw the mark from its conditional law for clicks or nonclicks. This equivalent construction uses independent pre-generated Bernoulli streams for click marks. Bound the first k entries whether or not the experiment reaches k. Do not condition coverage on completing the quota.

## RMS2 · PROVED · Finite drift test with a power condition

Use 5000 first standards and 95000 live attempts, r₁=1, r₀=1/4 and r=1/10. Keep the first 1600 and 2600 click marks after Z=1 and Z=0 respectively. Report inconclusive on shortage. Reject independence for absolute mark-mean difference exceeding 0.094. For arbitrary b paths the false rejection probability is at most the sum of 2 exp(−2k·0.047²) over the two quotas by RMS1. No lower bound on b is needed for validity.

For power take m=0.1, a=0.95, h=0.02. The true probabilities are 0.2 and (m−0.2u)/(1−u). Their transformed gap is 1125/5719>0.188. For each z let b_jz be the conditional expected transmission on a request of that type at live trial j given pre-trial history. Suppose the average of these predictable values over the live horizon is at least 0.8 for each z almost surely. No per-trial lower bound is required. The total predictable click mass in that stream is at least

    μ=95000 P(Z=z) r_z ·0.8·[r+(1−r)p_z].

For k<μ the shortage tail is bounded by exp(−(μ−k)²/(2μ)). Indeed, for click count C and accumulated predictable mass A, exp(−tC+(1−exp(−t))A) has expectation at most one by iteration. Use t=(μ−k)/μ and 1−exp(−t)≥t−t²/2. Including first-standard error greater than 0.03 (tail 2 exp(−9)), both shortages and both mark deviations costs less than 0.005 by the receipt. This gives power above 0.995 at the stated alternative. If b is always zero, records do not depend on κ, ruling out uniform power over all drift.

## RMS3 · PROVED · Full-record information after paying for substitution

Return to local independence κ=0, m=0.1, a=0.95 and stable signal transmission s=0.96. Keep the same allocation. Include nonclicks and all substitution labels for this information comparison. The quotas are only for the test. Consider regular interior b histories with separate nuisance values allowed at every request history. For fixed p and request efficiency b, the two Bernoulli probabilities are bp and b. Eliminating b leaves information for p

    I(p,b)= b / [(1−bp)p/(1−r) + p²(1−b)/r].

Indeed in observable coordinates bp and b the inverse information for their ratio is the sum of squared partial derivatives times the two inverse Bernoulli informations, weighted by the inverse allocation fractions. This is the Schur complement per randomized request, not a proposal to estimate each b from a single observation. Conditional scores have mean zero given past, so squared directional score norms add in expectation. Minimizing separately over the thinning direction at each history only reduces the norm further than any more restrictive shared drift model.

At independence and fixed m, I is increasing and convex in b on the unit interval by its positive linear-over-decreasing-affine form. If the expected transmission averaged over requests of each type is at least 0.90, Jensen bounds each average information below by I(m,0.90). Here the average means the sum of expected requested transmissions divided by the expected request count. It is a stronger power-of-apparatus assumption than RMS2. Parameterize by u,m,κ. At κ=0 the p derivatives in u vanish and the common m derivative is one. Dropping first-standard information about m for a lower bound, eliminate this common intercept by the two-row weighted variance of the κ slopes 1/m and −a/(1−u). Relative to SLF2 at b=0.90 this multiplies Y by at least

    [1/(1−r)+m(1−b)/(r(1−bm))]^(−1).

The signal fraction X is unchanged since substitution occurs only on bath requests. Phase and transmission directions of the signal remain orthogonal by reflection and disjoint from bath scores by conditioning. The exact normalized fractions satisfy

    X=10317/20000,    Y≥2368521/4651700,    X+Y>1.02.

This beats the [629](../phase-629-signal-bath-frontier/FINAL-MEMO.md) lossless prechosen two-plane sum at the same local point with references charged. It is a Fisher bound on the complete statistical model, not an efficient estimator guarantee under growing nuisance dimension. RMS2 establishes an operational test separately, at a different parameter point. The extra occupied standards, switching and feed-forward are physical resources. The comparison counts attempts and read ports, not energy or preparation costs.

## RMS4 · NO-GO · Substitution-dependent response

If the detector can identify a standard and assign different transmission, a null can reproduce a nearby alternative. Keep m,a,s and the reference response fixed. Under independence set the live second transmission in branch z to b p_z/m instead of b, which is interior for sufficiently small κ at fixed interior b. This reproduces every conditional click probability and therefore the entire record. A private coin alone does not enforce physically identical transfer. Dark counts also invalidate the cancellation unless independently characterized.

## OPEN

Determine whether the Fisher advantage has an attainable record-level estimator with unrestricted predictable loss, or whether score projection around each drift path overstates what can be learned uniformly. Compare mark-only information and a least favorable randomized loss model.
