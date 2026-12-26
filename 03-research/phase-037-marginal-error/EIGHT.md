# Eight aggregate events require a ninth report

## Record check

13 December 2026. This is the [post-inspection control](DESIGN.md). Reviewed the [phase brief](README.md), [US1](../phase-031-code-union/SEVEN.md), [QM1–4](../phase-032-three-packets/MARGINALS.md), [QN1](../phase-032-three-packets/NINE.md), [ACS1 and ACS3](../phase-035-alphabet/SPECTRA.md) and [EY1–3](../phase-036-early-request/STABILITY.md). The numerical check specializes the earlier inverse argument to bin events. Searched [routes through 036-22](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/) and [sources](bibliography/) for rank obstructions, binned measurements, kernel witnesses and quantitative inversion. No priority claim.

## XME1 · CONDITIONAL · Eight-event test

At .08 retention, **any measurement with at most eight messages has worst marginal error greater than .00439** for this pair of finite partitions. The statement includes any stochastic encoder, any fixed calibration, singular grouped maps, separate rejection and normalized decoders allowed by the design. It also holds on the full continuous axes or any refinement of the test partitions by summing outcomes.

Use 16 equal energy bins from $u=.05$ to $2.05$, each of width $1/8$ in units of $E_0=h_{\rm Planck}/(100\,{\rm ps})$. Read each mask from left to right, taking the union of bins marked one.

    1100001111000011    0000111100001111
    0010100100110011    0110010110011001
    1001010101001011    0011010110101101

The masks approximate the signs of the six QM2 spectral functions at interval midpoints. For the other two events take the time intervals $[50,150)$ and $[-350,-250)$ ps. Each consists of twelve $T/12$ bins when $T=100$ ps, with edges on the stated grid. The unused bins and the exterior symbol remain counted. The masks and these two pulse windows were chosen after examining the response model. The proof uses their fixed boundaries only.

**Proof.** For any fixed calibrated measurement on the three-dimensional span with at most eight messages there exists a nonzero Hermitian kernel element H by real dimension nine. Its trace vanishes because the measurement is normalized. Scale $\|H\|_1=1$. The states $2H_+$ and $2H_-$ have identical report laws, so every decoder for that calibration gives the same output law on both states. On each event j the target probabilities differ by $2(.08)\mathrm{tr}(HA_j)$, with $A_j$ the ideal event effect. If the worst marginal TV error is e, the triangle inequality implies
$$
 .08 \max_j |\mathrm{tr}(HA_j)|\le e .
$$
This removes the known mixed component and costs no extra factor of two.

Write $H=S D(v) S^\dagger$ in QN1, with the eight real entries of v ordered $(b_T,r_T,t_T,b_X,r_X,t_X,r,t)$. By US1 the Gram spectrum lies in $[.995,1.005]$. Consequently $\|v\|_\infty\le \|D(v)\|_{\rm op}\le \|H\|_{\rm op}/.995<1$ since each sign of H has trace mass $1/2$. Let R be the eight rows satisfying $(Rv)_j=\mathrm{tr}(HA_j)$, and B the rounded matrix in the [receipt](experiments/eight.txt). The entry errors below give
$$
 \|Bv\|_\infty\le e/.08+8\cdot10^{-9}.
$$

On any traceless Hermitian three-by-three matrix the trace norm is at most $\sqrt{8/3}$ times the Frobenius norm. Indeed one sign has at most one nonzero eigenvalue, and the sum of squares of the other two is at least half its square. Thus for any vector z and the six off-diagonal coordinates c of z,
$$
 \|S D(z)S^\dagger\|_1^2\le
 \tfrac83 (1.005)^2
 \left[(|b_T+b_X|+.01\|c\|_1)^2+b_T^2+b_X^2+2\|c\|_2^2\right].
$$
The .01 covers the trace correction by US1. The [script](checks/eight.py) verifies all 64 inverse identities for B and evaluates the right side for $z=B^{-1}\sigma$ on all 256 sign vectors. All results are below 332. Every vector in the unit cube is a convex combination of those signs, so by linearity and norm convexity
$$
 1=\|H\|_1\le\sqrt{332}\|Bv\|_\infty,\qquad
 e\ge .08(1/\sqrt{332}-8\cdot10^{-9})>.00439 .
$$
This lower bound survives taking infima and is independent of the calibration radius. The state pair may depend on the measurement.

## XME2 · NUMERICAL · Computing the event rows

From the phase directory run `python3 -I -S -B -W error checks/eight.py`. The script checks the digest of the previous `spectra.py` and uses its reviewed routines. The local script and its dependencies were reviewed. The standard-library run took about seven seconds.

For energy use $f=\cos(\pi(u-1.05)/2)$ and the six-vector $L$ of QM2, pairing $2\cos\theta,-2\sin\theta$ for $\theta=2\pi u,-32\sqrt u,-32\sqrt u-2\pi u$. Integrate the six-vector $f^2 L$ and the mass $f^2$ on each selected union. Subtract the mass times $\mu=\int f^2 L$ to correct the trace. Both population coefficients are zero.

Use the ACS1 degree-32 panel rule on u with 256 panels of length $1/128$, exactly 16 per energy bin. Split the combined weight at a panel boundary equally between its two endpoints by symmetry. All analytic integrands have modulus below 1000 on disks of radius .04 about real band points. Indeed $|\sqrt z-\sqrt u|\le .04/(\sqrt{.05}+\sqrt{.01})$, so the phase imaginary parts have modulus below $4+.08\pi$, and the cosine envelope has modulus below 1.01. The integrated nodal-product bound of ACS1 is
$$
 2\cdot1000\frac{32!}{32^{33}}\left(\frac1{128(.04)}\right)^{33}
 <4.5\cdot10^{-35}.
$$
The calculation uses $10^{-60}$ units. With arguments below 60 in magnitude the ACS3 node bounds allow $10^5$ units per phasor. The absolute weight sum below $10^7$, fewer than 8500 weight truncations of at most one unit each and exact integer products leave the total arithmetic error below $10^{-43}$ per integral.

For time use ACS1 blocks $k=2,-6$ in $s=\pi(k+x)$ with $x\in[-1,1]$. The omitted Fourier factor and the change of variable give $ds/(2\pi)=dx/2$. Form the nine real quadratic polynomials of the Fourier amplitude triple as in ACS1. Integrate exactly by discarding odd powers of x and dividing each even coefficient of degree i by $i+1$. Denote the first three results by $a,b,c$. Take $b-a,c-a$ as population coefficients and subtract $a\mu$ from the other six. ACS3 bounds amplitude errors below $1.6\cdot10^{-19}$ per component and the true row norm by $\sqrt6$. Thus each integrated quadratic entry errs by less than $10^{-15}$. With ideal event masses at most one and $|\mu_i|<.01$, the trace corrections and subtractions on both axes leave errors below $10^{-13}$. Rounding to the nearest $10^{-9}$ therefore gives entry errors below $10^{-9}$. The inverse and all squared-norm comparisons thereafter use exact rationals.
