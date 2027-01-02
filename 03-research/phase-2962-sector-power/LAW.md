# Which extra bit pays for rare vacancy?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [weak vacancy](../phase-2961-rank-power/LAW.md), [rank](../phase-2960-noisy-tangents/LAW.md). Reopen 2961-7 with the simultaneous sector. Operating choices made analytically before data. The two changes below are separately controlled.

## SP2962A · CONDITIONAL · Interface
Keep RP2961D with v the prior vacuum weight, t=c² the equal single-particle transmission, and d=v+(.99−v)/2+.01/4 the injection success. On success use independent uniform XX,XY,YX,YY as before. Keep the same κ=.98 signed bit from the four occupation counts. Additionally expose D, the indicator of exactly one captured electron on each arm, computed before product randomization. No discarded trials or extra physical counters. This requires access to the occupancy pattern upstream of compression. In the null for the lower bounds replace YX by a fair bit with the tag unchanged. Neither detector reveals individual rail signs. Standards and target use one stationary channel.

## SP2962B · PROVED · Exact sector law
On each attempt the delivered occupation counts before loss are (1,1),(2,1),(2,2) with respective unnormalized masses v,(.99−v)/2,.01/4. A doubly occupied arm gives one survivor with probability 2t(1−t) and that survivor is maximally mixed. Thus

    P(D=1)=w=t²[v+(.99−v)(1−t)+.01(1−t)²].

Only the first branch contributes to signed means. At XX or YX the conditional bit mean on D is κvt² x_j/w, j=1 or 2 respectively. It is zero elsewhere. Neither tag nor herald alone depends on x. In particular the per-attempt Fisher entry at x=0 with fixed channel is κ²v²t⁴/(4w), versus κ²v²t⁴/(4d) without the tag. Rows do not overlap. This is a known-channel diagnostic, distinct from nuisance-adjusted information. For t bounded away from zero and v tending to zero, linear vacancy order requires 1−t=O(v). Fixed nonzero loss returns quadratic order.

## SP2962C · PROVED · Imperfect tag
Let the extra tag be any fixed classical channel from delivered D to symbols z, independent of the signed bit given D and settings. Write r_z and f_z for symbol probabilities given presence and absence of D. The same entry becomes

    κ²v²t⁴/4 Σ_z r_z²/[w r_z+(d−w) f_z],

omitting zero masses. This follows by differentiating the two sign probabilities at zero. For a binary tag with fixed sensitivity in (0,1] and false-positive rate b≤1/2, the sum has order 1/(w+b) as v and 1−t tend to zero: the positive term has that order and the negative term stays bounded. Hence both losses and false positives must be O(v) for linear order under these assumptions.

## SP2962D · NO-GO · Neither change alone
Require false rank certification ≤.01 on every rank-one detector and power ≥.99 on the example. Use v=1/64. For a sign of mean u against a fair sign, relative entropy is at most u²/[2(1−u²)] by integrating the second derivative 1/(1−u²) from zero. Any such test requires transcript divergence at least .98 log 99 by applying the log-sum inequality to the decision and minimizing binary divergence at these error endpoints.

Only YX differs. Even granting the incident branch label, on the original square |x_j|≤.15 there is at most mass v with informative bits, whose mean has magnitude ≤κ·.15 conditional on survival of both. Summing conditional divergences over 100000 attempts with uniform axes gives less than 4.314, below .98 log 99. This includes adaptive preparation within the square before settings, with the same stationarity and no alternative detector access. Now widen the calibration square to .70 (corner norm below one) but suppress the sector bit. The informative delivered mean is bounded by u=κv·.70/d, so divergence is ≤25000 d u²/[2(1−u²)], again insufficient. These comparisons are specific to the recorded sign channel and uniform axes. The full four rail outcomes or deliberate YX oversampling are different experiments.

## SP2962E · PROVED · Joint construction
Use both changes. Randomize 80000 standards uniformly and independently over x=.70(s₁,s₂) with independent fair signs. Reserve 20000 attempts for the original small target domain. Assume a common affine unnormalized record law on the enlarged square. Define B as the two by two slope of attempted tagged sign means given the respective axis pair, counting blank and rejected events as zero. For row j and l=±1 form a group requiring the corresponding axis pair, D=1 and s₁s₂=l. Average s_j times the reported bit. Certify only if all four groups have at least 100 samples and all four averages exceed .32.

Indeed the unnormalized group mean per attempted standard equals .70(B_jj+l B_jk)/8 for k≠j, since averaging over the remaining sign removes the intercept. Positive population means imply strict row diagonal dominance and full rank. Under any rank-deficient affine record one fixed group therefore has nonpositive expectation or zero mass. Conditional on its count, its marks are independent bounded signs with that same conditional mean. The probability it passes is at most exp(−100·.32²/2), without a multiplicity factor. This uses neither known contrast nor known tag accuracy for size.

In the specified full-rank model with t≥1−10⁻⁹ each group has expected count 80000w/8>156 and conditional mean .70κvt²/w>.685. The latter follows by cancelling t². Chernoff for the count and Hoeffding for the marks give total miss at most

    4[exp(−56²/312)+exp(−100(.685−.32)²/2)].

Every failed attempt consumes budget. The same proof at variable v and ideal transmission gives sufficient calibration cost O(1/v) at fixed errors by taking a fixed expected group count. D's divergence argument with .70 gives necessity Ω(1/v) for that pair. This establishes testing order, not a reconstruction error guarantee for the 20000 target trials.

## SP2962F · NUMERICAL · Budget
[Rational replay](checks/control.py), [output](experiments/control.txt). The two one-change obstructions use an upper bound on exp(4.5) and lower exponential partial sums bound the two error tails. Size <.005977 and miss <.005291 for the joint design. No measured performance or implementable aperture length is inferred.

## SP2962G · OPEN · Next comparison
The linear law is fragile to accidental single survivors. Determine whether retaining the actual two signal-arm signs rather than only their product can recover more information at fixed nonzero loss, or whether the entire accessible output already has a quadratic ceiling. Price any larger alphabet. Independent priority review remains open.
