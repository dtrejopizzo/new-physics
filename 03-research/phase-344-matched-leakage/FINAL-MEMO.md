# CLOSED · Positive leakage separates two audit channels

## Record check

[343-1](../phase-343-dual-audit/FINAL-MEMO.md) reopens with matched leakage. [Search](bibliography/). Priority OPEN. Use [SLI1–2](../phase-342-sparse-leakage/FINAL-MEMO.md) and [SATG1](../phase-341-sparse-audit/FINAL-MEMO.md). The benchmark was chosen near maximum ideal contrast. The rational budget rounds the hit simulation threshold upward. Factors and audit rates were selected after an exploratory grid of expected log growth and dispersion. Count cutoffs were then tuned analytically. Only the final inequalities are certified. No data fitting.

Use 50000 trials, size α=10⁻⁹ and cap 3350 trusted local reads. The fixed deterministic balanced target and sparse setting law μ are common to both experiments. Under the classical null, at **each** pretrial public history the current setting Z has marginal μ and mutual information with the hidden local table at most k=.005622 nats. This permits arbitrary conditional dependence within a shot. Local signs are committed before a central binary response, with no remote communication between arms before commitment. The central processor knows the settings and records. Independent audit coins come after its response. Under the alternative take independent isotropic words with win probability w=.8535 and a truthful yes iff the designated pair occurs. This is realizable on joint singles by the mixture in DUA2 since .707²<1/2. Write h=w/2=.42675.

## MLG1 · NO-GO · Auditing only yes

Every size-α test seeing the settings, this binary reply and any retrieval confined to yes trials has power at most α here. Under the SLI1 hit tilt at h, the information cost D(h||3/8) is below k by the [check](checks/matched.py). Use independent copies and truthful replies. At each setting the yes probability is h and both signs on yes are fixed by the designation, exactly as in the alternative. Thus even revealing both records on every yes before adaptive thinning gives identical transcripts. The conclusion includes arbitrary stopping or censoring based on the visible history. It does not extend to replacing the prescribed honest response by a different encoding or secretly randomizing the target after commitment.

## MLG2 · CONDITIONAL · Two-sided power above .626433

Use Q=.036 after yes and R=.083 after no. Choose one fair arm upon audit. As in DUA1 a yes predicts the target and no predicts its opposite. For (D,q)=(.018,Q) on yes and (.011,R) on no, multiply by

    (1+D−(2D/q)[audited mismatch])/(1+g),    g=.01161.

All factors are positive. Default missing replies to no. Refuse rejection on missing requested records or overflow, otherwise reject at final product ≥10⁹. With A=.018 and B=.011 the audit-averaged numerator is bounded by one plus reward A on target wins, B on opposite wins and zero extra on losses, regardless of dishonest replies. The DUA1 exponential tilt inequality at t=16 gives conditional mean reward at most

    (k + log((3 exp(16A)+3 exp(16B)+2)/8))/16 < g.

Hence size is at most α by conditional iteration and Markov on the uncapped extension. This uses the classical information constraint. No assumption on a quantum adversary with correlated settings is made.

Under the stated honest alternative a yes never mismatches. In the uncapped run let Y count yes replies, M audited mismatches on no, and J all audits. Their separate laws are binomial with 50000 trials and parameters h, (1−w)R/2 and hQ+(1−h)R respectively. A loss disagrees on one of the two arms. No mutual independence of these counts is used. The capital is increasing in Y and decreasing in M. At Y=21000 and M=309 it exceeds the rejection threshold by exact rational comparison. The [receipt](experiments/matched.txt) bounds the probabilities of Y<21000, M>309 and J>3350 by .001115, .372350 and .000104 respectively. The unrounded union bound gives power above .626433.

The checker encloses log x by expanding in (x−1)/(x+1) through odd degree 19 with absolute geometric remainder. Positive exponential series through degree 12 use tail ratio at most x/14 after the first omitted term. For binomial tails it scales one modal mass to 10³⁰ and propagates both adjacent ratios outward with integer floors and ceilings. Summed upper tail weights divided by summed lower total weights bound each probability. No normal approximation enters the result.

## MLG3 · NO-GO · A block average destroys this guarantee

As a post-design stress test, weaken the null to I(Zⁿ;Λ)≤nk with the same independent setting marginal. Choose a hidden flag of probability 1/6. On that branch simulate the entire ideal law independently by the SLI1 win tilt at w. Otherwise use independent local axis tables with independent settings. Include the flag and all tables in Λ. Because both branches have the same setting law the flag alone conveys zero setting information. The chain rule gives total cost n D(w||3/4)/6 < nk by the same checker. Even each unconditional single-trial information with the whole seed is below k.

Any test at size α under this weaker control has power at most 6α, even with complete records, since one branch reproduces its alternative exactly. History-dependent posterior flag probabilities prevent inferring the MLG2 hypothesis from the average. This distinction concerns the leakage model, not a loss of detector efficiency.

## OPEN

Can the conditional budget be certified by an independently characterized setting source, or replaced by an enforceable constraint on rare high-leakage histories? The correlated thermal alternative with response errors is not covered by the power comparison.
