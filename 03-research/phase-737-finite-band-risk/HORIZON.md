# Strict failure of the local derivative relaxation at an optimal 100000-trial tree

## Record check

[737-27](POLICY.md) proves strictness at an optimized three-trial design. [FBR32](RECORD.md) pads a prescribed tree without optimizing its continuation. Here all 100000 choices are optimized at one fixed physical frequency. Searches and limits are in the [bibliography](bibliography/README.md). The exceptional count, support, variance ratio and width were chosen during analysis. [Check](checks/horizon.py), [receipt](experiments/horizon.txt). Keeping a common factor t in both numerator and denominator initially gave an inconclusive .95414 upper enclosure against .95 for pulse 2. Cancelling it before interval evaluation resolves that test. No priority claim.

## FBR37 · PROVED · Independent streams and one exceptional count

Consider two independent latent variables. Each action observes only its own variable on a fresh trial. The target is a sum of vector functions of the two variables. For every adaptive history the likelihood factors, so the posterior stays independent. For squared loss the optimal terminal action is the posterior mean and the expected reduction of posterior variance trace telescopes into the sum of expected conditional one-step gains. The conditional gain for either action depends only on its own previous results.

Suppose the second stream has initial gain b and no conditional gain above b. Along the first stream all gains through draw N−1 strictly exceed b. Its Nth gain exceeds b except at one interior count k of previous clicks, where it is strictly smaller. Then the unique optimal action rule, up to null events, samples the first stream N−1 times and takes the second precisely at that count.

Indeed generate both potential streams in advance. A realized policy takes prefixes of lengths N−j and j. Its sum of conditional gains is bounded pathwise by the first N−1 gains of stream one plus the larger of b and the Nth stream-one gain. For j≥2 it misses at least one earlier gain strictly above b. The stated policy attains the bound. A policy starting stream two before resolving the count has a positive chance of a completion other than k when both outcomes are possible, hence strictly loses in expectation. The comparison is of expected risk using conditional gains, not of realized squared errors.

## FBR38 · PROVED · Realization and exclusion of the other physical pulses

Use the rested four pulses at detuning 8.5, gain .95 and intercept .0005. Use [FBR36](POLICY.md) notation: P,Q are zero-target click probabilities for pulses 0,1 and U,V are the columns of the inverse matrix of their two signal slopes including gain. Let v(x)=x(1−x), N=100000, n=N−1, k=1035. Define

    h=k−nP,  t=(1−(1−2P)/(2h))/3,
    C=(1−3t)/v(P)²,  J=(1−t)/v(P),
    T=−nJ−Ch²+10,  δ=10⁻²⁸,
    K=(||U||/||V||) √(v(Q)/v(P)).

Take X=−1,0,1 with probabilities t/2,1−t,t/2. Independently take a centered binary Y of variance

    r=t δ² K √(1+δ²T).

Its two support points are the roots of y²−a y−r=0 where a=r(1−2Q)/(2v(Q)). Opposite signs give unique centering probabilities. The target is z=δ X U+Y V, so the actual first two click means are P+δ X and Q+Y. All constants depend on exact physical rows, not rounded estimates. The interval check gives .18<t<.21, C>1000, J>60, −10⁷<T<0, .5<K<2, and both column norms between 100 and 300. Consequently |Y|<δ, ||z||<1000δ, well inside the disk.

Normalize gains by G=||U||² t² δ⁴/v(P). For pulse 1 the initial normalized gain is exactly 1+δ²T. At posterior click mean w its unnormalized gain is ||V||²[(w−l)(u−w)]²/v(w), with l,u the two possible means. The log has strictly negative second derivative since 0<l<w<u<1. Its first derivative vanishes at Q by the choice of a. Thus no posterior gain exceeds the initial one.

### Stream zero

After m first-stream trials with j clicks the normalized gain is

    [Var(X | j,m)/t]² v(P)/v(P+δ E[X | j,m]).

Let L=(j−mP)/v(P) and D=j/P²+(m−j)/(1−P)². The likelihood relative to the center expands as 1+δXL+δ²X²(L²−D)/2 plus higher powers. Symmetry gives posterior mean tδL to first order and posterior variance

    t + δ² [t(1−t)(L²−D)/2 − t²L²]

through second order. Hence the even gain has constant term one and quadratic coefficient

    (1−3t)L²−(1−t)D−t(1−2P)L/v(P)
    = C(j−mP−h)² − mJ − Ch².

