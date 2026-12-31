# CLOSED · Discrete calibrated comparison

## Record check

[264-1](../phase-264-calibration-test/FINAL-MEMO.md) reopens by replacing exponential tails with discrete ones. [Search](bibliography/). The binomial comparison is treated as classical machinery, rederived below. Priority OPEN.

## DCT1 · PROVED · Upper-tail comparison

For N independent indicators of total mean at most μ in (0,N), and integer μ+1<K≤N, the probability of at least K successes is at most the corresponding binomial tail with parameter μ/N.

Increase probabilities coordinatewise to reach μ by monotonicity. Among maximizers on this compact slice minimize the sum of squared probabilities. For two entries with fixed sum, the tail is affine in their product with coefficient Pr(rest=K−2)−Pr(rest=K−1), by conditioning. Two unequal interior entries are impossible: a negative coefficient favors pushing apart, otherwise averaging improves the objective or the tie break. Thus there are d ones, zeros and f identical fractional entries p. The homogeneous candidate gives positive tail, hence d+f≥K and d<K, so f>0.

If a deterministic entry e remains, pair it with a fractional entry. The rest is d−e plus Bin(f−1,p). Write i=K−1−d+e. Then i>fp by the mean condition and i≤f by feasibility. The mass at i−1 exceeds that at i since their reverse ratio is (f−i)p/[i(1−p)]<1, also valid at i=f. Averaging strictly improves the tail, impossible. Thus all entries coincide.

## DCT2 · CONDITIONAL · Both errors below 3.3 percent

Keep CAT1's entire vacuum null and CAT2's fixed power point, including trusted probes, independent stationary attempts and pre-code heralding. Do not extrapolate to phase 263's noisier settings. Allow 100000 attempts and default to early if fewer than 49500 pass. Use n=16500 passed trials per group as in CAT2. Keep the signed transfer outcomes. Convert Bell hits to +1 and misses to −1. Negate the bypass XX sign. Independently for each Bell and bypass sign retain it with probability w/2, otherwise substitute an independent fair sign. Classical randomness is free in the shot count. This scales both means exactly and gives common unit signs.

Count positives among transfer and Bell (j=0), then among all three groups (j=1). Reject early only if the first count reaches 24003 and the second reaches 28447. Cutoffs were tuned on deterministic bounds before data collection, replacing initial offsets .019 and .023 with .020 and .025 to balance the two errors.

For N=(2+j)n and T=U+(1−j)wR₀/2 in CAT1 notation, the expected sum of signs divided by n minus T equals respectively W and W−w(R−R₀)/2. Hence under the null at least one positive count has mean at most (N+nT)/2. Apply DCT1 at that count's cutoff K and take the larger of the two bounds. No independence between tests is required. At the alternative both contrasts exceed .0497 by CAT2, so negative counts have means at most (N−n(T+.0497))/2. Sum DCT1 bounds at N−K+1 and add the probability of at least 50501 failed heralds with failure probability .49. Conditioning on the herald pattern preserves independence of the selected marks as in CAT2.

The [check](checks/tails.py) sets relative mass one at floor((N+1)p), a binomial mode by the adjacent mass ratio. It propagates that ratio in both directions rounding down and up on a grid of spacing 10⁻³⁵. All factors are positive. Summing upper tail weights and dividing by the lower total weight therefore encloses the probability from above. The mode lies below K by the checked mean gap. The [receipt](experiments/tails.txt) gives false rejection ≤0.030797 uniformly and missed detection ≤0.032719 pointwise. These are prospective upper bounds. They do not quantify the size of a physical gain or certify tomography.

## OPEN

How much setting-dependent probe or bypass mismatch can the calibrated comparison tolerate? A bypass seeing a different link invalidates CAT1's cancellation.
