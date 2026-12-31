# CLOSED · Noisy intensity and finite harmonic monitors

## Record check

[475-1](../phase-475-intensity-cut/FINAL-MEMO.md) reopens for uncertain signs near zeros and imperfect matching. [Search](bibliography/). Priority OPEN. Thresholds and harmonic orders are post-design. An initial edge norm guess .026 failed the arithmetic test. The proof uses .041.

## NIC1 · PROVED · Protected signs

Keep θ=5, b=.0001 and the independent balanced experiments of [IAC3](../phase-475-intensity-cut/FINAL-MEMO.md). The nominal envelope a consists of the two adjacent IAC2 trapezoids of length L=.03, ramp r=.0003 and height A=1/√(2(L−4r/3)) between 4 and 4.2. Only a is supplied. The actual real unit g vanishes at the unit aperture endpoints, has Lipschitz constant at most 15000 and satisfies

    ∫ |g²−a²| ≤ .001.

This specifies an intensity uncertainty set in capture coordinates. It contains both IAC2 choices and permits unknown support, extra zeros and unequal masses. The derivative cap applies to g. It implies a finite physical coupling slew by HTC1 since |g|≤15000 by the endpoint condition and D≥1−b. No measured device tolerance is asserted.

Trim cr from each end of each nominal lobe with c=5/8. At any zero in a remaining core, move toward the center (continuing past it if necessary) for distance cA/15000. Throughout this segment a≥cA and |g|≤15000 times distance. The integral of the positive deficit is at least 2(cA)³/(3·15000)>.0005, impossible by equal normalization. Each core therefore has a definite sign.

Let v equal a multiplied on each nominal lobe by its core sign. The nominal squared mass in all four trimmed ends is 4A²rc³/3<.041². The modulus error in L² is at most √.001<.032 by the pointwise square-root inequality. Thus ‖g−v‖<.114. Since both are unit, subtract I/8 from the thermal multiplier as in IAC3 to obtain |J(g)−J(v)|≤‖g−v‖/4<.0285.

## NIC2 · PROVED · Monitor and decision

On each lobe separately use local time t from its left end and the normalized mode

    m(t)=√(2/L) (sin(πt/L)+sin(3πt/L)/3)/√(10/9),

zero outside. Orthogonality gives unit norm. It is nonnegative by the triple-angle identity, vanishes at both ends and has peak derivative below 1720. These are two local harmonics with highest frequency 50 cycles per unit window. Gating produces spectral tails, so this is a finite local basis with finite slew, not a strict Fourier cutoff.

The overlap with a flat height A on the lobe is at least 2√10/(3π)>.67 by integration and A≥1/√(2L). Taper and possible wrong signs on the ramps together lose at most 2A·1720 r², since |m| is bounded by 1720 times endpoint distance. The modulus error costs at most .032 and replacing g by h costs ≤1/9999 by HTC1. Thus each sign-oriented overlap exceeds .63. Use 50000 fresh trials per lobe with the isolated auxiliary and score orientation in IAC3. The same binomial bound with z=.0063 gives probability of either wrong sign below .069478, counting ties adversely.

Return .134 for equal inferred signs and .040 otherwise. The [check](checks/core.py) and [receipt](experiments/core.txt) certify these nominal values within .010 as follows. Use 400 equal bins per lobe, exact signed trapezoid masses and midpoint distances. The kernel K of IAC1 has derivative bounded by 2π∫ x exp(−x/5) dx <158, so displacement costs at most 158L/400 per unit mass product. Truncate the alternating Lorentzian expansion of IAC2 after 64 terms with absolute kernel remainder ≤5/65 by integrating the exponential majorant. Bound π with Machin's identity (the tangent addition formula gives 4 atan(1/5)−atan(1/239)=π/4 in the first quadrant) and alternating sums. Each Lorentzian 5k/(k²+(10πt)²) has derivative in π of magnitude at most 5/(2πk) by maximizing u/(1+u)². Opposite π endpoints and directed integer rounding thus cost at most 128 billionths over 64 terms. Multiply the combined kernel error by the squared absolute mass ≤2L by Cauchy–Schwarz and allow .001 for flooring the answer. Total error on correct signs is below .0385.

## NIC3 · NO-GO · Removing shape regularity

Intensity uncertainty alone cannot guarantee even a constant sign on one core. Multiply the first nominal lobe by a continuous factor equal to one before its midpoint minus ε, falling linearly to minus one at midpoint plus ε and remaining there. Keep the other lobe unchanged and normalize. The squared mass loss is at most 2εA² before normalization and the L¹ intensity change at most twice that. As ε tends to zero the first monitor overlap with g tends to zero by reflection symmetry, leaving at most the HTC1 correction for h in the limit. This defeats the uniform overlap argument. It does not exclude other monitors.

## OPEN

The intensity-only failure bound ≥1/2 still follows from IAC2 inside this set. The monitored protocol assumes a certified envelope tolerance and derivative cap, with no charge for establishing either, ideal balanced readout and a coherent reference. Can direct intensity samples certify useful core signs within the same total budget?