Here D=m/v(P)+(1−2P)L/v(P). For m<n this coefficient exceeds T by at least J−10. For m=n it equals T−10 at k and is at least T+C−10 at every other integer.

For a uniform remainder bound extend the width to a complex variable of modulus at most R=10⁻⁹. The relative likelihood product differs from one by at most u/(1−u)<.011 for u=N R/.01, by binomial expansion and P,1−P>.01. The normalizing denominator has modulus at least .989. Thus the posterior first moment has modulus at most .011t/.989 by centering, and the second at most 1.011t/.989. The normalized gain, interpreted with algebraic squares, is analytic and bounded by 100 on this disk, since the variance ratio has modulus below two and the Bernoulli denominator stays within 10⁻⁸ of v(P). Evenness and Cauchy's coefficient bound give remainder at most 100(δ/R)⁴/(1−(δ/R)²)<δ². The comparisons are strict at the stated finite width.

### Excluding pulses 2 and 3 even with feedback

For any pulse let A be its two signal slopes including gain, P_j its center probability and Z=z/δ. The physical load cap implies ||A||≤.17, so |AZ|<200. Also .002<P_j<.04. At every history of at most N arbitrary actions the likelihood relative to z=0 differs from one by less than 2·10⁻¹⁸ using u=N·200δ/.002 in the preceding product bound. The posterior density relative to this prior thus differs from one by less than 10⁻¹⁶, even on extremely rare branches.

The exact normalized gain is

    ||Cov(Z,AZ)||² v(P) / [v(P_j+δ E AZ) ||U||² t²].

Under the prior the covariance vector is t[(AU)U+K√(1+δ²T)(AV)V]. Replacing the square root by one changes it by less than 10⁻⁴⁰ using the checked bounds. Reweighting to any posterior changes it by less than 10⁻¹⁰: the product has norm below 200000, both prior means vanish, and the relative density error is below 10⁻¹⁶. The normalized square-root gain therefore changes by less than 10⁻⁹, using √v(P_j)>.04, ||U||t>18 and mean shift below 200δ. The limiting ratios for pulses 0 and 1 are exactly one by inversion. Those of pulses 2 and 3 are below .95 by the check.

Hence at every history a remaining horizon M≤N using only pulse 0 gains at least M(1−10⁻⁸) in expectation in these units. Starting with pulse 2 or 3 gains at most .96+(M−1)(1+10⁻⁸), strictly less. This eliminates these actions even if they could change future information. FBR37 now applies to all four choices. Interval arithmetic follows FBR36, with exact rational finite-width guards. No 10⁻⁵⁶ differences are decided by subtracting rounded gains.

## FBR39 · PROVED · Strictness survives optimization and continuous smoothing

Write p=P+δX and q=Q+Y. Select one prefix with k clicks in n trials. Give coefficient +1 to both of its q descendants. Give coefficient −1 to one pure p record of length N with k clicks and one with k+1 clicks. They exist by taking n-prefix counts k−1 and k+1 respectively and appending a success and a failure. This is a null statistic since all four likelihoods sum with these signs to

    p^k(1−p)^(n−k) [q+(1−q)−(1−p)−p]=0.

In the target direction given by the first row of [U,V]⁻¹ the estimated quantity is p−P. Let μ and w>0 be posterior mean and variance of p under the k-prefix. The two mixed descendants retain μ. The two pure records have the same p posteriors as adding a miss and a click to the k-prefix. As in FBR36, the weighted null inner product with the posterior estimator in this direction is

    p^k(1−p)^(n−k) w(μ−p)/[μ(1−μ)].

It is nonzero on some prior atoms. By FBR30 the derivative-only relaxation at this optimal tree strictly underestimates its Bayes risk. Taking the infimum over trees on the relaxed side preserves the strict gap.

There are finitely many deterministic trees at this fixed horizon. Optimal risk for each tree and the posterior coefficients depend continuously on the prior by strict positivity of the predictive masses at the witness. The unique optimal tree and the nonzero null test persist under sufficiently small weak perturbations. In particular there exist smooth full-support priors varying all calibration and signal coordinates with the same strict conclusion. No practical smoothing radius follows.

**Scope.** This is a fixed-frequency Bayes counterexample at the target horizon. The explicit support scale is deliberately tiny and the total variance is below 10⁻⁵⁰. It gives no macroscopic gain, full-band minimax separation, or experimentally detectable effect. It excludes removing the common-record correction merely by optimizing a long feedback design.
