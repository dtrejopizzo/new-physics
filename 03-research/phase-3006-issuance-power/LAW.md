# A fixed validation count with pilot uncertainty

## Record check
[Design](DESIGN.md), [screen](bibliography/), [risk regime](../phase-3005-observable-gain/LAW.md), [old ceiling](../../05-meta-and-planning/42-MATCHED-AUDIT.md). Reopen 3005-7. Replace only the issuance rule. Thresholds and envelopes were selected analytically before any experimental data. An initial quadratic majorant with intercept .086 gave a moment bound above .05. The verified intercept is .085. Normal approximations used for exploration play no role in the certificate.

## IP3006A · CONDITIONAL · Procedure
Keep OG3005A–E, including the 50000 paired rounds, 100000 injected pairs, all pilot costs and the full unconditional estimator. Additionally allow an independent constant probability ρ in [0,1/2] of flipping a nonzero signed result before recording it, without changing zeros or settings. Use k=(1−2ρ)(p²+(1−p)²)μ/√2 for both receivers. This multiplies both binary means by the same factor, preserves √2 k≤μ and leaves failure probabilities unchanged. Thus OG3005 still applies at η≥.95 and effective k≥.655, at the matched effective score constraint. The oracle sees the same noisy channel with known parameters.

Issue only if D≥10520 nonzero outcomes, pilot length T≤520 in nonzero draws, and at least 8161 of the first 10000 subsequent nonzero H are positive. These outcomes also enter the estimator. They are not extra attempts. This rule certifies a sufficient parameter regime for unconditional worst-phase risk. It does not bound risk conditional on issuance.

## IP3006B · PROVED · Distribution
Let d_A=1−cos A and d_B=1−cos B for the residual pilot angles, c=.897 and d=(d_A+c d_B)/(1+c). Conditional on the schedule of zeros and pilot arm choices, the completed pilot errors are independent and have identical first two deficit moments by the reference-grid cancellation of SS3003B. Conditioning on the count gates therefore does not alter these moments. Given the residuals, integrating fresh settings and dither independently makes the validation count binomial with 10000 trials and probability

    [1+a(1−d)]/2,    a=k(1+c)/2.

Write F(a,d) for the probability of at least 8161 successes. It decreases in d and increases in a for d≤1 by common uniform coupling. Its dependence on d is retained even under the null.

## IP3006C · PROVED · False issuance
If η<.95, the first count gate passes with probability at most exp(−4)<.05. If k≤.650 use F(.650(1+c)/2,0)<.05 directly. For .650≤k≤.655 the certified upper envelope is

    F(a,d) ≤ .085−6d+120d².

Indeed E verifies this on [0,.025] by upper tail values at left endpoints and the decreasing quadratic at right endpoints. Beyond .025 the tail only decreases and the quadratic increases. E gives E d>.01238 and E d²<.000325. Averaging yields an upper bound .085−6·.01238+120·.000325=.04972. Any false regime violates at least one condition and must pass both gates, so no sum of the two error budgets is needed.

## IP3006D · PROVED · Nominal issuance
For η=.97, p=.99, μ=.98 and no sign flips, a>.6442. The lower envelope is F(a,d)≥.936−26d: E checks the positive portion by right-endpoint tails and left-endpoint line values. Since E d≤.01141, the unconditional pass probability exceeds .638 after charging exp(−11) for the D gate and twice exp(−30) for T by the binomial Hoeffding bounds. The latter tests each arm against 170 selections in 520 fair bits. This lower guarantee exceeds the earlier upper bound .368 at identical resources. The conclusion holds uniformly over the two true phases.

## IP3006E · NUMERICAL · Exact enclosure
[Replay](checks/control.py), [output](experiments/control.txt). The first two pilot moment bounds use UG3004E and E d²=((1+c²)E d_A²+2c(E d_A)²)/(1+c)². Tail calculations start with mass 10²⁵ at a binomial mode and advance in both directions by the exact adjacent probability ratio rounded down in scaled units. Ratios away from a mode are ≤1. Each mass loses at most 10000 units by induction, even after truncation at zero. Both sums therefore lose fewer than 10⁹ units. Adding that allowance to the numerator or denominator gives the stated outward enclosures. The .0001 deficit mesh certifies whole intervals by monotonicity.

For nominal physical parameters with sign-flip probability at most .001, .002, .005 or .010 respectively, conservative issuance lower bounds are .5770, .5350, .3730 and .1276. For each cap the script uses a≥.6442(1−2ρ_cap), E d≤.01261 and maximizes a certified affine lower bound over integer slopes −1 through −31. On [0,.1] use intervals of width .0002 and the same endpoint rule. Cap the intercept at .1 times the slope magnitude so that beyond .1 the line is nonpositive. The choices of bounding lines are deterministic calculations, not modifications to the observed test.

## IP3006F · NO-GO · Unrestricted sign noise
At ρ=1/2 the signed outcomes are fair conditionally on nonzero detection regardless of phase. Even retaining the setting bits cannot identify either angle. High issuance cannot be required uniformly over all sign corruption while controlling false issuance.

## IP3006G · OPEN · Operational boundary
The test assumes the stationary graph law. It does not certify it. Test whether differential readout or temporal drift can counterfeit the observed regime, and separate those effects from the structural compression loss.
