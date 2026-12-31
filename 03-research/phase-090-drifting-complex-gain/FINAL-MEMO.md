# CLOSED · Concealed schedules with complex drift

## Record check

[Design](DESIGN.md), [sources](bibliography/), [BI1](../phase-087-blind-interleaving/FINAL-MEMO.md), [PC1–4](../phase-089-phase-cycled-risk/FINAL-MEMO.md). The hardware promise changes from a constant complex response to a bound on its time average.

## DG1 · CONDITIONAL · A joint risk guarantee without stationarity

Keep the PC2 square, sign estimator and threshold. Write N=100000, m=6000, n=44000, c=1/2. Before assignment, slot j has a fixed affine sign response for both potential settings, giving after fresh PC1 phase cycling a complex response g_j, |g_j|<=1. For the zero-offset conformal alternative of PC3, cycling can be omitted. The schedule is independent of the entire draw of trial assignments and settings. Conditional on this schedule and labels, corrected signs are independent. Assume

    g = sum_j g_j / N,      s = |g| >= 3/5.

Allocate the four groups by one uniform permutation with counts m,m,n,n. Each slot must be able to run either coordinate on either the standard or the target. No dependence on previous assignments, signal status or shared unmodeled detector memory is allowed. Fixed exogenous variation, even rapid jumps in phase and gain, is covered. A random exogenous schedule satisfying the promise almost surely is covered by conditioning.

### Inverse control

Use G for the two empirical standard averages as one complex number. With f=N/(N-1), the random allocation variance inequality of BI1 applied to each component and to the projection along g gives

    expectation |G-g|² <= 2 f/m,    Var Re((G-g) conjugate(g)/s) <= f/m.

For one coordinate the moment generating function of the sum of m signs is at most that of m independent signs with the population mean. Indeed, conditional on selected positions, multiply their positive moment generating functions. Averaging gives the normalized elementary symmetric polynomial in the N individual functions. It is at most the m-th power of their arithmetic mean. At fixed sum averaging two entries leaves linear terms unchanged and increases their product term. Repeatedly averaging the largest and smallest drives the variance to zero, proving the inequality by continuity. For a centered sign the log moment generating function has second derivative at most one, since its tilted variance is at most one. Thus Chernoff optimization on each coordinate and a union bound yield

    Prob(|G|<c) <= 4 exp(-m(s-c)²/4) <= 4 exp(-15).

Independence of the two empirical coordinates is not required. As in PC2 the clipped reciprocal tangent bound gives

    expectation [indicator(|G|>=c)/|G|²] <= 1/s² + 3 f/(m c⁴).

### Dependence cost

Condition on the standard slots, their assignments and outcomes. The target coordinates are still uniformly allocated across the remaining 2n slots. Write g_R for the mean gain on this remainder. Conditional on the standards the complex target estimate M has mean g_R z and mean squared deviation at most 2 f_R/n, f_R=2n/(2n-1), by BI1 on the remaining population. In particular its centered error has zero conditional cross term with (g_R-G)z. The remainder is itself a uniform sample without replacement, so

    expectation |g_R-g|² <= 2m / [2n(N-1)].

This follows by summing the two component variances with population squared dispersion at most one. By the L² triangle inequality the root mean square of g_R-G is at most

    D = sqrt(2 f/m) + sqrt(2m/[2n(N-1)]).

The estimator returns zero on rejection and clips M/G to the target square otherwise. Its worst joint risk is bounded by

    (2 f_R/n)(1/s² + 3 f/(m c⁴)) + D²/(72 c²) + 4 exp(-15)/72
        < 148/1000000.

The [exact check](checks/) uses outward square-root and exponential bounds. PC2's adaptive passive lower bound is strictly greater than 148/1000000 at the same common 80 percent transmission. The strict gap is small. These are inequalities on minimax performance, not a measured benefit. In particular a known mean magnitude bound is still required. The observations used to fit G cannot be relabelled as an independent certificate of this promise.

## DG2 · NO-GO · Magnitude without phase

Consider independent fair signs multiplying the same positive gain 3/5 at each time, hidden from the apparatus user. This is a random exogenous schedule with average of the magnitudes exactly 3/5 for every realization. The two potential settings have mean vector ±(3/5)t in each slot, with the same sign for either possible choice. Only one setting is observed per shot. After averaging over the unknown schedule all measured signs are independent fair signs for both target and standards, even with adaptive choices based on previous shots. Consequently opposite square corners give Bayes risk at least 1/72 by averaging their losses. The worst risk over deterministic schedules satisfying just this magnitude condition is at least the risk averaged over these schedules. This example does not satisfy the coherent mean assumption of DG1 almost surely.

## Boundary

No bound on arbitrary source-dependent drift or on nonstationary phase tags follows. Next address the independent many-body requirement. The disk source has a Slater mixture representation. A Fisher advantage alone does not witness non-Gaussian resources beyond such mixtures.
