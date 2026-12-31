# Touching apertures: sharp gain ceiling for the online triplet rule

## Record check

[Design](DESIGN.md), routes 271–275, [JK](ONLINE-PAIR.md), [JM](HERALD-CEILING.md), [209](../phase-209-reflection-memory/FINAL-MEMO.md), [211](../phase-211-logarithmic-apertures/FINAL-MEMO.md), [223](../phase-223-mirror-peak/FINAL-MEMO.md), [screen](bibliography/). Change the spectator windows to (−1,0),(0,1). Keep the two independent signal banks and the two identical sharp spectator lines, η=.8, fixed normalized spectator rows repeated on both lines, and JK's trigger on the weak first branch. The finite log widths and enclosure points were selected after analysis. Priority OPEN.

## AP1827JO · PROVED · Shape-independent optimization for this decoder

Use the center Fisher trace. Write u for the weak signal branch probability and l for its slope. On a single signal let k be the random aligned slope, zero when inactive, and write r=Pr(k>0), J=E k, B=E k². The separable optimum on the fixed signal outputs is 2B. In [IN](SEA-PAIR.md) notation let p,q be the two local spectator occupations after loss, z the squared coherence, W the probability of charge one on each side and t the conditional visibility. Define

    G(t)=(1−r/3)(tl)²+(4/3)tlJ−B/3.

This averages the success gain over the second local baseline including the inactive sector. The exact relative gain is

    u [W G(t)−2p(1−p)l²]/(2B).

Indeed JK's Bell bits have uniform law even conditional on a later failure sector: equal rail statistics make the first charge-one marginal maximally mixed in each such sector. The failure sectors at the later site are one-dimensional. The fallback measurement retains precisely the second local score. This accounts for all attempts.

Convexity and G(0)≤0 imply G(t)≤tG(1). Since Wt=2z and the covariance lies between 0 and ηI,

    z ≤ min(pq,(η−p)(η−q)) ≤ p(η−p).

Thus the relative gain is at most u p [ηG(1)−l²−p(G(1)−l²)]/B. The [certificate](checks/adjacent_gain.py) verifies ηG(1)>l² and G(1)>l² using JK's contamination bounds. The maximizing point and supremum are

    p* = [ηG(1)−l²]/[2(G(1)−l²)],
    sup = u [ηG(1)−l²]²/[4B(G(1)−l²)].

Here 0<p*<η since η>.5. This envelope also applies to any other disjoint windows. It is sharp for touching windows by JP below, and is not attained: a nonzero compactly supported combination cannot have identically zero negative-frequency projection by analytic continuation, so the two-mode covariance is strictly positive. The upper bound pertains to the prescribed JK readout, not arbitrary joint measurements.

## AP1827JP · PROVED · Approach to the envelope

On either side parameterize the positive distance x from the edge by a=log x. The unitary change sends f to exp(a/2)f(exp a). Temporarily extend both distance ranges to (0,∞). In this chart the negative-frequency projection on the full line acts by a two-by-two Fourier multiplier M(s) with diagonal entries (1±tanh πs)/2 and off-diagonal entries of modulus sech(πs)/2 and constant opposite imaginary phases. Choose the frequency orientation giving the earlier entry the plus sign. Indeed the diagonal kernels have half the identity and opposite principal values i csch(a/2)/(4π) as in [Paper 02 Appendix A](../../04-papers/02-optimal-capture-modes/main.tex). The cross kernel is 209's kernel after substitution, ±i sech(a/2)/(4π). Its transform follows by substituting y=exp a and integrating y^(−1/2−is)/(1+y) to π/cosh(πs). The multiplier has rank one and trace one.

For log width L choose identical chart rows

    sqrt(8/(3L)) sin²(π(a+L)/L) exp(i s₀ a),   −L≤a≤0,

zero elsewhere. These belong to the actual unit windows. Their compressed covariance is η times the spectral average of M. The spectral law is symmetric around s₀ with variance 4π²/(3L²) by differentiation. The Bloch vector of M traces a unit circle with angular speed π sech(πs). Its squared second derivative norm is π⁴ sech²(πs) by adding squared tangential and normal components. Thus ||M''||≤π²/2. Taylor integration bounds the operator error from ηM(s₀) by ηπ⁴/(3L²). As L increases any 0<p<η can therefore be approached with q→η−p, z→p(η−p), t→1, proving JO.

## AP1827JQ · CONDITIONAL · Finite construction and control burden

Choose s₀ so the earlier diagonal after attenuation is .24, i.e. tanh(πs₀)=−.4. At L=96 the [exact receipt](experiments/adjacent_gain.txt) gives initiation probability above .17 and relative gain above .01. At L=64 the relative gain exceeds .006. The supremum lies between .01376 and .01379. For reproducibility, JK's vacuum sector masses are τ²/2 and τ−τ²/2 with τ=.8(1−10⁻⁷), each unnormalized slope τ²/2. Enclose each mass and unnormalized slope by ±.000004. Use p+q=η exactly. If E is the chart error, then z≥(.366−E)², d=pq−z≤(.24+E)(.56−E)−(.366−E)² and e=1−η+d. Substitute t=z/(z+2de), W≥2z in the positive success term. For the supremum lower bound evaluate the limiting parabola at .24. The upper bound maximizes the coefficientwise upper parabola, taking the upper G and lower l² in its original expression on [0,η].

The inverse chart rows vanish with first derivative at both endpoints of their support. At finite L they have bounded weak second derivative. The IC scalar capture inversion in [thermal loader](THERMAL-LOADER.md) has denominator ≥√.2, so a finite one-pole command and finite slew exist in the ideal passive port. But at a=−92 for L=96 the required peak coupling rate obeys

    Γ T ≥ η |f(exp(−92))|² ≥ η exp(92) [8/(3·96)] (1/12)^4 > 10^32,

by sin(π/24)≥1/12 and the passive survival amplitude ≤1. This is a lower bound for this waveform, not a necessary cost of every profitable adjacent pair. Classical correction can be deferred until the later capture completes, assuming ideal local retention and readout. The calculation gives no timing or statistical power guarantee for a laboratory test.

OPEN. The rare-trigger obstruction disappears at contact. The decoder ceiling still precludes a tens-of-percent relative trace gain. Determine whether a different joint readout or a paired source changes that ceiling at finite control cost. Signal copies remain two electrons each, four per attempt.
