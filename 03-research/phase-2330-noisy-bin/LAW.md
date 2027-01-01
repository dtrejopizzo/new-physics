# Sharp late-bin power under matched noisy readout
## Record check
[2328 E](../phase-2328-coincidence-floor/LAW.md) gives the noisy obstruction. [2329](../phase-2329-dark-bin/LAW.md) uses rare ideal clicks. Searches across context and research for unknown and predictable false clicks found [2292](../phase-2292-private-port-routing/FINAL-MEMO.md) on a different null test. [Screen](bibliography/). Unequal scaling of the two arguments of a polarization is the design change.

## NB2330A · CONDITIONAL · Readout class
Use [2327 A](../phase-2327-bin-contraction/LAW.md), with the same unknown profiles, unknown stationary temperature in a known compact positive interval, private choices, matched blanks and two aggregate activity floors. On rail j in attempted block i each ideal terminal bit x is independently randomized with probability of reporting one equal to

    a_ij + b_ij x,    0≤a_ij,   b_ij≥b_min>0,   a_ij+b_ij≤1.

The parameters are fixed before the current private choices and identical for the signal and blank on that rail. The success flag is exact. Assume b_min<1. The class includes any fixed false-only channel with 0<p≤min(1/2,1−b_min), using a=p and b=1−p. The fixed known p experiment is also considered separately. Use n attempted blocks and expected absolute error for the late probability of the normalized bare gated pair. Write α=arctan(θ)/π. Suppress fixed log powers in all rates.

## NB2330B · PROVED · Power and converse
The minimax power on each temperature slice is

    min(1/8, 2α/5)

both with fixed known p>0 as above and over A's unknown predictable channels. The same estimator works throughout the temperature interval. Indeed the thermal lower bound of [2326 D](../phase-2326-common-carrier/LAW.md) transfers by postprocessing the clean histories online with fixed false clicks before passing them to the policy. The matched continuum family of 2328E gives the other lower bound p^(1/4) n^(−1/8) even for disclosed constant p and nominal hardware. Constants for the fixed-p power need not be uniform at zero.

## NB2330C · PROVED · Removing offsets while retaining the calibration precision
Conditionally on ideal bits the expectation of the observed signal minus blank equals b_ij times the ideal difference. Independence across rails therefore multiplies the flag-weighted product of [2309 B](../phase-2309-heralded-pair/LAW.md) by b_i1 b_i2. No offset survives. The resulting product gain has its original floor times at least b_min². For blank-only calibration, use complex polarization even for diagonal queries. With inner product linear in the second argument, the weighted average of the four quadratic means on r u + z s v with weight conj(z), z uniform over fourth roots, equals r s times the desired matrix element for real positive r,s. Constant offsets cancel by the same averaging. In the actual capture law use strength √x multiplying the entire row, divide the observed bit by x and extrapolate the weighted average to zero as in [2312 C](../phase-2312-weak-calibration/LAW.md). The offset cancels separately at each x before interpolation in conditional expectation because current settings are private. The interpolation nodes cost only log powers even for a nonzero offset. The survival Taylor bound applies to the physical row sum before undoing r s. In all uses here inverse scales grow at most polynomially, so increasing interpolation order to a sufficiently large constant times log n makes the scaled bias below n^−10. This argument also works for the product query with two independent private phases and strengths.

In particular a bounded test of slope k≥1 paired with a smooth anchor uses r proportional to 1/k and s constant, at sufficiently small common prefactors. The single-bit score is bounded by O(k) up to logs regardless of noise. The other rail's two anchors use constant scales. Hence the variance O(k²) and range O(k²) required by [2314 B–F](../phase-2314-detail-sketch/LAW.md) hold with the extra contrast factors in the common monitor. This includes signed sketches after their height normalization. The thermometer monomials and diagonal prefix monitor of [2322 C](../phase-2322-blind-thermometry/LAW.md) use the same polarization with log costs. The proof there applies to effective gains b_ij η_ij |g_ij|², using their reduced floor when choosing thresholds. All stages retain the original predictable timing and no separate trials are granted. Unknown offsets are removed in expectation only. We use bounded-bit variance throughout.

