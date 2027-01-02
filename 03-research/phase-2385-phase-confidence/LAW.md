# Direct angular exclusion with unknown visibility
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OA](../phase-2384-overlap-audit/LAW.md), [VO](../phase-2383-visibility-overlap/LAW.md). Unlike [535](../phase-535-contrast-free-certificate/FINAL-MEMO.md), invert sector tests on the crossed square under lane disorder. Constants selected from deterministic margins before any experimental observations.

## AC2385A · CONDITIONAL · Interface
Use VO's attenuating family on the same LP record, including zero overlap, known ceiling v*, static phases shared across both routes of a lane, terminal slew .04, private quarter turns and independent target responses conditional on the schedule. Use the first 825 of 830 matching pairs in 55 disjoint groups of w=15. Compute LP's complex product of the two row averages of same-lane diagonal times conjugate off-diagonal means in each group, normalized by v* per edge, without disk projection. Call it Z. The confidence calculation uses 99000 preparations and can share the 99600-shot record. Condition on the assignment schedule throughout. No visibility lower bound, conditioning on test passage or added pilot shots.

## AC2385B · PROVED · Conditional sector
The group mean is R times z=exp(iφ) times four signed edge averages of unit nuisance phasors, as in VO. Each edge takes one time per adjacent pair and its lifted nuisance angle changes at most D=.08 per tick. The absolute sum of the four signed arithmetic mean angles is ≤2D: at each pair the two diagonal terminal sums together equal the two off-diagonal sums at equal time, and the time mismatch is one tick.

For a uniformly selected time on one edge let X be its angle minus that edge's arithmetic mean. Then |X|≤M=D(w−1/w), by bounding the average distance to all indices by its endpoint maximum using 2|i−j|+1 for distinct pairs. Its variance is bounded by
    V₀ = D² Σ_{i=0}^{w−1} (|2i+1−w|+1/2)²/w
by comparison to the linearly interpolated angle at the group midpoint. The real part of E exp(iX) is ≥1−V₀/2. The imaginary part has modulus ≤M³/24: interpolate sine at 0 and ±√3 M/2. The interpolant is linear through zero, with zero mean, and the remainder is bounded by |X(X²−3M²/4)|/6≤M³/24 by the interpolation remainder and the extrema of the cubic. Thus when R>0 the mean direction differs from φ by at most
    2D + 4M³/(24(1−V₀/2)) < .546 radians.
At R=0 the mean is zero. No averaging over order coins is needed.

## AC2385C · PROVED · Directional variance
For P(a)=2r+r² with r=(2a+a²)/30, the complex variance of Z is ≤P(4/(w(v*)²)) by LP's expansion. The same expansion without conjugating the second centered copy bounds the modulus of E[(Z−E Z)²] by P(1/w). Indeed the raw second power of each single demodulated response has mean zero by quarter-turn randomization and Y²=1. Subtracting the squared mean therefore costs at most one in modulus, and averaging w independent samples costs 1/w. Expanding first within lanes and then across rows works because disjoint factors are independent. Hence any real projection X of Z has variance at most half the sum of the two bounds, below V=1.46 by the identity for the square of a real part.

## AC2385D · PROVED · Confidence set
For each of eight directions θ=jπ/4 take X=Re(exp(−iθ)Z) and λ=1/4. Form the product over the 55 groups of
    (1+λX+λ²X²/2)/(1+λ²V/2).
Whenever the product reaches or exceeds 60 at the final group, remove the closed arc of radius one radian centered at θ+π. Return the remaining set, replacing an empty set by the full circle.

If φ belongs to that arc, B implies each projected mean μ is nonpositive since 1+.546<π/2. Also μ≥−1. Thus λμ+λ²μ²/2≤0 and each positive factor has expectation ≤1 by C. Independence and Markov bound false exclusion by 1/60 for that direction. Any fixed true phase belongs to at most three arcs since 3π/4>2. The union bound gives ≥95 percent coverage of the true phase, uniformly. This is a confidence set that may be disconnected or uninformative, not a guaranteed angular error for a point estimate.

## AC2385E · PROVED · Power control
At stable terminal angles and ideal response R=1 choose the closest direction to φ. Its projected means are ≥cos(π/8)>.923. Since (1+x+x²/2)(1−x+x²/2)≥1, the mean reciprocal factor is at most
    (1+λ²V/2)(1−.923λ+λ²(1+V)/2).
Markov applied to the reciprocal product bounds the probability of missing that direction by 60 times the 55th power of this expression, below .072. Thus with probability above .878 the true phase is retained and an entire opposite-side arc of length two radians is removed (subtract .05 for any false exclusion). This control is not asserted under arbitrary attenuation or drift.

## AC2385F · NO-GO · Uniform resolution
At zero visibility the same fair-sign law holds for every phase. Integrating coverage over uniform φ shows that any uniformly valid 95 percent set must retain at least 95 percent of the circle in expected length there. An always-narrow set is impossible. Neither the power control nor the measured set certifies high visibility.

## AC2385G · NUMERICAL · Controls
[Checks](checks/control.py) enclose the sector, directional variance and reciprocal moment by fractions. No observed phase record, hardware certification or independent priority verdict.
