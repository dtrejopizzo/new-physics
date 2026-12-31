# CLOSED · Private source calibration
## Record check
[Coverage](bibliography/). [1578](../phase-1578-port-fibers/FINAL-MEMO.md) allowed a second setting with a common bath. Here a bypass and three private settings allow arbitrary predictable diagonal pair drift. Priority OPEN.

## RP1579A · PROVED · Sharp score range
Use four bare signal counters before companion mixing. Given history, bath pair W and efficiencies are fixed before the fresh uniform choice H among the three perfect matchings. Allow random mixtures of such conditions. Permute the independent source so each pair J in H has probability 1/4 and each other pair 1/8. Given J,W, bits have independent probabilities η(t J_i+b W_i) using membership indicators, common η, nonnegative t,b with sum at most one. This uses only the diagonal readout of 1578.

Score exactly two clicks by 1 for a pair in H and −1/2 otherwise, zero for other sizes. Equivalently sum these pair weights over clicked edges, since each triangle and the full graph sum to zero. Each vertex has incident sum zero, so mixed terms disappear by uniform source marginals. Bath terms average to zero over H. The source contributes η²t²(1/2−1/4)=η²t²/4 conditionally.

Among all scores unbiased for this target throughout the simplex under this design, range length 3/2 is minimal. At η=1 compare pure source and pure bath with uniformly random bath pair. The joint laws of H and clicks have total variation 1/6 (match probabilities 1/2 versus 1/3 with identical conditional laws within either class). Mean separation 1/4 cannot exceed range length times this variation by summing positive differences. This does not optimize testing error.

## RP1579B · PROVED · Finite calibration
For fixed t=.1 or .8 and predictable common efficiency in [.9,1], the low mean is at most .0025 and high at least .1296. Threshold the average at .06605. Either error requires a one-sided centered deviation at least .06355. For each conditional centered score the log moment generating function has zero value and slope at zero and second derivative equal to tilted variance, bounded by (1.5)²/4 by measuring deviations from the range midpoint. Integrate twice, iterate conditional expectations and apply exponential Markov with parameter 4(.06355)/(1.5)² in the relevant direction. The bound is exp(−2N(.06355)²/2.25), below .01 at N=1300 by the rational certificate below. Count every bypass trial. This labels the branches only.

## RP1579C · NO-GO · Setting leakage
If the bath can see H, independently draw W with the same diagonal law as the permuted J. Swapping t and b preserves the bit law by exchangeability at every setting. Induction gives identical adaptive records for these bypass measurements and worst error at least half.

## RP1579D · NUMERICAL · Exact controls
[Enumeration](checks/local.py) tests all six bath pairs at both label points and efficiency endpoints. The degree twelve exponential series at positive exponent exceeds 106. [Output](experiments/local.txt).

## Next dependency
Stop refining this binary test. Determine whether the continuous disk remains identifiable under finite-band causal source permutations with bounded setting leakage and a shared 100000-shot calibration and estimation budget. All four gates OPEN.