## NB2330D · PROVED · Four independent row scales
Use the two-mass contraction of 2327C. For each scale tuple write m≤M for the smaller and larger side maxima, P=mM and t for the sum of shifted indices. Before expansion omission costs exp(−αt)/P. After factoring out exp((1−α)t), there are O(m²) product labels up to logs. On **each** rail the test on the smaller side has bounded height and slope O(m) by its rotated analysis representation. The opposite test obtained by applying the adjoint to the projected column has bounded height and slope O(M). This distinction matters even if only one rail on the smaller side reaches m.

Keep the pilot, quadratic correction and post-pilot linear mesh k comparable to n^(1/5)/√m of 2327D. Restrict to P⁴ exp t≤√n, hence m≤n^(1/16), inside the previous slope estimates. For a base term choose scales proportional to 1/m and 1/M on each rail, with small constants and log allowances. For a single inverse correction only one of the four rows has an additional slope cost

    D = n^(1/10)/m^(3/2)

by 2327D. Replace the corresponding inverse scale m or M by m+D or M+D. The row height remains bounded. This respects the same caps by the triangle inequality and the interpolation strength restriction. Each rescaled signal product now has absolute score bounded by the product of four inverse scales up to logs, by C and the bounded differences. Including label selection and a fixed-probability choice among the base and four single corrections gives root sampling error at most

    m² P² (1+D/m)/√n ≤ P³/√n + P² n^(−2/5).

Here m²≤P and mD=n^(1/10)/√m. The variance bound requires no independence of the incident electrons. The martingale estimate centers at the current effective product gain times the common functional. Private inverse weighting across effects and tuples leaves the same realized average gain for numerator and denominator.

## NB2330E · PROVED · Assembly
The conditional mean argument of 2327E is unchanged. The calibration moments have the same precision by C and the four row scales cancel exactly after extrapolation. Single correction error costs P n^(−2/5) and discarded multiple residuals cost m² M n^−1/2, within D's budget. Use both cutoffs

    P⁴ exp t ≤ n^(1/2),    P³ exp t ≤ n^(2/5).

For the first cutoff omission and retained error have exponent at least min(1/8,α/2) since 3 log P+(1−α)t≤max(3/4,1−α)(4 log P+t). The second gives min(2/15,2α/5) by replacing 3/4 with 2/3 and powers four and three with three and two. The omitted terms follow by the dual inequality log P+αt≥min(1/r,α)(r log P+t) at r=4,3 respectively. Since 2/15>1/8 these bounds give B. The proxy temperature argument and positive denominator clipping of 2327F use only the effective monitor floor and C's rank moments. In particular no temperature mismatch is amplified before the exact inverse comparison of 2322E.

## NB2330F · PROVED · Scope and falsification
For fixed nonzero p the crossover occurs at α=5/16, or θ=tan(5π/16). Below it the ideal and noisy powers agree, with no assertion about constants. Above it false clicks strictly reduce the power compared with 2329B. This is an asymptotic statement about a fixed bin and this instrument. If p vanishes with n the lower and upper bounds need not match. Arbitrary setting-dependent offsets are excluded for a reason: even with zero physical input a reporting probability 1/2+δ Re z for a publicly revealed polarization phase produces a spurious weighted mean δ/2. It fits valid binary channels with small δ and contrast slack, but violates the privacy timing. This example invalidates the score cancellation under that change, not every possible estimation scheme.

## NB2330G · NUMERICAL · Controls
[Exact control](checks/control.py) checks offset and product cancellation, the public-setting counterexample and cutoff exponents. No finite checks certify the continuum transfer. Priority and independent proof review remain open.
