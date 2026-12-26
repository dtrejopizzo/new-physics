# A continuum certificate for the 25 direction tests

## Record check

13 December 2026. See the [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 034-26, in particular 033-7–11, 034-4–5 and 034-25, [QM1](../phase-032-three-packets/MARGINALS.md), [SD3](../phase-033-single-shot/DUAL.md), [ST0–3](../phase-033-single-shot/TAILS.md), [SVC1](../phase-033-single-shot/CERTIFICATE.md) and [ROA2–3](../phase-034-full-record/ORDER.md). Searches in the record and context included Fourier tails, endpoint expansion, shared zeros, compactification, positivity and normalized directions. Here several signed operators must pass simultaneously, with the same Fourier evaluations. ST3 identifies a limit circle but a finite cutoff plus that circle alone need not control intermediate maxima.

**CITED.** Use the [vertical contour sources in ST0](../phase-033-single-shot/TAILS.md) and the [phase review](bibliography/). The additional web search “Cooley Tukey 1965 algorithm machine calculation complex Fourier series radix two equations discrete Fourier transform” led to [Cooley and Tukey, Math. Comp. 19 (1965), 297–301](https://www.ece.ucdavis.edu/~bbaas/281/papers/CooleyTukey.1965.pdf), checked at pp. 297–298, (1)–(5) for the transform and its factorization. Below we use the opposite sign and give the recursion. These are established computational methods. No priority claim or hardware proposal.

**Selection limits.** Exploratory binary64 integration used 256 panels of eight-point Gauss quadrature, 4097 spectral nodes uniform in u, Fourier steps of $1/32$ on $[-320,320]$, the odd half-multiples of $\pi$ in that interval for time and 2048 phases per limit circle. A trial nine-message table exposed two problems. The cosine zeros shared by the first two amplitudes require much closer inspection than this grid. Also a larger cost occurred near $s=-536$ than at the window edge on one row. Further screens used tangent-spaced points around $7\pi/2$ through $19\pi/2$ and 128 phases at twenty inverse-frequency scales on both temporal tails. The proof below reuses no sampled directions. Threshold, windows and precision were chosen after inspection.

## Inputs and test

Use the [program](checks/spectra.py) and [receipt](experiments/spectra.txt). From this folder run `python3 -I -S -B checks/spectra.py` (Python 3.9.6, standard library, deterministic integers and rational numbers). TABLE contains 25 candidate coefficient matrices B, one per listed zero-based pair. After the two indices the columns are the three real diagonals and real then imaginary parts of lower entries 10, 20, 21. All 12-place decimals are exact inputs to this subtest. Correctness of their synthesis, normalization of a sampler and calibration transfer require separate checks.

Use the Gram matrix G with unit diagonal, $G_{01}=0$ and
$$
 G_{02}=-.00350208656277+.00153567149660i,\qquad
 G_{12}=-.00076240288296+.00056536657288i .
$$
For each B the test matrix and its intended inequality are
$$
 H=3B+9.99G^{-1},\qquad wHw^\dagger>0. \tag{1}
$$
For the spectral laws use $w=(1,e^{2\pi i u},e^{-32i\sqrt u})$, stripping the scalar envelope and Jacobian. For the conjugate laws use the actual amplitude row of ST1–3 throughout, omitting $1/\sqrt{2\pi}$. In the notation of that memo
$$
 w(s)=\int_l^h F(y)e^{i\epsilon sy}dy,\qquad F=A p,\quad p=(1,e^{2\pi i u},e^{-32i\sqrt u}).
$$
For time $y=u$, $[l,h]=[.05,2.05]$, $\epsilon=-1$, $A=\cos(\pi(u-1.05)/2)$. For position $y=\sqrt u$, use the square roots of those endpoints, $\epsilon=1$ and multiply the same cosine by $\sqrt{2y}$.

## ACS1 · NUMERICAL · Compact intervals

All 25 tests pass on the entire spectral support and the finite Fourier windows defined below.

**Spectral polynomial.** Divide the interval of $\sqrt u$ into 24 equal cells. Use degree 32 Taylor polynomials of the three exponentials in the local parameter $t\in[-1,1]$. For a phase series $\sum x_j t^j$, its exponential with factor i has coefficients $p_0=e^{ix_0}$, $np_n=i\sum_{j=1}^n jx_j p_{n-j}$. Each half-width is below .026. In a disk of radius .8 in $\sqrt u$ about the center, both exponentials have modulus below $10^{12}$ by direct bounds on their imaginary phases. The Taylor tail is below $10^{12}(.026/.8)^{33}/(1-.026/.8)<10^{-36}$.

**Fourier polynomial.** Set $D=h-l$, $\xi=(y-l)/D-1/2$, $s=2\pi(k+t)/D$. Use all even k from $-246$ to 246 for time and from $-50$ to 50 for position. Each $|t|\le1$ gives a whole block. These windows cover at least $|s|\le768$ and $|s|\le250$ respectively. Remove the common midpoint phase and integrate
$$
 F(y)e^{i\epsilon 2\pi k\xi}
 \sum_{m=0}^{32}(i\epsilon 2\pi\xi)^m t^m/m!.
$$
On the real parameter interval the integral Taylor remainder per component is bounded by $\sqrt2\pi^{33}/33!<4.2\cdot10^{-21}$ by Cauchy–Schwarz, normalization and support width at most two.

Each coefficient uses integrated degree 32 interpolation at equally spaced nodes on each of 256 panels in time or 128 in position, in the respective native spectral variable. As in SVC1 each nodal product is at most $32!(D/(32N_p))^{33}$ for $N_p$ panels. Project the complex interpolation error onto its own phase and use the scalar derivative bound. With analytic disk radius R, Cauchy's estimate gives integrated error at most
$$
 2\cdot10^{17}\frac{32!}{32^{33}}\left(\frac{D}{N_pR}\right)^{33}<4.5\cdot10^{-21}.
$$
For time $R=.04$. The center frequency is below 773 in modulus. On the disk about a real y, $|\sqrt z-\sqrt y|\le .04/(\sqrt{.05}+\sqrt{.01})$, so the additional phase contributes less than $e^4$. The envelope is below 1.01 and each power coefficient is bounded by $\exp(\pi+2\pi R/D)$. Their product with $e^{773R}$ is below $10^{17}$. For position $R=.11$, center frequency below 261, $1.20<D<1.21$, $|\Im(z^2)|<.34$. The envelope is below 4, phase factors below $e^{3.52}$, and the same product bound holds.

For $N=32N_p$ the endpoint samples vanish. Use nodes $0\le j<N$, omitting the last endpoint, with internal panel boundary weights added. Even k makes the center factor exactly $e^{2\pi i\epsilon kj/N}$. The negative-sign discrete Fourier transform at index $-\epsilon k\bmod N$ therefore sums each weighted coefficient. The code inserts $i^m$ afterwards. Splitting even and odd input indices gives shorter transforms U,V and outputs $U_j\pm e^{-2\pi ij/N}V_j$ at $j,j+N/2$. Applying this recursively to the least significant bits gives the bit-reversed initial order and doubling stages in the code.

**Whole-block signs.** Form the scalar polynomial by convolution, pairing lower imaginary entries with minus twice the imaginary part of $\bar w_jw_k$ for $j<k$. The maximum degree is 64. Subtract $10^{-15}$ from the constant. A constant exceeding the sum of the absolute remaining coefficients proves strict positivity on the whole block. Otherwise recurse on $(t\pm1)/2$, multiplying by two to the polynomial degree for exact integer shifts. As in SVC1 the triangular sums implement the binomial coefficients. The checks used 971 spectral leaves, 5142 position leaves and 84224 time leaves, maximum depths 3, 4 and 11. No positivity decision depends on division by a small intensity.

## ACS2 · NUMERICAL · The two infinite tails

All 25 tests pass beyond the indicated cutoffs, including both signs. Write $S=|s|$, $S_0=768$ for time or 250 for position and $v=S_0/s$. Follow ST0–2 along vertical paths $y+i\operatorname{sign}(\epsilon s)t$ from either endpoint. Let $f_{y,j}$ be the Taylor coefficients in a real displacement at l and the **negatives** of the corresponding coefficients at h. Each series starts at order one. Then
$$
 -s^2 e^{-i\epsilon sl} w(s)
 = U_l(v)+e^{i\epsilon sD}U_h(v)+R_s,\qquad
 U_y(v)=\sum_{j=1}^{32}j! f_{y,j}(i\epsilon v/S_0)^{j-1}.
$$
Indeed the orientation sign at h is reversed. Insert the series in the vertical integrals and integrate each power against $e^{-St}$. The two sine expansions in the code have the same local sign after this reversal.

**Remainder.** On disks of radius r along either vertical path, every component of the analytic continuation has modulus at most $1000 e^{bt}$ with $(r,b)=(.049,74)$ for time or $(.15,40)$ for position. For time the square-root displacement from the point on the vertical line is bounded by $r/(\sqrt{.05}+\sqrt{.001})$. On the line itself the displacement from the real center is bounded by $t/(2\sqrt{.05})$. Add the cosine growth $\exp(\pi(t+r)/2)$ and compare also with the linear phase growth. For position the flux factor is at most $2e^t$, the cosine at most $e^{1.59\pi(t+r)}$, and the larger phase bound is $e^{32(t+r)}$. The same bounds ensure the horizontal contour vanishes. Cauchy's derivative estimate along the integration segment gives pointwise Taylor remainder at most $1000 e^{bt}(t/r)^{33}$. After scaling, each component at **one** endpoint costs at most
$$
 \frac{1000 S^2\,33!}{r^{33}(S-b)^{34}}<9.4\cdot10^{-8}
$$
by substitution at the lower cutoff and monotonicity.

**Phase elimination.** Treat the relative phase z as arbitrary on the unit circle. Put $q(u)=uHu^\dagger$, $A=q(U_l)+q(U_h)$,
$$
 B_1=q(U_l+U_h)-A,\qquad B_2=q(U_l+iU_h)-A .
$$
Over all z the minimum is $A-\sqrt{B_1^2+B_2^2}$. For $|v|\le1$ check positivity of $A-.001$ and $(A-.001)^2-B_1^2-B_2^2$ by the same integer sign test. This took 54 and 56 leaves for time and position, both to depth two. Thus no assumption about independence of actual frequency and phase is needed.

## ACS3 · NUMERICAL · Error budget and consequence

One fixed-point unit is $10^{-60}$. The following bounds include preparation of the coefficient polynomials. Convolutions, shifts, square tests and subtractions of safety margins use exact integers thereafter.

- The alternating Machin sums through degree 103 and floor give $\pi$ to two units. The reduced phasor uses degree 96 Horner evaluation on $[-3.15,3.15]$. Taylor error is below one unit and the two component floors per stage cost below $2e^{3.15}$ units in total. Real endpoint and grid node errors are below four units. Squaring, square roots, phase reduction and real arguments below 60 cost fewer than $10^5$ units per starting phasor including evaluation.
- Integrated cardinal weights are computed rationally with absolute sum below $10^7$ per unit interval as checked. A single node weight, including width rounding, therefore errs by below $10^8$ units. Each real power recurrence has multipliers bounded by $3.15/m$. Since weighted amplitudes are below $4\cdot10^7$ before the powers, the $e^{3.15}$ propagation sum and 32 steps give errors below $10^{17}$ units per complex input to the transform. Butterfly values remain below $10^{10}$ by the absolute weight sum and exponential bound, so each stage adds below $10^{16}$ units beyond doubling its input errors. After at most 13 stages the error per coefficient is below $10^{22}$ units.
- For the endpoint series use displacement $t/100$ first. Square roots use the binomial recurrence of ratio $(3-2j)/(200 j y)$ at order j, of modulus below .11. Phase coefficients and the spectral block phases each have sum of absolute **nonconstant** coefficients below one. For the spectral linear phase use $32(.026)<1$. For the endpoint square-root phase use the first derivative coefficient at most $.01/(2\sqrt{.05})$ and the geometric ratio .11 before multiplication by 32. Initial phase coefficient errors are below $10^6$ units. In the exponential recursion each $j/n\le1$, so the maximum previous error is carried with factor at most one. Since every true exponential coefficient has modulus below three, the 32 steps, floors and starting phasor error leave less than $10^{10}$ units per coefficient. The two convolutions for flux, sine and phase cost below $10^{15}$ units in total per coefficient by summing at most 33 products each of factors below four. Restoring the scale multiplies by $100^j j!/S_0^{j-1}<10^{26}$ through order 32. This leaves less than $10^{-16}$ absolute error per endpoint component even after summation.
- The test matrices use rational inversion and a final truncation of each real component of H below one unit. Each truncated matrix has Frobenius norm below 40 by direct check. For the interior Fourier rows the combined error per component is below $1.6\cdot10^{-19}$, including all 33 quadratures. The spectral error is smaller. With exact row norm at most $\sqrt6$, the quadratic error is below $10^{-15}$. In the tails the program bounds the scaled polynomial row norm by 20 from the absolute coefficient sums. The combined tail row error in Euclidean norm is below $3.3\cdot10^{-7}$. Thus the quadratic error is below $.001$ by $40(40+3.3\cdot10^{-7})\,3.3\cdot10^{-7}$ plus the negligible matrix truncation.

Consequently for each tabulated B, on both entire pairs of directions,
$$
 1-\frac{3wBw^\dagger}{wG^{-1}w^\dagger}<10.99 .
$$
A change of at most $10^{-10}$ in each of the two complex overlaps changes this cost by below $10^{-7}$. Indeed the Gram perturbation has norm at most $2\cdot10^{-10}$, both Gram spectra are between .995 and 1.005, and the resolvent identity controls the inverse. For unit w both denominators exceed .99 and $3\|B\|<51$ by the bound on H. In particular **11.05** is conservative even with that Gram allowance. This bound alone does not pay for a change in B, a nonzero calibration radius or an integrated row constraint.
