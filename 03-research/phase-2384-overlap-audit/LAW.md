# Distinguishing visibility promises from measured confidence
## Record check
[Design](DESIGN.md), [screen](bibliography/), [VO](../phase-2383-visibility-overlap/LAW.md), [LP](../phase-2382-lane-products/LAW.md). The cut counts and window parameters were chosen by deterministic arithmetic screening, not by inspecting experimental outcomes.

## OA2384A · CONDITIONAL · Coverage contract
Use VO's nonnegative visibility family with ideal ceiling v*=77952581/320000000. A certificate of R≥.90 must fire with probability at most .05 whenever R<.90. Require power ≥.95 at R=1. Count each independent binary response as one preparation. Permit classical feedback and arbitrary turn choices, with no external gain oracle. Tests of the unknown phase itself are different experiments.

## OA2384B · PROVED · Aligned comparison
Restrict to a common multiplicative visibility t, so R=t⁴. Fix identical phases and trajectories in both worlds, even revealing them to the tester. Compare t=.974 (R<.90) to t=1. The experiment of N independent signs with mean t v* simulates every permitted protocol: at each requested phase multiply a fresh sign by an independent sign of mean the known cosine. The desired conditional law follows from its mean, and iteration gives the full record even with feedback. Unused trials can be ignored. Thus its optimal testing power upper bounds the original one.

## OA2384C · NO-GO · Shot budget
The count of positive aligned signs is binomial with success probabilities p₀=(1+.974v*)/2 and p₁=(1+v*)/2. Its likelihood ratio increases strictly with count, so reallocating any fixed null probability to larger counts maximizes power. The following upper tails already spend more than .05 under p₀ and therefore bound any level-.05 test from above under p₁.

| Preparations | Count at least | Power below |
|---|---|---|
| 100000 | 62116 | .664 |
| 250000 | 155058 | .948 |

Hence even 250000 responses cannot meet A. At 256000 the cutoff 158776 does give size below .05 and power above .95 for this aligned two-point problem only. This is not an upper bound for the original composite problem. No contradiction with VO's risk guarantee arises because it assumes the overlap condition.

## OA2384D · PROVED · A weaker certificate from the same data
Use LP's 830 matching pairs, 30 lanes per row, nominal normalization v* and all sliding windows of width w=60. Let Z be the complex average before disk projection. No new measurements are used. Condition on the order coins. Write r_i=a_i/(v*)² so r₀r₁=R. Each conditional row mean has modulus at most r_i, hence |E Z|≤R conditionally. At lag h<w let
    a_h=4(w−h)/((v*)² w²),  q_h=(2a_h+a_h²)/30.
By LP's overlap expansion each row covariance has modulus at most q_h. For their product the bound is q_h²+(r₀²+r₁²)q_h ≤ q_h²+(1+R²)q_h, since (1−r₀²)(1−r₁²)≥0. Denote this last expression by t_h and put V(R)=(t₀+2Σ_{h=1}^{w−1}t_h)/(831−w). It bounds conditional complex variance; there is no need to estimate order variance.

Declare R>.20 when |Z|>.625. Under R≤.20 the conditional false positive probability is ≤V(.20)/.425²<.05 by the squared deviation bound, uniformly over the permitted drift. At stable terminal phases and ideal response the conditional mean is z. Project along z and use the one-sided variance inequality to bound the miss probability by V(1)/(V(1)+.375²)<.106. Thus power exceeds .894 in that control case. This uses a fixed cutoff, not a scan over data-dependent widths. High power is not guaranteed for rapidly moving terminals.

## OA2384E · PROVED · Interpretation
A lower confidence bound equal to .20 on passage and zero otherwise covers R with at least .95 probability. This can establish positive overlap under the wiring assumptions. It does not certify R≥.90, nor may one condition VO's unconditional risk on passage. Applying the weaker overlap threshold as a fixed model assumption in VO gives risk ≤.09943+(1−.790·.20)²<.81. That is a model implication rather than a post-selection confidence statement about realized loss.

## OA2384F · NO-GO · Uniform power at the cutoff
For any finite adaptive binary experiment in the common attenuation family, the probability of any fixed decision is continuous in t: condition on all private coins, sum a finite tree of products of continuous branch probabilities, then integrate by bounded convergence. Level .05 below the cutoff implies power at most .05 at equality. A separation between the null and the power benchmark is essential even at larger budgets.

## OA2384G · NUMERICAL · Controls
[Checks](checks/control.py) assign integer weight 10^40 to a binomial mode. Moving outward by exact neighboring probability ratios, round lower weights down and upper weights up at each step. Positivity propagates inclusion. Sum both tails and total weights separately, dividing by opposite total endpoints. All reported cuts are independently checked at rational p. The variance sums use exact fractions. No experimental data or priority clearance.
