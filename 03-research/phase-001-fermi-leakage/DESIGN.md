# Design fixed on 2026-12-12 before analysis

## Record check

The route register was empty. The project and context searches for Fermi, window, aperture, sideband, bandwidth, Hardy, Wiener, gate, projection, leakage and rotor found E1–E3 and the D1 state classes in the brief, with no calculation. The literature check must precede any attempt. See [bibliography](bibliography/).

## Physical question and model

Time means the coordinate of a temporal detection mode admitted by a window of duration $T>0$ in seconds. The observable under test is its overlap with an ideal zero-temperature, one-channel sea filled below chemical potential zero, linearized over the whole real energy axis. Use the Fourier transform with kernel $e^{+2\pi i\nu t}$ and energy $h\nu$. The positive-energy **labels** use the opposite exponential. A normalized gate is a test mode, not a compactly supported excess electron of positive energy.

On $(0,T)$ take
$$
 g(t)=T^{-1/2}\sum_{j=0}^{W-1}c_j e^{-2\pi i (N+j)t/T},\qquad \sum_j|c_j|^2=1.
$$
Extend by zero to the line. Use integer $N\ge1$, $W\ge1$ and $0\le p<W$. Require the interior traces of derivatives of orders $0,\ldots,p-1$ to vanish at both ends. No restriction for $p=0$. No arbitrary change of basis or endpoint identification in the line model. Define
$$
 D(N,W,p)=\sup_g\int_{-\infty}^{0}|\widehat g(\nu)|^2\,d\nu.
$$
The discrete filled-mode rule gives zero on this band. Compare absolute errors, with no renormalization on detection. There is no device model in this test.

## Competing predictions and decision rule

- **OPEN H0**. Large N suffices uniformly for all widths once the gate vanishes at its endpoints. Test by coherent superposition against individual modes. A sequence with $p=1$ and positive liminf refutes it.
- **OPEN H1**. For each fixed p suppression holds exactly when $W/N\to0$. Test both implications, including subsequences with $W/N$ bounded below. A witness must obey all trace constraints.
- **OPEN H2**. Proposed variable-order rule for arbitrary sequences $N\to\infty$ and $0\le p<W$ is $D\to0$ if and only if $W/[N(p+1)^2]\to0$. The square is a hypothesis about resolution of a band edge under polynomial constraints. Alternatives include linear growth in p and suppression at any diverging order. Contradict either implication by a countersequence or prove both. The fixed-p result alone cannot decide this.

## Procedure and controls

1. Screen primary and adjacent literature, register coverage, then compare the exact compressed quadratic form with the periodic prediction. Seek analytic upper estimates uniform in the coefficients and constructive lower tests. Keep p fixed for the first comparison.
2. Check units, normalization, Fourier sign, an isolated mode, endpoint cancellation and duration rescaling. Separate a finite line energy second moment from a mere finite rotor index. Test a limit with $T$ growing at fixed $hN/T$. Include a smooth witness even if a discontinuous one works.
3. Cross-check by deterministic quadrature on an explicit finite set of bands. Specify truncation, arithmetic and tolerances before inspecting the output. No random sampling, fit, experimental dataset or empirical inference. An inconsistency suspends the affected calculation. A finite pass cannot decide H1 or H2.
4. For varying p require control independent of p. Compare any asymptotic argument with the near-single-vector class $p=W-1$. Preserve changes made after inspection with their dates and reasons.

## Limitations

A real sea has a dispersion relation, temperature and a bandwidth. Boundary nulls alone do not specify a realizable pulse, its rate or its noise. The supremum is a worst-case error on gates. It is neither a minimum over gates nor a time–energy product or a detector efficiency. No conclusion on the optimality of von Mises states or a universal time operator follows.

## Numerical protocol fixed before computation on 2026-12-12

These choices follow the analytic work. They test the algebra and Fourier conventions, with no change to H0–H2. Routes 001-1 and 001-2, the search record and the full project including context were checked for earlier quadrature or sign-pattern tests. None was present.

- Check integer orthogonal polynomials at every width 2 through 18, every degree from 1 through W−1, and exact Cauchy transforms at $a=1,7/3,29$. Require exact equality, including the last degree. Check the Chebyshev residual at each grid point for those degrees and shifts.
- Use direct midpoint integration in time with 8192 cells for N = W = 16, both trace-zero sign patterns and an isolated mode, T = 0.5 and 3 seconds, $x=1/4,15/4,35/2$. Compare the complex amplitude divided by $\sqrt{T}$ with (1), absolute tolerance $10^{-5}$. Include a positive-frequency resonance to expose sign reversal.
- Use binary64 composite Simpson quadrature with 8 and 16 panels per period through $128N$ for both signs at N = W = 16, 32, 64. Require agreement within $3\times10^{-8}$ absolute. Check both against monotone endpoint sums with $10^{-12}$ rounding slack and against analytic inequalities with $10^{-7}$ slack. Bound the tail separately. Log any failure before modifying a tolerance.
- The two paired formulas in the first memo show that S is positive and decreasing. Thus the integrals per period are bracketed by squared endpoint values divided by $2\pi^2$. For any zero-sum vector, subtract $1/a$ from each reciprocal to get $|S_c(a)|\le\sqrt W(W-1)/a^2$. The omitted mass above R is at most $W(W-1)^2/[3\pi^2(N+R)^3]$. These are analytic bounds. Evaluated endpoints use ordinary floating point without directed rounding. Resolution agreement is a diagnostic.
