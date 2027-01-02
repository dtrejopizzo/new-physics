# A calibrated occupation can outperform scoring as evidence of gain
## Record check
[Screen](bibliography/). Reopen [2759-7](../phase-2759-even-wall/LAW.md) by retaining the two-counter outcome. No extra setting or additional mode is measured. The statistic below needs only a marginal of the complete record.

## WC2760A · CONDITIONAL · Model
Keep [2755](../phase-2755-exterior-strength/LAW.md), its fixed feasible x,y, real dark z, equal priors and label-independent pairing. Choose tan θ=.08 before observing any samples. Both comparisons use this same angle. Guess plus on 10 alone. Denote the passive optimum by P*, success by P, and first occupation mean over the random labels by m. The null is P≤P* in this model, not an arbitrary mechanism producing clicks. No calibration data are included in the independent 100000 trials.

## WC2760B · PROVED · Response identity
Let c=cos θ, s=sin θ, δ=ηd, and H the real phase-aligned part of the post-loss anomalous entry. Then

    m=c²A_x+.6s²+2csH,
    P=(1+δ[t c²(1−A_y)+u m])/2,
    P−P*=b(m−m₀),   b=δu/2,

where m₀ solves the middle equation at P*. The rotated first occupation contrast is δt c². The second has contrast −δu and midpoint A_y. Both cross contractions are label independent, so their squared moduli drop out of the signed coincidence difference. Expanding the remaining product proves the identity. The statistic counts 10 and 11 together, irrespective of label. Labels must still have the stipulated preparation probabilities.

## WC2760C · NUMERICAL · Operating points
[Control](checks/control.py) recomputes the ES2755 graph by directed arithmetic. [Output](experiments/control.txt) gives m₀ between .437489 and .437490 and b>.123. With first overlap above .332 and aligned second overlap ≥.270 the ideal m exceeds .44402 and the excess success exceeds .000808. The .690 construction of 2755 therefore supplies an actual ideal alternative without the 1000 energy limit. Varying the pair phase continuously down to zero real contraction takes the mean below m₀, hence the equality null also exists with the same normal kernels and energy. The reciprocal in the first code draft was corrected to use interval division.

## WC2760D · PROVED · Same-angle score obstruction
Even dropping the second-mode energy bound, the projection in EW2757F gives first overlap <.345, while β≤1/√2<.708 by EW2757B. The exact check gives P<.673530 at this angle. For every improving alternative compare it with the equality null obtained by phase tuning. Since P*>.668734, the summed errors for any test observing only independent correctness bits exceed .10649 by EV2759F, including randomized tests. This result holds at the angle in A without assuming the small-energy bound from 2759. If the preparation labels are separately retained with the scores they reveal the decision event, so this particular impossibility result does not automatically apply.

## WC2760E · NUMERICAL · Word test
Allow at most .00050 absolute deviation of the inferred mean threshold under the null, meaning m≤m₀+.00050 whenever P≤P*. A sufficient condition is an additive error at most .0000615 in the final excess-success identity, using b>.123. Separately require at most .00050 downward drift of the alternative mean from C. Then m≤.43799 under the null and m≥.44352 under the alternative. Count first occupations in 100000 independent identically distributed trials and reject at 44076 or more. The outward binomial sums of ES2755G at the enlarged endpoints bound the false positive by .03902864 and miss by .03918195. The earlier exploratory 44100 threshold missed the target with upper miss .05398012. Threshold selection used the model alone. No empirical validation is claimed.

## WC2760F · NO-GO · Untrusted readout
Without the response identity a detector drawing the same unconditional four-word distribution independently of the label has identical unlabeled statistics and success exactly one half. Even a first-counter mean matching the alternative is then insufficient. A calibrated hypothesis test for excess success is not a universal witness of pairing. Estimating a Bernoulli mean to .00050 by a direct 95 percent two-sided Hoeffding prescription costs at least ceil(log(40)/(2·.00050²)) trials under that prescription alone. This is not a lower bound for structural calibration.

## WC2760G · OPEN · Budget intersection
A sufficient signal threshold .270 is much lower than the previous sufficient .690 for scoring. The energy wall in 2759 is an upper bound on concentration. It does not construct a dark second mode meeting .270 at E≤1000. That feasibility problem and paid calibration remain open. The evidence above separates statistical experiments on a realized ideal source without establishing a budgeted hardware win.
