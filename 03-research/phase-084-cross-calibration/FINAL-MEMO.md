# CLOSED · A two-axis estimate with transverse standards

## Record check

[Design](DESIGN.md), [source check](bibliography/), [CD1–5](../phase-083-correlation-disk/FINAL-MEMO.md). This is a robustness extension on a smaller square. It does not change the original diagonal case.

## XC1 · CONDITIONAL · Unknown affine detector with bounded symmetric mixing

Use the CD1 two-electron disk. Two paired settings return signs with vector of means a+A t. Assume independent trials, constant a,A for standards and unknown, and valid probabilities on the entire disk. Assume A_ii>=0.99 and |A_12+A_21|<=0.04. These are external performance promises, not consequences of fitting noisy endpoints. They allow e.g. unknown common rotation with equal visibility v satisfying v cos(beta)>=0.99. No entries, offsets or rotation angles are supplied to the estimator. Independent trusted standards are the four states at ±e_i. They are supported on the CD1 disk, outside the unknown square. Preparation errors are not modeled.

For the unknown take |t_i|<=b=1/12. Use N=100000 shots in total, comparing mean squared Euclidean error against AR1 passive strategies on that same square. For each paired setting i use

* 40000 unknown shots, giving sample mean M_i.
* 3500 shots at each aligned standard ±e_i. Their two sample means averaged give an unbiased offset estimate a_hat_i.
* 1500 shots at each transverse standard ±e_j, j different from i. Half their sample mean difference estimates A_ij.

Project the two transverse estimates together onto the closed strip |x+y|<=0.04 by nearest Euclidean distance. Use them for the off-diagonal entries of B, setting both diagonal entries to the midpoint 0.995 of the promised interval. This intentionally uses a worst-case diagonal error of 0.005, without assuming the slopes are known. The symmetric part of B is at least 0.975 I, so by Cauchy–Schwarz ||B z||>=0.975 ||z||. Estimate by clipping B inverse applied to M-a_hat to the unknown square. No random matrix is inverted near singularity.

The aligned offset variance is (1-a_i²-A_ii²)/7000 <= (1-0.99²)/7000. The centered unknown and offset errors are independent of B. Each raw transverse variance is at most 1/3000. Projection on a convex set containing the true pair reduces total squared error. Therefore the root mean squared norm of the transverse error applied to t is at most b sqrt(2/3000). The diagonal contribution is at most b sqrt(2) times 0.005. The L² triangle inequality combines the last two terms, while cross terms with the independently centered sample noise vanish. Projection onto the square contracts distance to t. Consequently the uniform paired risk is bounded by

    [2/40000 + 2(1-0.99²)/7000 + 2 b²(1/sqrt(3000)+0.005)²] / 0.975²
    < 67/1000000.

For the passive lower bound allow known apparatus and all N unknown shots. Use the product prior with each density cos²(pi x/(2b))/b on [-b,b]. The prior Fisher trace is 2 pi²/b². Since sqrt(2)b<0.12, CD2 and the coordinate integration by parts of CD4 give the uniform minimax lower bound

    4 / [100000/((1-0.12)(2+0.12)) + 2 pi²/b²] > 70/1000000.

This proves strict separation with nonzero transverse terms, including two-count feedback and arbitrary between-shot adaptation in the passive comparator. It does not prove attainability of the detector promises with realistic electronic components. The lower bound assumes only the two resolved passive occupations per independent shot. Using more outputs is a different comparison.

## XC2 · NO-GO · Unpriced calibration drift

Keep the standards at a=0, A=0.99 I. During unknown shots allow an unobserved offset shift of size 0.01 in the first component. At t=±e_1/99 use shift ∓0.01 e_1 respectively. These are valid disk responses since 0.99+0.01=1. Every unknown sign is then fair and every standard has identical law in both models, for either setting and any ordering, provided the offset can depend on standard versus unknown status. The two points lie within the tested square. By averaging the two squared losses under the common data law, worst risk is at least 1/99² > 100/1000000, even with unlimited samples. Thus XC1 fails without a transport assumption between standard and unknown. This is not a lower bound under independent randomized clock drift.

## Next dependency

Develop a device-specific response model predicting the visibility and symmetric mixing over the two quadratures. Test whether blinded randomized interleaving protects against time-dependent drift that cannot anticipate the choice of preparation. The current result does not certify endpoint production or protect against signal-dependent bias.
