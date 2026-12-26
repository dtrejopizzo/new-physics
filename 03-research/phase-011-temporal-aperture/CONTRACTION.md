# Which large-window limit is operational?

## Record check

2026-12-12. [E1 design](DESIGN.md), [twist calibration](BOUNDARIES.md), [exact erasure](EXACT-RESOLUTION.md), [rotor review](bibliography/ROTOR-REVIEW.md), [smoothing review](bibliography/RESOLUTION-REVIEW.md). The Lie algebra contraction is established. The separate statistical test here keeps an energy scale, a noise kernel, optional quantum memory and an input class. The [previous bandwidth limit](../phase-001-fermi-leakage/UNIFORM-THRESHOLD.md) concerns a different uniformity question.

## TA8 · PROVED · local Weyl limit

Let $\omega=2\pi/T$, $\phi=\omega t$, and in angle coordinates set $L=-i\partial_\phi$ on $H^1(-\pi,\pi)$ with the twist of [TA2](BOUNDARIES.md). The unitary coordinate change includes the factor $\omega^{-1/2}$ on wave functions. For $U=e^{-i\phi}$ the domain is invariant, $[U,L]=U$ there, and $A_\beta=-\hbar\omega L$. Sine and cosine are commuting bounded multipliers. Their commutators with L give the plane Euclidean Lie algebra by differentiation. General twists can require a cover for the rotation group since a full turn gives a phase.

Use $X_T=\sin(\omega t)/\omega$. On any smooth compactly supported line packet inside the gate the energy derivative is already exact, $[X_T,A_\beta]=-i\hbar\cos(\omega t)$, and
$$
 |X_T-t|\le\omega^2|t|^3/6,\qquad |1-\cos(\omega t)|\le\omega^2 t^2/2 .
$$
At fixed a the embedded unitary $J e^{-ia A_\beta/\hbar}J^*$ agrees with translation by a in the argument on packets supported inside $(-T/2+|a|,T/2-|a|)$. On the rest the norm error is at most twice the omitted tail norm. The embedded phase $J e^{ibX_T}J^*$ differs from multiplication by $e^{ibt}$ on $[-R,R]\subset I$ in norm by at most $|b|\omega^2R^3/6$ there, with twice the tail norm outside. Thus both converge strongly for each fixed displacement, uniformly in the twist. Boundedness gives convergence of finite products. The limiting translation followed in operator order by multiplication satisfies $S_a D_b=e^{iab}D_b S_a$. These are ordinary Weyl kinematics on the full line with the stated sign. The incoming positive-energy sector does not admit arbitrary downward boosts as a unitary group.

## TA9 · PROVED · a resolution law with a uniform remainder

Let the input be any normalized aperture packet, possibly entangled with a retained memory. A mixed input may be purified by enlarging that memory. Define $\tau^2=\int(t-t_0)^2\|f(t)\|^2dt$ about any common time origin $t_0$. Compare a twist law $\mu$ to the line, with identical independent Gaussian energy errors of standard deviation $\sigma>0$ added before observing the **real** energy label. Denote the output trace distance, including the retained memory, by d. Without memory this is total variation, with the factor one half. Write $s=\sigma/\Delta$, $G_s$ for the unit-circle wrapping of a centered Gaussian of standard deviation s, and
$$
 W_\mu(s)=\operatorname{TV}(\mu*G_s,\mathrm{Haar}).
$$
Then
$$
 \boxed{\quad W_\mu(s)\ \le d\ \le \min(1,W_\mu(s)+4\pi\tau/T).\quad}
$$
For $\sigma=0$ one has exactly $d=\operatorname{TV}(\mu,\mathrm{Haar})$. The bounds are uniform even when $\mu$ or $\sigma$ varies with T. The folded label alone gives a test within $4\pi\tau/T$ in distance of the best test with the full output and memory. This is about identifying **which analyzer** was used. The residue alone carries no information about the input.

**Lower bound.** The operation $E\mapsto E/\Delta\bmod 1$ after the error gives exactly the two wrapped laws, by TA2. With no blur, the reverse operation for this pair of hypotheses is sampling the common conditional output at the specified twist, including the memory. This proves exact equality in that case.

**Derivative estimate.** For a purified packet take $v(E)=e^{-it_0 E/\hbar}FJ f(E)$ as a vector in the memory and $P(E)=|v(E)\rangle\langle v(E)|$. Denote trace norm by $\|\cdot\|_1$. Differentiation, Cauchy–Schwarz and Plancherel give
$$
 \int\|P'(E)\|_1dE\le 2\|v\|_2\|v'\|_2=2\tau/\hbar .
$$
The memory-valued density for the line after blur is $Q(x)=\mathbb E P(x-Z)$ where Z has Gaussian density K. Its trace has uniform residue modulo $\Delta$.

