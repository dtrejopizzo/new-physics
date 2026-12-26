# Source increments and the timing control

2026-12-12 · [Design](DESIGN.md) · Routes 002-1 and 002-2

## Record check

The [register](../../05-meta-and-planning/ROUTES-INDEX.md) already excludes the uniform carrier rule on the sea. [R5 and R7](../phase-001-fermi-leakage/COHERENT-BANDS.md) specify the gates and occupation model. Searches for excess, above-edge, coherence, midpoint, sinc, dephasing and Bessel in the project and context found no earlier excess calculation. The [literature screen](bibliography/) locates G11 and J12. The aim here is the ideal increment at fixed continuous bandwidth. A phase-only pulse shape and a matched filter are familiar mathematical tools. There is no priority claim.

## Setup and observables

**CITED G11.** Equations (3)–(5) of [Grenier et al.](../../00-references/electron-coherence/) separate equilibrium and a single extra orbital above the edge. Use time normalization and the Fourier sign of phase 001. The physical hypotheses are a zero-temperature sea with one-body covariance $P_F$ and a pure, uncorrelated extra electron in a normalized mode $f$ orthogonal to the filled space. The source-on covariance is $P_F+|f\rangle\langle f|$, itself a projection. The ideal counter is the fermionic occupation of a unit mode $g$.

**CONDITIONAL E1** under those hypotheses and ideal occupation readout. Its source-off probability is $\ell(g)$ and its source-on probability is $\ell(g)+|\langle g,f\rangle|^2$. This follows by evaluating the two covariances on $g$. The sum is at most one by orthogonality. Thus the difference is $\delta_g(f)=|\langle g,f\rangle|^2$. Mixtures extend by linearity. Comparing the raw counts between gates without subtracting both individual baselines would introduce $\ell(A)-\ell(B)$. All subsequent mathematical estimates concern these squared overlaps.

Rescale $u=\nu_* t$ and $w=\nu/\nu_*$. A dimensionless unit vector $f$ corresponds to $\sqrt{\nu_*} f(\nu_*t)$ in time, with frequency amplitude $\widehat f(\nu/\nu_*)/\sqrt{\nu_*}$. Use the continuous band $1\le w\le 2$ and $N$ even. On $0<u<N$,
$$
 A_N(u)=\frac1N\sum_{j=0}^{N-1}(-1)^j e^{-2\pi i(1+j/N)u},
 \qquad B_N(u)=\frac1N\sum_{j=0}^{N-1}b_j e^{-2\pi i(1+j/N)u}
$$
with $b_j=1$ for $j<N/2$ and $-1$ otherwise, zero extension of both modes. Their norms are one by integration. They address different temporal profiles.

## Theorem E2 — PROVED

The ideal supremum in the [design](DESIGN.md) tends to **one**. A single input independent of N also yields a strictly positive limiting gap.

**Moving packet.** Set $F(v)=\int_1^2 e^{-2\pi iwv}\,dw$ and $f_N(u)=F(u-N/2)$. These are unit vectors by Plancherel, with the same uniform spectral density. Center the alternating gate at its midpoint. Evenness of N gives
$$
 A_N(v+N/2)=1_{|v|<N/2}\frac1N\sum_{j=0}^{N-1}e^{-2\pi i(1+j/N)v}.
$$
For each fixed v the Riemann sum converges to F. A geometric sum and $|\sin(\pi v/N)|\ge2|v|/N$ on the indicated interval bound the magnitude by $\min(1,1/(2|v|))$ with value one allowed at zero. The same bound applies to F. Squaring the difference gives an integrable majorant four times the square of that bound. Dominated convergence implies $\epsilon_N=\|f_N-A_N\|_2\to0$.

By the triangle inequality $|\langle A_N,f_N\rangle|\ge 1-\epsilon_N$. Orthogonality of the harmonics gives $|\langle B_N,A_N\rangle|=|\sum_j b_j(-1)^j|/N\le2/N$. Hence $|\langle B_N,f_N\rangle|\le2/N+\epsilon_N$. The absolute difference tends to one. No larger gap is possible for two numbers in $[0,1]$. The same prepared input is used at both settings for every N. The packet center follows the aperture midpoint and thus uses a timing reference.

**Fixed packet.** Let $s(w)=1$ on the lower half of the band and $-1$ on the upper half, and put $H(u)=\int_1^2 s(w)e^{-2\pi iwu}\,dw$. It has unit norm and the same energy density as F. For every fixed $u>0$, $B_N(u)\to H(u)$ by Riemann sums. The alternating gate tends to zero there by the centered bound. Both vanish on the negative half-line. Both magnitudes are at most one, so on any compact interval dominated convergence gives convergence of the overlaps with H. Beyond $u=R>0$ the omitted inner products are at most $\|1_{u>R}H\|_2$ by Cauchy–Schwarz uniformly in N. This tends to zero as R grows. The real spectral amplitude makes $|H|^2$ even. Thus
$$
 \langle A_N,H\rangle\longrightarrow0,\qquad
 \langle B_N,H\rangle\longrightarrow\int_0^\infty |H(u)|^2\,du=\frac12 .
$$
The fixed-input gap tends to **one quarter**. This packet straddles the start of the window. Neither packet has compact time support. The sharp spectral edges give long time tails and no finite time variance is required by this test.

## Proposition E3 — PROVED

Partition the band into N disjoint cells of width $1/N$. For either packet f, put $\widehat h_j=\sqrt N\,1_{\mathrm{cell}\ j}\widehat f$. These modes are orthonormal since $|\widehat f|=1$ on the band. Randomizing the relative phases among cells gives the equal mixture of the $h_j$ with the same spectral density. For either unit gate
$$
 0\le \delta_g^{\rm mix}=\frac1N\sum_j|\langle g,h_j\rangle|^2\le\frac1N
$$
by Bessel's inequality. The absolute mixed gap is therefore at most $1/N$. This is a trace-one mixture at each N. It retains within-cell coherence and changes the time profile. It avoids treating a continuum energy-diagonal multiplication operator as a trace-one state.

## Timing rival — NO-GO E4

A unit limiting contrast does not establish joint information gain. For the moving packet, even the probability of being near the midpoint separates the gate profiles. Let $I_N=\{|u-N/2|<\sqrt N\}$. For $N\ge16$ this interval lies in the middle half of the aperture. There the two half-sums defining $B_N$ each have magnitude at most $1/(N|\sin(\pi u/N)|)$, so $\int_{I_N}|B_N|^2\le16N^{-3/2}$. The centered bound gives $\int_{I_N^c}|A_N|^2\le1/(2\sqrt N)$. The moving packet also concentrates on $I_N$ by translation and integrability.

Indeed a rival response using only intensities, $(\int |g(u)||f_N(u)|du)^2$, tends to one for A by the reverse triangle inequality for magnitudes and $L^2$ convergence. For B the integral tends to zero by splitting at $I_N$ and applying Cauchy–Schwarz on both parts. This is a classical rival statistic, without claiming a quantum instrument. The contrast alone cannot eliminate timing selectivity. This diagnostic was added after analyzing the centered gate.

## Scope

The signs, finite band and asymptotic comparison are controlled. The source-on law is conditional on ideal counting. No simultaneous energy–time POVM, experimental resolution, priority finding or gain beyond a matched time-only comparator follows. A stronger test needs matched temporal and spectral intensities, a feasible readout, and a task that separates phase information from one-dimensional marginals.
