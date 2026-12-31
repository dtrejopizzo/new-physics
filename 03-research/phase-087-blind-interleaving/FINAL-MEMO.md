# CLOSED · Time variation with concealed assignment

## Record check

[Design](DESIGN.md), [prior randomization](bibliography/), [XC1 and XC2](../phase-084-cross-calibration/FINAL-MEMO.md). This is a changed nuisance model with the same parameter square and total budget.

## BI1 · CONDITIONAL · Time-average calibration suffices under exogenous drift

For each setting i give n=50000 fixed slots arbitrary response functions

    mu_is(x)=a_is + A_is x,      ||x||<=1,

where A_is is a real row, |a_is|+||A_is||<=1 and output signs are conditionally independent given the schedule of potential means and the assignment. The schedule may know i and time, but is fixed independently of the assignment. It cannot react to past choices or outcomes. Let a and A denote row-wise time averages. Require only A_ii>=0.99 and |A_12+A_21|<=0.04. A random exogenous schedule satisfying these promises almost surely is covered by conditioning. The target t stays fixed in the square |t_i|<=b=1/12. Standards must represent their stated points.

Independently in each row permute without replacement the 40000 target slots, 3500 of each aligned endpoint and 1500 of each transverse endpoint. Apply exactly the XC1 estimator. Write M for target averages, a_hat for aligned endpoint midpoints and B for the fitted matrix with diagonal 0.995 and projected transverse entries. As in XC1 its smallest singular value is at least 0.975 for every realization.

### Assignment variance

Consider one row with groups g of sizes m_g and potential sign means u_sg. Let bar u_g be the population mean, d_sg=u_sg-bar u_g, and V_gh the population average of d_sg d_sh. For sign averages Z_g the assignment plus conditional noise gives

    Var Z_g = (1-bar u_g²)/m_g - (m_g-1) V_gg/[m_g(n-1)],
    Cov(Z_g,Z_h) = - V_gh/(n-1)    for g distinct from h.

Indeed each assigned slot has marginal variance 1-bar u_g², while any two distinct assigned positions are uniform ordered distinct draws, giving the displayed negative covariance by subtracting the diagonal from the unrestricted sum. Consequently the variance of any linear combination with coefficients c_g is at most

    f sum_g c_g² (1-bar u_g²)/m_g,     f=n/(n-1).

Subtract the positive semidefinite quadratic form c^T V c/(n-1) and use V_gg<=1-bar u_g² on the remaining diagonal correction. This does not require the covariance of different groups to be negative.

Let D=M-a_hat-A t, and E=(A-B)t. Both M and a_hat are unbiased for their time averages. Applying the last bound separately to the target-minus-midpoint contrast and the transverse contrast, then using XC1's nonexpansive projection, gives

    expectation ||D||² <= P = 2 f [1/40000 + (1-0.99²)/7000],
    root expectation squared norm of E <= R = sqrt(2) b [sqrt(f/3000)+0.005].

Here R denotes an upper bound on the square root of the mean squared norm. The deterministic diagonal discrepancy and transverse error are combined by the L² triangle inequality.

### Dependence of the fitted matrix

The zero cross term of stationary XC1 cannot be assumed. Condition on the m=3000 transverse positions per row, their allocations and results. B is measurable under this conditioning. Within each complement, all remaining assignments are uniform and the conditional noises are independent of transverse results. Therefore the conditional expectation of D_i equals the remaining-slot average of A_is t minus the full-slot average. Offsets cancel. By the without-replacement variance formula for deterministic values the expected squared norm of this conditional vector is at most

    Q² = 4 b² m / [(n-m)(n-1)],

because each population variance is at most ||t||²<=2b². Thus |expectation D dot E|<=Q R by conditioning and Cauchy–Schwarz. The inversion and clipping argument now gives

    worst joint risk <= (P+R²+2 Q R)/0.975² < 68/1000000.

The passive lower bound in XC1 remains above 70/1000000. That arm was already allowed perfect calibration and adaptive designs on each fresh target. The strict gap therefore persists at 100000 total shots in this exogenous drift model.

## BI2 · NO-GO · Public deterministic blocks do not suffice

Fix a known sorted schedule. In two worlds take t=±e_1/99 and the same response matrix 0.99 I. In the first setting prescribe clock offsets ∓0.01 during the scheduled target times only, zero elsewhere. These deterministic time functions satisfy the disk condition and average slope promises without inspecting any input. All observations have identical laws, so the worst risk is at least 1/9801 by averaging squared error at the two points. This defeats the paired risk guarantee for that schedule. If a device can see the actual preparation and respond differently, the same failure applies even under permutation, as in XC2.

## Boundary

This does not certify the slope promises from data. Neither source memory nor adaptive drift conditioned on prior assignments is included. The next physical dependency is determining whether realistic losses can support a useful comparison at slopes materially below the sufficient 0.99 guarantee.
