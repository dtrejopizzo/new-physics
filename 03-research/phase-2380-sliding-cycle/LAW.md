# Sharing temporal samples across cycle estimates
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HC](../phase-2379-half-cycle/LAW.md). The window and lane choices followed an exploratory arithmetic scan, not measured samples. No minimality claim.

## SC2380A · CONDITIONAL · Schedule
Keep HC's square, known ideal visibility v=77952581/320000000, fixed terminal trajectories with per-tick slew δ=.04 and independent target signs conditional on settings. On each of b=830 adjacent tick pairs choose matching order by an independent private coin. Use m=30 independent field preparations per active edge and independent uniform quarter turns. Thus 60 simultaneous copies, 1660 ticks and 99600 total preparations. Assume exact sharing of terminal offsets within ticks. Under the d≤.30 faster null require HC's joint turn privacy, including conditioning on prior records and the exogenous matching schedule.

## SC2380B · PROVED · Drift bias
Use all J=b−w+1 sliding windows of w=4 tick pairs. Average 2Y exp(−iθ)/v over the mw shots per edge in each window, conjugate off-diagonal edge averages and multiply. Project the average of the J products onto the unit disk. Write D=2δ for edge slew. Conditional on the order coins the mean window product is z times an average of exp(iS) obtained by independently selecting one tick per edge uniformly among its w occurrences. Here S sums the signed nuisance angles of those ticks, with real lifts.

Averaging also over coins makes each selected time uniform over 2w slots, so E S=0. Conditional on coins, the four selected times are independent. Their expected conditional angular variances sum to at most 4D²((2w)²−1)/12 by total variance and the independent-copy variance identity for a Lipschitz function of uniform time. The conditional mean of S is an average of w independent signed differences of diagonal terminal sums, each bounded by 4δ (the diagonal and off-diagonal sums coincide at the same time). Its variance is ≤16δ²/w. By the second-order exponential remainder the absolute bias of the average is therefore ≤
    B = D²(4w²−1)/6 + 8δ²/w.

## SC2380C · PROVED · Covariance accounting
Condition on the order coins. Each edge average is its mean of modulus ≤1 plus centered noise. At lag h<w the covariance with conjugation between noises of the same edge is (1−h/w)A for A=(4/v²−1)/(mw), from the shared shots. Different edges are independent. In expanding the covariance of two products, only matching nonempty subsets of noise edges survive. Consequently the conditional variance of the average is at most
    V = Σ_{j=1}^4 binom(4,j) A^j (1+2Σ_{h=1}^{w−1}(1−h/w)^j)/J.
Changing one coin changes each affected conditional edge mean by ≤D/w and each affected product mean by ≤4D/w by telescoping. At most w windows are affected. Revealing the b fair coins in sequence, each complex Doob difference of the conditional overall mean has squared norm ≤(2D/J)² since it is half a difference of two branch means. Orthogonality and total variance therefore give projected disk risk at most
    B² + V + 4b D²/J² < .024.
This controls overlap without assuming independent windows. The formulas hold for other positive integer widths w≤b and constant m under A's sign contract.

## SC2380D · PROVED · Shared delay test
Regroup all the same shots into disjoint groups of five pairs (ten ticks), each with 150 shots per edge. Threshold the grand average of the 664 group-edge magnitudes of unscaled means of 2Y exp(−iθ) at .195. Under the null the products Y exp(−iθ) are joint independent uniform fourth roots: conditional on the past and current signs, multiplying private independent turns by signs preserves this law. Iterate over ticks without conditioning on future signs. Each magnitude has expectation at most 2/√150 by its second moment. Changing one root changes the grand average by ≤4/99600. Bounded differences therefore gives false positive probability ≤exp(−99600(.195−2/√150)²/8).

On target condition on schedule and project each group-edge mean onto the true direction at the ten-tick midpoint. Terminal paths may be linearly interpolated, giving edge deviations ≤4.5D=.36 radians. The mean projection is at least v(1−.36²/2). Independent range-four concentration gives false negative probability ≤exp(−99600(v(1−.36²/2)−.195)²/8). Both bounds are below .00001. Phase estimation proceeds regardless of this test.

## SC2380E · PROVED · Resource comparison
At the same clock spacing and slew cap the HC benchmark used 250 simultaneous copies for 400 ticks. The present sufficient design reduces simultaneous copies by 76 percent and increases elapsed ticks by a factor 4.15. Each copy still requires VP's buffered three-mode input adapted to CP's aperture. The 400 unused preparations are not a demonstrated calibration allowance.

## SC2380F · NO-GO · Lane offsets
If each edge bank has a free static phase in addition to shared terminal offsets, a shift in φ can be absorbed by the opposite shift in bank 11. Opposite phasors then give identical records for every order and disk minimax loss is one. Pooling alone cannot calibrate such offsets. This does not address controlled lane reassignment.

## SC2380G · NUMERICAL · Controls
[Checks](checks/control.py) verify rational bounds on both tasks, not physical clock feasibility. Independent priority open.
