# CLOSED · What a random audit licenses

## Record check

[636-1](../phase-636-burst-resistant-calibration/FINAL-MEMO.md) reopens with unknown outage counts. [152](../phase-152-priced-abstention/FINAL-MEMO.md) motivates charging selection. [Search limits](bibliography/README.md). Threshold 17 selected after evaluating 16–20. The variance allowance includes the extra potential standard failures. [Exact checks](checks/audit.py), [receipt](experiments/audit.txt). Priority open.

## AIS1 · PROVED · Uniform false issuance and service

Use BRC1's states, full parameter range, switch, 100000 attempts including 5000 uniformly sampled double standards and scaled loss R. For each counter fix two potential availability strings (standard and live) before private choices and independently of preparations. They may differ in at most 25 positions per counter. All live settings use the live potential. No bound on total erasures. Issue I=1 only and always when both standard failure counts are ≤17. Clip the estimated cumulant to its allowed interval. This contracts error and gives R≤100000(π²/4+.08²)<250000.

Let H(K) be the probability of ≤17 hits in a uniform size-5000 subset of 100000 with K marked positions. It decreases by nested coupling. Counting subsets gives the hypergeometric sum in the receipt. If either full live string exceeds 1000 failures, that counter has ≥976 potential standard failures, hence issuance probability ≤H(976)<7.14·10⁻⁸. One offending counter suffices. If both potential standard strings have ≤90 failures, rejection probability ≤2(1−H(90))<9·10⁻⁷. This sufficient service regime includes every pair of live strings with ≤65 failures each. These are repeated-design probabilities. A single pass does not imply a posterior probability or verify transfer.

## AIS2 · PROVED · Selection-aware separation

First suppose each full live string has ≤1000 failures. Run the estimator mathematically even on rejection. The BRC1 phase argument and conditional bath variance hold unchanged since they use only live flags and clipped denominators. For bath bias compare raw sampled standard means first to their complementary standard means, then to the actual live means. The sampling RMS terms inflate by at most √1.025≤81/80 because potential standard failure totals are ≤1025 individually and ≤2050 jointly. Complementary means differ by ≤25/L individually and ≤50/L jointly, L=95000. Project only after this comparison since the actual live means lie in the clipping intervals. With B the BRC1 bias bound and Hmax=M²+w, the additional RMS bias is at most

    δ = B/80 + (50 Hmax/c² + 50 M²/p³)/L.

Therefore E[IR]≤E[R]<3.590+N(2Bδ+δ²)/s²<3.642 (using the unrounded expression in the check). For larger outages use AIS1 and bounded loss. Uniformly, including arbitrary exogenous mixtures, E[IR] is bounded by the sum of the unrounded good bound and 250000 H(976). Whenever issuance probability is ≥.999, E[R | I=1]<3.664. No assumption of independence between acceptance and estimation enters. No repeat attempts are free.

Compare on the common class with AIS1 pass probability ≥.999, requiring the same minimum service for every competitor throughout that class. It contains the all-on subexperiment. Give competitors [FRG1](../phase-634-finite-risk-gap/FINAL-MEMO.md)'s lossless prechosen planes, arbitrary allowed history dependence and their own transcript-dependent issuance rule J. On its prior multiply the error vector by J inside the same integration by parts. At fixed transcript J has no parameter derivative. Thus the score pairing becomes E[J(1+G)]≥1.988−.001·2.064. The full score second moment bound is unchanged and J²=J. Cauchy–Schwarz lower bounds prior-averaged issued scaled loss by

    3.692 (1−.001·2.064/1.988)² > 3.684.

Worst conditional loss dominates this average since issuance probabilities are at most one. Thus even selective competitors cannot erase the gap on this service class. There is no unconditional high service guarantee over arbitrary strings.

## AIS3 · NO-GO · Unrestricted calibration recognition

Let both counters work on every standard and fail on every live setting. The audit passes surely and the standard transcript equals the ideal one for every schedule. Live counts carry no phase information. Uniform θ forces scaled mean phase loss Nπ²/12. Any standard-only issuance rule with positive ideal service has the same conditional obstruction. A bound on differential loading cannot be inferred from those standards alone.

## OPEN

Can hidden probes with a physically matched input ensemble constrain differential loading, including memory and switching? Establish an observable service bound or a joint live-record impossibility theorem. No experimental service rate was measured.
