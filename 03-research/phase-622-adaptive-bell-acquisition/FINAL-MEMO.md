# CLOSED · Learning a same-state quartet

## Record check

[621-1](../phase-621-same-state-saturation/FINAL-MEMO.md) reopens with no nominal input phases. [Search limits](bibliography/README.md). Pilot exponent, robust interval and shot split were selected after design. [Exact arithmetic](checks/acquire.py) checks [constants](experiments/acquire.txt), not asymptotic convergence. No priority claim for sample splitting or one-step estimation.

## ABA1 · PROVED · Blind acquisition and asymptotic joint efficiency

Use the stable ideal [618](../phase-618-collision-contrast/FINAL-MEMO.md) two-rail collision with one electron per party. The lab axes are trusted, while θ,α,β are unknown. For N prepared pairs spend an even m asymptotic to N^(2/3) on reciprocal fringes, half per orientation. For each tag estimate its conditional phase by the argument of the mean of 2 exp(it) times the other rail sign with uniform axis t as in [619](../phase-619-reciprocal-fringes/FINAL-MEMO.md). The true phases are α,α+θ and β,β+θ. Use the positive oriented difference from the first pair of estimates for θhat in [0,2π), and the midpoints of each oriented arc for the two centered angles ξhat,ζhat. Missing groups, undefined arguments or a zero estimated interaction may default to any fixed interior design.

At each fixed 0<θ<2π the pilot errors in local charts are O_P(m^−1/2). Indeed tag counts concentrate about m/4, the real and imaginary sample means are bounded averages with unit-modulus population phasors, and the argument and oriented midpoint maps are smooth near these values using local angle coordinates. The direction cut is separated from the true difference. The same conclusions hold uniformly on compact subintervals of the open interaction range.

Freeze the [SSS1](../phase-621-same-state-saturation/FINAL-MEMO.md) quartet at the fitted parameters. On all remaining n=N−m pairs choose fresh independent fair settings. Conditional on the pilot the mean CHSH value approaches 2√(1+sin²(θ/2)) in probability by continuity. Bounded averages concentrate about that mean. Under any local null with arbitrary past dependence and fresh private choices, the conditional score mean is ≤2, including after any pilot. For example reject above 2+√(32 log n/n) for n>1. Iterated bounded-variable concentration for scores in [−4,4] gives false rejection ≤1/n and power tends to one at each fixed entangled input. No pilot observation enters this test statistic.

To obtain actual estimator efficiency, let z=(θ,ξ,ζ), h its pilot fit and L_h the log probability derivative in the centered θ coordinate evaluated at h with the chosen axes kept fixed. Use the recorded setting and both outcomes. Return

    θhat + 4 mean_test L_h   modulo 2π.

In the default case use the θ coordinate of that default fit. In a neighborhood of each interior point all setting probabilities are bounded away from zero by SSS1 and continuity. For the fixed quartet at h the mean at h vanishes, the variance is 1/4, and its cross information with both local angles is zero. Taylor expansion of the finite probability table in the true coordinates at h therefore gives

    E_z L_h = (θ−θhat)/4 + O(‖z−h‖²),    Var_z L_h = 1/4 + o_P(1).

The first remainder is uniform locally by bounded second derivatives and bounded scores. Its product with √N tends to zero since √N/m tends to zero. Conditional centered sums converge to the normal law after scaling by √n by the bounded triangular array central limit theorem on the high probability neighborhood (the third moments there are uniformly bounded and variance bounded below). Averaging bounded characteristic functions removes the conditioning. Thus √N times the wrapped estimation error converges to a centered normal with variance 4. This matches the ideal efficient information bound including the pilot cost. The result is local asymptotic efficiency, not a finite-sample mean-square bound. This adaptive sequence is outside the fixed universal quartet restriction of RCF4.

## ABA2 · CONDITIONAL · Finite acquisition without prior frame alignment

Use the same unknown-phase algorithm with the [CCT3](../phase-618-collision-contrast/FINAL-MEMO.md) finite strip, independent stationary preparation, trusted gates and vacuum channels. Allocate 25000 pairs to each pilot orientation and 50000 to the final quartet. For the finite guarantee replace the one-step estimate by the clipped marginal estimate below. The algorithm does not require the true angles. The power and accuracy theorem covers |θ−π|≤0.4 with arbitrary α,β. It does not certify that membership from the data.

For each pilot tag use the first 10000 coincidences, abstaining on shortage. The CCT3 tag probability is above 0.45. Conditional phasor bias is at most 8/900. With component error 0.1, each angular error is below e=0.16 by the tangent disk bound. The four shortages and eight components cost at most 4 exp(−125)+16 exp(−12.5) by the extended subsequence argument. On this event the oriented arcs never cross the zero-difference cut, so |θhat−θ|≤2e and both centered frame errors u,v have modulus ≤e.

Set h=sin(θhat/2), s=sin(θ/2), and p the actual common single-particle transmission in the infinite-strip comparison. With the estimated quartet the infinite-strip CHSH mean is

    2p² [cos u cos v + h s (cos u + cos v)/2 − h sin u sin v/2] / √(1+h²).

Indeed B₀+B₁ selects the fitted X and B₀−B₁ selects the negative fitted D. The only extra term in the D,D correlation is sin u sin v /2 from XX, and the X,X term has no YY contribution. An initial estimate omitted the XX contribution to the rotated D,D term. The corrected receipt retains its worst sign.

With r=1−e²/2, s≥0.98, h≥1−0.36²/2 the corrected lower bound is

    √2 p² [r²+ (1−0.36²/2)·0.98 r − e²/2] − 0.004

including the strip correction. It exceeds 2.30. Test the fresh mean at 2.10 as in SSS3. Conditional local false rejection is at most exp(−15.625). For estimation average twice the A₀ signed count with its setting indicator, divide by 0.95, clip to [−0.25,0.25] and return twice arccos. Its pre-division mean is within 0.001+1/256²+0.2(1−r) of 0.95 cos(θ/2). With statistical tolerance 0.05 the angle error is below 0.12. The score and marginal deviations add at most 3 exp(−15.625) to pilot failure. Joint failure is below 0.0001. No coincidence conditioning is used in the Bell test.

## ABA3 · NO-GO · Weak-state uniform power

Even with ideal access compare α=β=0 and θ near zero with the product state at zero. The squared overlap is 1−3 sin²(θ/2)/4 by the four amplitudes. For N independent pairs every adaptive protocol therefore has total variation separation at most √(1−(1−3 sin²(θ/2)/4)^N) by pure-state trace distance. This tends to zero for θ=o(N^−1/2). Thus uniform power against every nonzero phase is impossible at fixed size. Separately in the ideal uniform-loss comparison with zeros for missing detections, even the best quartet has mean at most 2p²√(1+s²). A violation by this score requires s²>p^−4−1. Neither argument bounds all possible alternative loss assignments by that latter threshold.

## OPEN

Unknown lab axes, preparation drift and the occupied continuum are outside the finite calibration model. Determine whether common background subtraction suffices for the information task without invalidating unconditional Bell scores.
