# CLOSED · A common fourth moment calibrates its own square

## Record check

[Parity obstruction](../phase-176-paired-routing/FINAL-MEMO.md), [pilot](../phase-167-heralded-sign/FINAL-MEMO.md), [brackets](../phase-168-bracketed-retries/FINAL-MEMO.md), [thermal transfer](../phase-173-touching-windows/FINAL-MEMO.md), [literature](bibliography/). Route 176-1 reopens with joint pilot acceptance. Priority OPEN.

## JPR1 · PROVED · An observable joint moment

Use PRT1 with fresh iid four-rail sign vectors, now permitting any within-vector dependence, no storage permutations and unknown C=E(UV) of either sign. U,V are the two physical pair parities. Assume the same law on pilot and signal slots, independent of the fixed BRR1 drift schedule. First work with vacuum loss. Repeat the matched pilot until both pairs accept simultaneously, then multiply their corrected HSM1 signs. Given a sign vector, output sign H_i equals the drifting sign s_i times UV. Flags depend only on occupations and losses. Thus accepted signs are independent given flags with mean C s_i. The signal vector mean is C s h because the same four signs multiply every complement exchange. Its second moment remains 24. The success probabilities are q=(199/200)^8 on data and p=q/4 on pilots by independent path pair occupations and uniform loss. All failed attempts consume both packets.

For example use a random fair sign on rails one and three, one per pair, identical in each trial, and leave the other two unchanged. Each pair has zero mean parity but C=1. Even all individual rail means can vanish by additionally multiplying every rail by a fresh common fair sign. In contrast independent fair rail signs give C=0 and erase every surviving signal coherence. In that case the twirled signal density is independent of h and pilot records contain no h. Thus the vacuum experiment cannot distinguish opposite unit targets and has minimax squared risk one (average the two losses and use the zero estimate). These examples separate fourth-moment protection from individual visibilities. General continuous phases need not give one common real multiplier.

## JPR2 · PROVED · Adjacent products without independent calibration samples

Use k=2335 groups of b=16 successes with k+1 joint anchors. Conditional on a completed flag pattern let W be the BRR average with observed signs H_i. Let D be the average of H_{j−1} H_j over groups. Set r=J/k<1/2, assume |C|≥d>0 and use denominator D* equal to D clipped to [d²(1−2r),1]. The estimator is the disk projection of W/D*. No sign or point value of C is supplied.

Write s_i for true anchor signs and m_j for group mean true data sign. The means of W and D are C² c h and C² e respectively, where

    c = mean_j m_j(s_{j−1}+s_j)/2,    e = mean_j s_{j−1}s_j.

Thus e≥1−2r. The two summands agree with no change, differ by one for opposite endpoints and by at most two for matching endpoints with internal changes. Hence |c−e|≤r. In particular E D lies in the clipping interval.

Let W₀ denote conditional mean given anchors in this fixed flag experiment. As in DAC1 the coefficients of the independent H_i have norm at most 1/k and sum of norms at most one. Hence E||W₀−E W||²≤v/k with v=1−d². The products in D are dependent. Each has variance 1−C⁴≤2v and neighboring covariance C²(1−C²)s_{j−1}s_{j+1} of modulus at most v, while disjoint products are independent. Therefore Var D≤4v/k. Clipping cannot increase squared distance to E D. By the quadratic mean triangle inequality,

    E||W₀−D* h||² ≤ (r+3√(v/k))².

The residual W−W₀ is conditionally centered given anchors and has second moment at most 24/(bk). Its cross term vanishes before division. Bounding the denominator below and using nonexpansive projection proves the risk bound below without treating W and D as independent.

## JPR3 · CONDITIONAL · Finite horizon

Use 50000 pairs and return zero on timeout. The [check](checks/jointcost.py) evaluates the BRR geometric generating functions at 253/250 for the revised probabilities, giving timeout below one millionth. TWC2 contributes another millionth for this adaptive policy. Total risk is at most

    [24/(bk)+(r+3√(v/k))²]/[d²(1−2r)]² + 2 × 10^(−6).

The [receipt](experiments/jointcost.txt) uses upward integer square roots. The classical lower bound still applies since the constant-sign vacuum comparison admits local simulation of the correlated storage map on packet one and known joint pilot substitutions.

| J | Minimum absolute fourth moment d | Upper millionths | Below 869 |
|---|---:|---:|---|
|0|0.980|864|yes|
|10|0.990|863|yes|
|20|0.995|911|no|
|20|0.999|804|yes|

The first attempt to certify the third row failed. The last row is a post-inspection stronger assumption and the failed test remains explicit. These are sufficient comparison bounds, not measured gains. The design removes independent rail errors and switching but still assumes fresh sign noise across trials. Next test which continuous phase laws admit a common coefficient and whether pilot records separate the remaining harmonics.
