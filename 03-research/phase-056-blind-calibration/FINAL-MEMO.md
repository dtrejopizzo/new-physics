# CLOSED · What finite background calibration can miss

## Record check

[Design](DESIGN.md), [source](bibliography/), [055](../phase-055-thermal-chart/FINAL-MEMO.md), [MDA2](../phase-052-modular-access/FINAL-MEMO.md), [PA1](../phase-040-publication-audit/RECOVERY.md). Reopen 055-2 with a nonparametric stationary filling. The exact finite interval obstruction below was added after the uniform estimate. Record correction on 26 December 2026 — phase 052 identifiers MA1–4 became MDA1–4 to avoid collision with phase 020. Statements unchanged.

## FBC1 — PROVED · The measurable part

Take the [053](../phase-053-aperture-limit/FINAL-MEMO.md) normalized compact positive-band Pauli pair and add q times each projector to a stationary multiplier m(E) between zero and one on the line. Require both sums to be contractions. Use gauge-invariant quasifree hypotheses, equal priors and fixed common vacuum transmission η>0 at most one. Restrict to I (whole line or bounded open interval). Let A denote the restricted background, P the restricted signal plane projection and d the positive covariance difference eigenvalue before loss including q>0. Independence and tracelessness follow from AL1. Let R project onto a finite calibration span containing P. Assume the exact background compression RAR is known. With B=(1−P)AP set
$$
 b_R=\|(R-P)AP\|_{HS},\quad
 \|B\|_{HS}^2=b_R^2+\|(1-R)AP\|_{HS}^2 .
$$
This follows by orthogonal splitting. For the TV increment G of the best two counters over the plane,
$$
 \eta^3 d b_R^2/4\le G\le4\sqrt{2}\eta\|B\|_{HS}.
$$
Apply PA1 within R for the lower bound and on I for the upper. The restricted rotation uses only calibrated directions. For faithful backgrounds the zero of the full block is exactly modular retention by MDA2. No claim of estimating the unbounded logarithm.

For an orthonormal basis of R, diagonal occupations and those of normalized pairwise sums with phases 0 and π/2 determine all entries by polarization after known loss correction. These settings use repeated background copies. If the recovered block has certified Hilbert–Schmidt error ε, replace b_R by the measured norm minus ε clipped at zero below and plus ε above. A lower bound on the optimum does not certify an inaccurately implemented rotation.

## FBC2 — PROVED · Uniform finite-window certificate

On an interval of duration T add to R the N normalized cell indicators of length h=T/N. For either member z of an orthonormal signal basis use its zero extension and unitary energy transform. Then
$$
 \|(1-R)AP\|_{HS}^2\le
 D_h=\sum_z\int \min(4,(Eh/\hbar)^2)|\widehat z(E)|^2\,dE .
$$
Indeed for the full-line output g of multiplier m on z, the squared error of cell averaging is the sum over cells of the double integral of squared differences divided by 2h. Enlarge the integration to all pairs on the line with separation at most h. Plancherel bounds each squared translation difference by the displayed integral for z since the multiplier modulus is at most one. Averaging over separations in [−h,h] proves the bound. Dominated convergence gives D_h tending to zero independently of the filling. Thus the squared coupling is known in an interval of width D_h and the upper bound in FBC1 uses at most the square root of b_R squared plus D_h. This does not make the two PA1 constants coincide. For gates avoiding sharp steps add the known approximation error in the projection norm times √2 to the residual norm bound by the triangle inequality.

## FBC3 — PROVED · Indistinguishable stationary alternatives

Fix any finite R including the signal plane, with the cells optional. Choose 0<c<1/2 and 0<q≤1/2−c. Compare flat half filling with half plus c times a sign on a bounded energy interval J containing the incident band, unchanged elsewhere. Both are strictly between zero and one, and both excess preparations are admissible by the operator norm bound. For each pair of basis vectors of R take real and imaginary parts of their conjugate Fourier products on J after zero extension. These are integrable by Cauchy–Schwarz. The [classical Hobby–Rice theorem](bibliography/) after affine rescaling supplies a common measurable sign annihilating all these integrals. Hence RAR is identical, as are every background and signal word law on R by quasifreeness. Even exact knowledge of the restricted states cannot help.

On the line, multiplication by the signed indicator sends each signal basis vector isometrically outside R since the band lies in J. The flat block is zero while the alternative has squared block norm exactly 2c². Thus the optimum gains differ by at least η³dc²/2 regardless of the number of calibrated modes. For η=1, orthogonal incident rays if available, q=c=1/4 gives d=1/4 and a TV bound of 1/128. The bound itself requires no orthogonality. The alternative depends on R. No single nonflat multiplier is asserted invisible along a dense exhaustion.

On the finite interval, the same perturbation sends each nonzero signal vector outside R after restriction, with strictly positive norm. Its zero extension has an entire energy transform by compact time support and cannot vanish on J. The signed band output is therefore nonzero and entire in time by bounded energy support, hence cannot vanish on I. The compression cancellation gives orthogonality to R. Thus every finite span can miss a strictly positive gain even here, but FBC2 forces the hidden gain to vanish uniformly with refinement when b_R=0.

## Decision

056-1 and 056-2 distinguish the attainable calibrated advantage from the optimum with knowledge of the sea. This obstruction allows nonmonotone occupations and a flat infinite-band reference. It does not disprove thermal identification in TH3. Next test a monotone, finite-excitation class and ask whether the line obstruction persists with that physical resource constraint.
