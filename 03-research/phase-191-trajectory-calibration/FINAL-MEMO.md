# CLOSED · Conditioning on an external phase trajectory

## Record check

[Phase response](../phase-178-complement-noise/FINAL-MEMO.md), [risk model](../phase-138-finite-memory-gap/FINAL-MEMO.md), [thermal transfer](../phase-173-touching-windows/FINAL-MEMO.md), [inference obstruction](../phase-188-correlated-certification/FINAL-MEMO.md), [sources](bibliography/). Route 190-1 reopens with a physical restriction and the continuous disk task. Priority OPEN.

## TRC1 · PROVED · Disjoint accepted samples

Use 50000 packet pairs, the relative disk h of RDI1, known zero reference orientation and independent fresh preparations. Storage on the first packet after capture applies rail number phases, fixed arbitrarily across all slots before any choices, or drawn externally independently of the preparations, streams and private controls. Thus temporal correlations are unrestricted conditional on the realized mean constraint below. Use fresh common twirls and no separately unknown drifting sign. For slot i write C_i for the average cosine of the three DCH1 complement differences of the storage phases. Use CNO3 with zero mask, private fair order and quadrature on data and independent uniform matched partitions on pilots. Conditional on the trajectory its single-slot proof applies verbatim.

Uniformly assign 8500 pilot pairs and 41500 data pairs before the run. In the vacuum comparison the uniform transmission is (199/200)². The data flag is total count four and the pilot flag is all four rail totals one. The respective probabilities are q=(199/200)^8 and q/4 independently of phases, matching, order and axis. On shortage of m=1800 accepted pilots or n=39600 accepted data return zero. Otherwise subsample these counts uniformly within each successful set. Conditional on no shortage and the trajectory the two retained sets are uniform disjoint subsets of the indicated sizes by permutation symmetry of flags and assignments. Conditional also on the sets, the retained observations are independent, with pilot signs of mean C_i and data vectors of mean C_i h and second moment 24. This uses no exchangeability of the trajectory.

## TRC2 · PROVED · Clipped ratio

Let N=50000, μ the population mean of C_i and assume μ≥c>0. Let X be the pilot average, Y=max(c,X), W the data average. Return the disk projection of W/Y. Put v=1−c². Conditional on no shortage and the trajectory,

    E ||estimate−h||² ≤ [24/n + v/m + 2v/(N−m)] / c².

Indeed if S² is the population variance of C_i with denominator N, the mean of a uniform sample of size b has variance S²(N−b)/(b(N−1)): two distinct sampled deviations have covariance −S²/(N−1) by summing their products. Adding the independent observation variances gives Var X≤(1−μ²)/m≤v/m and E||W−μh||²≤24/n. Clipping gives E(Y−μ)²≤v/m. For pilot set I with true mean μ_I, conditional on I and its outcomes,

    E[W−μh | I, pilot outcomes] = −m(μ_I−μ) h/(N−m).

Thus the absolute cross term in E||W−Yh||² is at most 2v/(N−m) by Cauchy–Schwarz and E(μ_I−μ)²≤v/m. Divide by the deterministic lower squared denominator and use projection. Treating the samples as independent would omit this term.

## TRC3 · CONDITIONAL · Thermal risk

Take c=0.92. The [check](checks/trajectory.py) bounds each shortage probability by Markov on (6/7) raised to the success count, rounding grouped factors upward. Returning zero costs at most one on shortage. TWC2 at B=25 and L=8192 adds less than one millionth after all decisions, including subsampling. The [receipt](experiments/trajectory.txt) gives risk at most 828 millionths on each such trajectory. The FMG1 worst classical lower bound above 869 millionths transfers as in CNO3 because the zero trajectory is allowed. This is a minimax comparison against the specified separable interface. It is not a pointwise advantage over every estimator or a hardware measurement.

This protocol calibrates the realized mean rather than certifying an ensemble floor. Without a restriction, independent fair π flips on rail one can erase the twirled vacuum signal entirely. A stochastic model with probability δ of violating the realized condition adds at most 4δ by disk projection. Next derive δ from a continuous noise spectrum with explicit memory and aperture dependence.
