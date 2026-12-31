# CLOSED · Same modular flow, different clock

## Record check

[Design](DESIGN.md), [sources](bibliography/), [MDA1–3](../phase-052-modular-access/FINAL-MEMO.md), [TC1–4](../phase-054-thermal-crossover/FINAL-MEMO.md). The exact finite-width derivative test and uncertainty rule below refine the design after choosing the ratio.

## TH1 — CITED · Geometry

With b=ℏβ in time units, k=π/b, the exponential chart y=exp(2kt) followed by x=log((y−y(l))/(y(r)−y)) on I=(l,r) is the translated [Cardy–Tonni chart, equation 31](bibliography/). At k=0 take y=t. This prior geometry alone carries no thermometric claim.

## TH2 — PROVED · Local equivalence with its resource condition

Use the phase 054 line covariance restricted to I. Its kernel is half the identity plus the principal value kernel
$$
 \frac{i}{2\pi}\frac{k}{\sinh k(t-s)} .
$$
Indeed scale the [G6a convolution](../phase-004-global-modes/SPECTRAL-CHECK.md) to coordinate 2kt. Its dimensionless Fourier variable for a wave exp(−iEt/ℏ) is −E/(2ℏk), giving precisely (1+exp(βE)) inverse. At zero k use the sharp kernel. For k positive the real factor equals
$$
 \sqrt{y'(t)y'(s)}/(y(t)-y(s)).
$$
Thus sending a wave to its profile divided by the square root of y prime in y coordinates is unitary and transports the background to a sharp interval. The two transformed principal-value radii have ratio tending to one on interior smooth tests, so their logarithmic discrepancy vanishes. Boundedness extends equality by density.

Write W for the analogous full change to x with square root Jacobian. In x the modular group acts by translation of profiles by +2πu, as in MDA2. Its one-particle h is the pullback of 2πi times differentiation on H¹ of the line, self-adjoint by the real Fourier multiplier −2πs with maximal weighted domain. The domain in t is precisely the inverse image of H¹ under W. For profile evaluation at t the transported argument is x inverse of x(t)+2πu, weighted by the square root of its derivative in t. Its velocity at zero modular time is
$$
 2\pi/x'(t)=2b\,\sinh(k(t-l))\sinh(k(r-t))/\sinh(k(r-l)).
$$
At fixed interior t as both ends recede this tends to b by division by the leading exponentials. At fixed ends as k decreases to zero it tends to 2π(t−l)(r−t)/(r−l) by sinh(z)/z continuity. These are pointwise velocity limits only.

Between any two charts the unitary obtained by matching x transports the entire background modular action. If the local signal corrections and all gates are transported too, the compressed covariance matrices coincide entrywise. Determinants then give identical word laws including common losses, and conjugation gives equal suprema for equally transported reader classes. The ordered signal spectral measure and MDA3 bound also coincide by spectral calculus. Thus the abstract local experiment cannot identify physical temperature without an anchor. A transported local correction need not extend to an incident positive-band Pauli pair with specified spectrum. This is why TC3 can distinguish fixed laboratory protocols. The same kernel can be realized by a line multiplier with no relativistic spacetime interpretation.

## TH3 — PROVED · Clock-anchored identification

On background-only copies take four known real nonnegative normalized modes in successive disjoint windows of width w centered at 0,D,2D,3D up to translation, with 0<w<D/2. Smooth bumps suffice. On separate batches measure pairs 12,34,13,24 with two commuting occupation counters. Each mode has an unknown stable positive vacuum transmission η_i. Define C_ij as minus the connected occupation covariance. By the two-mode determinant formula
$$
 C_{ij}=\eta_i\eta_j H_{ij}^2,\qquad
 H_{ij}=\frac1{2\pi}\iint z_i(t)z_j(s)\frac{k}{\sinh(k(s-t))}\,dt\,ds
$$
for i<j, with reciprocal separation at zero k. These are strictly positive. Each single mean is η_i/2 by antisymmetry, independent of k. Form
$$
 R=\sqrt{C_{12}C_{34}/(C_{13}C_{24})}
   =H_{12}H_{34}/(H_{13}H_{24}).
$$
All four transmissions cancel. For positive k the log derivative of H is the average of 1/k−d coth(kd) with d=s−t under its normalized integrand. Differentiation is valid by compact separated supports and integrable weights. The function d coth(kd) strictly increases since sinh(2kd)>2kd. Every far distance exceeds every near distance. Consequently
$$
 (\log R)'\ge 2[(2D-w)\coth(k(2D-w))-(D+w)\coth(k(D+w))]>0 .
$$
Continuity at zero follows by uniform kernel convergence away from the diagonal. Hence equal ratios imply equal k including zero. The lower derivative bound tends to 2(D−2w)>0 at infinity, so every finite ratio at least R(0) has exactly one inverse. At zero the derivative vanishes by the even kernel expansion, precluding a uniform Lipschitz inverse there. For shrinking windows the kernel varies uniformly little relative to its central value at fixed k. Each mode integral cancels, giving the check R→4 cosh²(kD). No infinitesimal gates are needed for identification.

## TH4 — CONDITIONAL · Rejection rule

Assume independent fresh trials within each fixed pair setting, stable means, calibrated profiles and time scale, determinant statistics and independent vacuum losses. For n trials per setting and error probability α in (0,1), bound the twelve empirical means (two singles and one joint per setting) simultaneously within sqrt(log(24/α)/(2n)) by the two-sided Bernoulli bound [M17](../phase-003-fermionic-readout/CAPTURE.md) and union bound. Clip to [0,1], multiply the singles intervals and subtract the joint interval. If any upper endpoint is nonpositive the positive-correlation-magnitude model is excluded on the coverage event. If a lower endpoint is nonpositive leave the ratio unresolved. Otherwise propagate positive intervals through R and invert TH3 on its range. An interval wholly below R(0) rejects the joint assumptions. Systematic allowances require separate widening. A disjoint interval from independent thermometry rejects their joint compatibility, without diagnosing the failed assumption.

A common rescaling of all clock coordinates by a>0 and k by 1/a preserves H by unitary dilation. Unknown time scale therefore defeats absolute thermometry. Pair-dependent losses, phase-changing gates and interacting backgrounds lie outside this certificate. These calibration batches cost 4n copies and are separate from a single signal decision. This is not a simultaneous four-setting inference on one electron.

## Decision

055-1 and 055-2 establish where an external clock enters. Next test whether clock-anchored background counts can bound signal gain without assuming the exact Fermi profile. A finite list of probes may miss off-plane correlations. Review priority separately.
