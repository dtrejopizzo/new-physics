# CLOSED · Arbitrarily clustered erasures under a run budget

## Record check

[635-1](../phase-635-correlated-transmission/FINAL-MEMO.md) reopens by changing the promise from marginal to pathwise availability. [Search limits](bibliography/README.md). Pilot design, constants and fixed refinement proxy chosen during analysis. [Rational bounds](checks/burst.py), [receipt](experiments/burst.txt). Priority open.

## BRC1 · PROVED · Uniform finite separation

Use CTM1's four continuum modes, fresh independent preparations, fair supplied tags i=0,1, equatorial phases β+iθ, independent diagonal bath with singles m in [.08,.15] and double probability h=m²+κ, |κ|≤w=.0051. Keep N=100000 and loss N times the sum of squared circular θ error divided by four and squared κ error divided by s², s=.1275. Fix any two binary availability strings a,b of length N, each missing at most 1000 entries, before private randomization and independently of inputs. Mixtures follow by conditioning. No false clicks or load dependence. The prechosen-plane minimax lower bound >3.692 from [FRG1](../phase-634-finite-risk-gap/FINAL-MEMO.md) persists since all-on strings are allowed.

### Bath

Select 5000 double standards uniformly without replacement over the entire run. Use their a and ab means clipped to [p,1] and [c,1], p=.989, c=.978, denoted Â,Ĉ. The L=95000 remaining attempts in chronological order use CTM1's switch: first bath click Z (availability a) triggers second bath read, otherwise read signal (both alternatives use b). D indicates double bath click. Estimate κ by mean D/Ĉ minus the ordered distinct-pair average of Z_i Z_j divided by Â².

Condition on the schedule. Live averages A,C of a,ab exceed p,c even after removing one live index for A. RMS deviations of Â,Ĉ from A,C over schedules are bounded by N/L times √(.01/5000), √(.02/5000) respectively. Indeed the sample minus complement equals N/L times sample minus population in differences, sampling without replacement reduces variance by the finite population correction (distinct draws have covariance minus population variance over N−1), and clipping contracts. The conditional mean is

    Ch/Ĉ − m²(A²−A(1−A)/(L−1))/Â².

Thus with M=.15 the RMS conditional bias is at most

    (N/L)((M²+w)√(.02/5000)/c² + 2M²√(.01/5000)/p³) + M²/((L−1)p²).

Center each Z_i at a_i m. Independence gives orthogonality of the quadratic residual to all linear terms and residual variance ≤2M²/(Â⁴L(L−1)) by identical and reversed pair matching. The linear terms before averaging are centered versions of D_i/Ĉ−2m A_{−i} Z_i/Â² with leave-one-out availability. Split by double and single click as in CTM1. Average second moment is bounded by

    (m²+w)(1/c−2pm)² + 4m²(m−c(m²−w))/p⁴

since the double coefficient is positive, average double probability Ch≤h and average single-only probability Am−Ch≤m−ch. Both summands increase by 1/c>4M+2w/.08 and 2cM<1. Scaled bath risk <1.856.

### Phase

Condition also on live tags and all first clicks. Selection does not disturb independent signal preparations. In the first 14000 live attempts retain the first k=5500 nonclicks per tag. In the last 81000 retain the first n=32800 nonclicks per tag. Shortage probability is bounded by the two count terms in f in the check by Hoeffding since each tag/nonclick probability is ≥.425. Use a default on shortage or undefined direction.

For each pilot choose a uniform Cartesian axis and independent fair polarity. Multiply the signed axis vector by twice the sign (twice the click minus one) and average per tag. Its expectation is t_i times the true unit vector by polarity cancellation, t_i≥t=1−1000/k. Mean squared vector error ≤4/k. Use the argument as pilot. An angular error |Δ_i|>z=.25 or zero vector requires vector error ≥t sin z. One of eight equally spaced projections then exceeds .92t(z−z³/6) since cos(π/8)>.92. Each projected summand lies in [−2,2], yielding the 16-fold tail in f. On good pilots the truncated second moment of each angle error is ≤P=4/(k t²(1−z²/6)²) by the same tangent geometry.

Read the quadrature perpendicular to each pilot with randomized polarity, multiplying the sign by polarity. Conditional mean of the average is μ_i=q_i sin Δ_i for signed true-minus-pilot error, with q_i in [1−1000/n,1]. Add arcsin of average divided by b₀=.985 (ratio clipped at ±.33) and difference the corrected angles modulo 2π. Deviations above .06 cost the last tail in f. On good events clipping is inactive. Since |q_i−b₀|≤.016 and 1−(z/b₀)²>.93, the squared population correction error in the difference integrates on good pilots to at most 4P(.016)²/(.93 b₀²) by differentiation and squared triangle inequality.

Before restricting refinement deviations the centered linear errors are orthogonal to that correction conditional on pilots, with variance sum ≤2/(n b₀²·.93). The second derivative in measured mean is below .5 throughout the clip interval in ratio coordinates. Independent nonidentical signs have centered mean fourth moment ≤(3+16/n)/n² by expansion, so both Taylor remainders together cost ≤.5√(3+16/n)/n<1/n in RMS on good events. Add this to the square root of the combined linear and population bound, square and add 10f for failures before multiplying by N/4. Scaled phase risk <1.734. All tails use reciprocal truncated exponential series as upper bounds.

Total risk <3.590. Outage duration never enters. Random scheduling requires no advance knowledge of tags or first clicks and no reordering of quantum samples.

## OPEN

CTM2 still excludes a guarantee from mean transmission alone. A pathwise budget needs independent hardware evidence. If detector loading responds to the standard choice, the sampling proof fails. Quantify admissible load response and the cost of verifying the budget without an oracle.