**A coupling on one cell.** For fixed real r define $w(r)=\Delta\sum_j K(\Delta(j+r))$ and take $Z_r$ on that grid with weights proportional to K. Couple $Z_r$ with Z so that $|Z_r-Z|\le\Delta$. In fact, round Z down to the grid. Its mass at z divided by the mass of $Z_r$ there is a positive constant times $\int_0^\Delta K(z+u)/K(z)\,du$, decreasing with z for a Gaussian. For rounding up the ratio is increasing. A decreasing ratio of normalized masses puts more cumulative weight below each threshold, by a single crossing of one. Thus the grid law is stochastically sandwiched by both roundings. Using the same uniform quantile gives the asserted coupling, for every r. All distribution functions here are measurable in r. The same proof works for a strictly positive log-concave density with a convergent periodization.

**Upper bound.** For twist $\beta$ the blurred output density at x is $w(r)\mathbb E P(x-Z_r)$ with $r=x/\Delta-\beta$, by the sampling formula. Replace it by $w(r)Q(x)$. Its integrated trace-norm error is at most
$$
 \int dx\, w(x/\Delta-\beta)\,\mathbb E_Z
 \int_{x-Z-\Delta}^{x-Z+\Delta}\|P'(y)\|_1dy
 = 2\Delta\int\|P'(y)\|_1dy .
$$
For each fixed Z and y the range in x spans exactly two periods of a function of mean one. The marginal Z in the coupling is the same for every x. Average over twists. The replacement has density $Q(x)$ times the wrapped likelihood ratio against Haar. Its distance from Q equals $W_\mu(s)$ because the trace of Q has uniform residue. Dividing the previous error by two proves the result. Discarding a purifying subsystem preserves the upper bound. For a common gate and independent loss the shared no-click effect contributes zero to the difference. Multiply both bounds for the normalized transmitted packet by its transmission probability to obtain per-incident bounds.

## TA10 · PROVED · crossover and counterexamples

On normalized aperture states, for fixed non-Haar $\mu$ and $\tau/T\to0$, $d\to0$ **if and only if** $\sigma T/h\to\infty$. Indeed the wrapped Gaussian has Fourier coefficients $\exp(-2\pi^2 j^2s^2)$. Any nonzero nonconstant Fourier coefficient of $\mu$ gives the lower bound $|\widehat\mu(j)|\exp(-2\pi^2 j^2s^2)/2$ on W by a bounded test. For large s summing the positive-frequency exponentials gives a vanishing upper bound. For $s\to s_0>0$ finite the limiting distance is $W_\mu(s_0)$ by uniform series convergence. As $s\downarrow0$ it tends to the unsmoothed value by contraction and lower semicontinuity of total variation under weak convergence on the circle (continuous tests suffice by regularity). A per-incident equivalence criterion also needs transmission bounded away from zero.

At bounded $\tau$, also taking $\sigma\to0$ recovers the **unblurred** line record, since translating P by Z costs at most $\mathbb E|Z|\tau/\hbar$ in trace distance. For a fixed line packet of finite second time moment truncated to the increasing window, the unnormalized input density error is bounded in trace norm by twice the omitted vector norm by expanding the two rank-one operators. The separate miss probability is the squared omitted vector norm. Truncation preserves a uniform second time moment after normalization for large T. This gives a controlled contraction with real outcomes. Keeping an exact lattice and moving its spacing to zero only gives the local limit of TA8, with maximal TV separation for each sharp lattice. Even for a fixed line packet without that moment, the truncated second moment divided by $T^2$ vanishes by dominated convergence of the restricted squared relative time against its density. The untruncated spectral density is trace-norm integrable, so translations are continuous in its integrated trace norm by approximation by continuous compactly supported functions. Together with the truncation estimate this still gives convergence when the Gaussian error goes to zero and its width in cells diverges, without the finite-moment rate.

**Endpoint challenge.** The condition on packet duration matters even for a fixed nonzero $\sigma$. Use a rectangular aperture with unit efficiency. Choose one real unit bump supported in $(-r,r)$ and sum equally weighted copies centered at $\pm(T-b)/2$ with $b>2r$ fixed. At displacement a equal to b, for large T the only extra term of [TA6](EXACT-RESOLUTION.md) for a fixed twist is the wrapped overlap of size $1/2$. Thus $d\ge e^{-b^2\sigma^2/(2\hbar^2)}/4$ independently of T. The ordinary line overlap at b vanishes. Both lobes have fixed derivative cost. Multiplying them by a common carrier changes the phase of the overlap but keeps its modulus. For a zero-extended smooth unit packet f before modulation, the probability removed by the positive-energy projection after a carrier $E_0>0$ is at most $\hbar^2\|f'\|^2/E_0^2$ by Plancherel and the second moment. The normalized projection has pure-state trace distance equal to the square root of that removed probability. The two gated records therefore change their mutual distance by at most twice this square root. A sufficiently high **fixed** carrier retains a strict separation in the excess-sector model. This step has a finite carrier price but does not realize a whole sharp analyzer in hardware.

**Failure of a width-only rule.** For a fixed twist, uniform energy error over one full cell annihilates every nonzero residue harmonic. The coupling proof extends here directly since conditional and unconditional errors lie in the same interval of length $\Delta$. Hence $d\le4\pi\tau/T$. A Gaussian of identical variance gives $d\ge e^{-\pi^2/6}/2$ at every T. Matching RMS resolution and first two calibration moments does not match operational risk. Exact equality for all packets at fixed T has the separate [support criterion](EXACT-RESOLUTION.md).
