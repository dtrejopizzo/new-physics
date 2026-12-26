# Bounding inverse errors on traceless inputs and constructing finite tables

## Record check

13 December 2026. See the [decision](DESIGN.md), [register through 039-131](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [prior comparisons](bibliography/README.md), [signed decoder](SIGNED.md) and [controls](ENVELOPE.md). Reopen 039-125 and 039-127 through 039-131. The prospective comparison was the inverse correction on a traceless error and a finite approximation of the learned law. Preserve the full stationary drift ball, all states, late requests and reference costs. The parameters and grid sizes follow inspection. No inference of hardware performance or priority.

## FEH1 · PROVED · Measure the correction on the predicted input

Retain [FCL1](LEARNING.md) and [FDH1–3](SIGNED.md). On the same two empirical good events write $\xi=(M-\widehat M)(\rho)$, $U=A^{-1}$, $L=(\widehat M U)^t-I$ as in [FCU1](CONCENTRATION.md). Let D be the physical Hermitian operator with coordinates $U\xi$. It has trace zero because A is trace-completed and $\mathbf1^t\xi=0$. In particular
$$
 L^t\xi=(\widehat M-A)(D).
$$
On states the half one-norm of $\widehat M-A$ is at most $d+.000501$. Indeed the state-frequency event gives d. Common grouping of the raw perturbation costs at most .0005. For a state the absolute sum of the nine QN1 coordinates is below 10 by the Gram floor .995, so the JXA2 tabulation cost is below $10(1.1\cdot10^{-9})$. Applying the state bound to the positive and negative parts gives
$$
 \tfrac12\|L^t\xi\|_1\le(d+.000501)\|D\|_1
 \le(d+.000501)\sqrt{8/3}\,\|D\|_F .
$$
For the last inequality one sign has a single nonzero eigenvalue of magnitude h, and the opposite sign contributes at least $h^2/2$ in squared norm. This also covers D zero.

Let K be the real label Gram of the printed packet coefficients $\widehat B_j-P/3$ in the Frobenius inner product, where P is the inverse printed packet Gram. The common term cancels. As in FCU4,
$$
 \|D\|_F\le1.005\left(\sqrt{\xi^t K\xi}+3\cdot10^{-10}\|\xi\|_1\right).
$$
Since r has signed diameter below .624 and $L^t\xi$ has zero sum, at $d=.0002$ the correction costs at most
$$
 \tfrac12\|(r-r^0)^t\xi\|_1\le e\sqrt{\xi^t K\xi}+10^{-11},
 \qquad e=.000718.
$$
Here $\|\xi\|_1\le2d$, and the program checks the multiplier by squaring. This bound uses no independence between D and the fitted response.

## FEH2 · PROVED · Joint nominal and correction charges

On E and the shared Fourier test let H be the FDH3 Gram before the new charge, with the FCE5 common upper matrix used on T and X. Put $c=.015$ and
$$
 H'=(1+c)(H+e^2 K/c),\qquad \alpha'=(1+c)\alpha
$$
with $\alpha=2$ on E and 1 on both Fourier laws. By the ordinary squared sum inequality,
$$
 e\sqrt{\xi^t K\xi}+\sqrt{\xi^t H\xi+\alpha\Lambda^2/4}
 \le\sqrt{\xi^t H'\xi+\alpha'\Lambda^2/4}.
$$
Thus FEH1 and FDH3 give a TV bound of the right-hand side plus $\Lambda/2$ and $2\cdot10^{-11}$. Round and enlarge the new Gram as in FCU4. It is checked positive definite with diagonal below .25. The same new Fourier Gram suffices for both laws.

Use millionths of TV and reserve .075 for finite tables. In FDH3 take $D_0=50-.075-.01>49$ with no separate $2d\eta(.624)$ term. The .01 FCW2 charge includes both transfers above. For the unchanged clipping weights $\beta=.58,.52$ and respective maximal charges $x_*=11.6,5$ in FDH2, the verifier checks
$$
 (2\beta-1)49>(\beta^2+(\alpha'-1)/4)x_* .
$$
Consequently the same FDH3 scalar comparison applies. Use the updated residual matrices in [the receipt](experiments/trace.txt). Both are between $35I$ and $50I$, with the Fourier residual dominated by each separate one by explicit principal-minor tests. Hence the two new directional events together with the frequency events suffice for strict error below $.000049925$ on the ideal continuous decoder.

## FEH3 · PROVED · A fixed tilt for the most expensive dual guards

Take $m=332000000$, keeping the [FCW1](PAIRED.md) factors, $\lambda=.72$ and all FDH2 dual guards. Retain [FCE1](ENVELOPE.md) except when all three conditions
$$
 W\ge10,\qquad m u_j^2\ge16W,\qquad 5000u_j\le W
$$
hold. In that case for $u_j\le t\le\eta_j$ bound the one-sided probability by
$$
 \tfrac18\exp[-m u_j(2t-u_j)/(2W)] .
$$
Use $t=\eta_j-x$ for nonnegative shift x, and the value at $t=\eta_j$ otherwise. This is convex and increasing in the nonnegative shift. The code conservatively omits the eighth on the separately charged baseline, using the new linear exponent throughout this branch.

To verify the improvement use the fixed exponential tilt $z=u_j/W\le.0002$ in FCE1. Its log moment remains at most $mWz^2/2$. The tilted variance is at least $m(W-.26)e^{-15z}>.97mW$. Add an independent Gaussian of standard deviation 100. For frequencies $|r|\le.075$, every weight b satisfies $|br/2|\le.5625$, so the sinc factor is at least .947 by the cubic bound. The characteristic modulus is then at most $e^{-.86mWr^2/2}$. By the FCE1 Fourier integral the smoothed density is below $.431/\sqrt{mW}$, since the outer integral costs at most $e^{-28.125}/(750\pi)$ and $W<51$. Restricting the Gaussian to absolute value at most 250 retains over .98 by the same Gaussian tail estimate. The remaining tilted factor is therefore below
$$
 \frac{.431e^{500z}}{.98z\sqrt{mW}}<\frac18
$$
using $z\sqrt{mW}\ge4$ and $e^{.1}<1.106$. This proves the asserted guard and preserves the [shared deterministic perturbation argument](PAIRED.md).

## FEH4 · NUMERICAL · Signed moment and updated risk

Use [FDH4–5](SIGNED.md) with $k=9$, $a=.037$ and tangent at $b=-.335$. The smaller endpoint gives a Haar factor above .002309285 by binomial integration. The linear majorant of the coefficient norm uses
$$
 u=.94939,\quad z_0=\frac{a\,\mathrm{tr}T}{3u},
 \qquad z=z_0+\frac{50}{2u}[a^2K_0-z_0^2]_+,
$$
where $T=R^{-1}$ and $K_0$ denotes the upper sum of squared traces called K in FDH5. Indeed $u^2\ge1-8a/3$, and
$$
 (u\tau+z)^2\ge(1-8a/3)\tau^2+(2a/3)\tau\,\mathrm{tr}T+a^2K_0
$$
by $50\tau\ge1$ and $z^2\ge z_0^2$. With the same rounded offset, the checker verifies $u+50z+2\cdot10^{-9}<1$. Also $(1-3a\cdot50/35)^2>1/2$, so the first-power factor two still suffices. The FDH5 operator error for the signed pencil arguments stays below $3\cdot10^{-10}$ since $2\cdot10^{-11}+50a(2\cdot10^{-12})+3\sqrt2(5\cdot10^{-11})<3\cdot10^{-10}$. Use the same coefficient safety terms, exact integer powers and upward rounding.

Run `python3 -I -S -B -W error checks/trace.py` from the phase directory. The [verifier](checks/trace.py) uses the unchanged [grid helper](checks/gridcheck.c), FCE digests and FDH2 clipping procedure. The [receipt](experiments/trace.txt) gives the four ceilings 980432, 4074392, 16685133 and 26112821 in units of $10^{-9}$. These are for the state frequencies, dual guards, E and both Fourier laws together. They sum to .047852778. The finite-table estimates below are analytic and do not require constructing an array for every training record.

## FEH5 · PROVED · A rational table with continuous within-cell sampling

On successful training records write $p_\lambda=r_j-\lambda w$ for any one axis and word, $0\le\lambda\le.000030$, from [FDH1](SIGNED.md). Work with ordinary Lebesgue densities, absorbing the $1/(2\pi)$ on the Fourier axes. The construction below can be used after every nonsingular training record, even when the guarantee is unavailable. A fixed fallback is used if training is singular or the mass check fails.

First bound the unscaled packet coefficient operator norm in $p_\lambda$ by 1.1. The nominal inverse coefficient has bound $.08(8.93+11.5/3)/.995$ in packet coordinates by [FCU1](CONCENTRATION.md). The row absolute norm of $(I+L)^{-1}$ is at most $1/(1-2\eta)$, with $\eta=.00972$. The Fourier weight contributes at most $.000030(1.4)/3$ more. The spectral weight after removing the envelope uses $I/3$ in the three packet entries. The total is below 1.1 in either case.

Use the following intervals and equal meshes. Outside the indicated interval approximate the density by zero.

| Law | Coordinate and support | Number of cells |
|---|---|---:|
| E | $x=(\sqrt u-\sqrt{.05})/(\sqrt{2.05}-\sqrt{.05})$ in $[0,1]$ | $2^{20}$ |
| T | $s\in[-1024,1024]$ | $2^{25}$ |
| X | $s\in[-4096,4096]$ | $2^{27}$ |

The signed linear interpolant of exact endpoint values has the following errors in integrated absolute norm.

* On E use the weight $W(y)$ of FCE2 and the spectral phase row v of FCU2, $y=\sqrt u$. By $\|v\|=\sqrt3$, $\|v'\|<37$, $\|v''\|<1080$, and bounds 2.864, 15, 150 for W and its derivatives, the second derivative in x of the scaled density is below
$$
 1.21^3(1.1)\{2(2.864)(37^2+1080\sqrt3)+4(15)37\sqrt3+150(3)\}<60000 .
$$
The width is cubed since one factor is the density Jacobian. The integrated chord error is below $60000/(12\cdot 2^{40})$.
* On T and X translate the packet band to its midpoint as in FCU3. A common phase leaves the quadratic unchanged and each integrated squared row derivative through order two is at most three in the original Fourier measure by Parseval. The second derivative of $p_\lambda$ has integral of its absolute value at most $2(1.1)(3+\sqrt{3\cdot3})=13.2$. On a cell of length h the integral of the absolute linear interpolation error is at most $h^2/8$ times the integral of the absolute second derivative, by the zero-boundary second derivative kernel whose integral at local position t is $t(h-t)/2$. Here $h=2^{-14}$. The omitted tails cost at most $3(1.005)(1.1)$ times their mixed mass. By [JXA3](../phase-038-common-accuracy/CERTIFICATE.md) the mass is below $4\cdot10^{-9}$ on T and below $3.4\cdot10^{-6}(250/4096)^3$ on X using the same $22/|s|^2$ endpoint bound.

Round each nodal value of $r_j,w$ to a dyadic within $2^{-46}$, retaining nonnegative w. For any allowed $\lambda$ this costs below $8192(1.000030)2^{-46}$ in integral. The combined bound is below $2.1\cdot10^{-8}$, denoted by $\delta$. Taking positive parts is a pointwise contraction. Thus for the positive part $f_\lambda$ of the approximate signed interpolant, $\|f_\lambda-(p_\lambda)_+\|_1\le\delta$ simultaneously on the whole shift interval.

The nodal substitutions are effective. Invert the matrix of measured probabilities on the nine probe states by rational arithmetic, testing singularity exactly. The right sides for this system are the nine known probe target densities. They use the known packet functions, overlaps and nominal Gram orthogonalization, independently of the unknown apparatus. Certified intervals of arbitrary width result by elementary interval arithmetic, power series or Riemann bounds on the compact packet bands, whose real arguments avoid singular endpoints. For instance subdivide both bands until interval enclosures of the integrands times the cell widths sum to sufficiently narrow enclosures. The elementary factors have uniformly shrinking range bounds there for any fixed finite frequency. The nonzero Gram denominators are bounded away from zero. Refine through the rational inverse until widths are below $2^{-48}$, then round the midpoint to the nearest multiple of $2^{-46}$, projecting the w approximation onto the nonnegative half-line. No exact equality test on a Fourier value is needed.

Let $m_\lambda=\int f_\lambda$. At rational $\lambda$ the positive part on each cell is a nonnegative linear function on a rational subinterval, zero elsewhere, so its integral is rational. The function $m_\lambda$ is continuous and decreasing in the weak sense. On the good training event it has Lipschitz constant below two, since the interpolated weight has integral below two. For this last fact apply the same estimates to w alone, whose coefficient norm is at most $1.4/3$. The exact root of FDH1 guarantees some $m_\lambda$ within $\delta$ of one. If the two endpoint masses bracket one, take 18 bisections, retaining the bracket, and choose a final endpoint. Its mass is within $2(.000030)/2^{18}<10^{-9}$ of one. Otherwise take the closer endpoint. Reject this fitted table for a fixed fallback if $|m_\lambda-1|>\delta+10^{-9}$. This never occurs on the good event.

Normalize the accepted table by $m_\lambda$. At the chosen shift, the true unnormalized positive part has mass within $2\delta+10^{-9}$ of one. Its integrated absolute difference from the exact FDH1 density is precisely that discrepancy because the two shapes are pointwise ordered. Adding interpolation and normalization costs, and dividing by two, gives TV at most $2\delta+10^{-9}$.

Each nonnegative linear piece is a mixture of the two normalized triangular densities on its positive interval by its two endpoint heights. Omit pieces of zero area. There are at most $2^{28}$ components per conditional marginal table. Round cumulative mixture masses down to multiples of $2^{-60}$, including the final one unchanged. The induced TV error is below $2^{28-60}$ by differencing. Use 60 independent fair bits for the component. Within its rational interval use the smaller or larger of two fresh independent continuous uniforms, rescaled to the interval. This generates the decreasing or increasing triangle respectively. Use the prescribed coordinate conversions afterwards. The total additional TV is below $4.4\cdot10^{-8}$ per conditional marginal and hence on every state by convexity. Conditional independence for the pair needs only a second fresh draw. The finite tables and bit count concern the mixture choice. Continuous uniforms are still required. A finite output lattice alone has TV one from an absolutely continuous target. The procedure can involve very large arrays, and no practical latency or finite detector-resolution claim follows.

## FEH6 · CONDITIONAL · Budget and controls

Combining FEH1–5 gives strict worst marginal TV below .00005 with probability above .952147, since $.000049925+4.4\cdot10^{-8}<.00005$. Thus **2,988,000,000** incident calibration launches suffice. In the FCL1 group order the three settings in each group use 365200000, 265600000 and 365200000 launches per phase factor respectively. There are equally many reference attempts, and the training counts still fit 81 unsigned 32-bit counters. The post-training decoder tables are additional storage. An assumed ten million independent pairs per second would take 298.8 seconds for the launches alone. The exact continuous FDH1 rule can also be used with this schedule.

As a control, keep the FDH7 proof parameters including $d=.000194$ and change only the mean count from 360 to 332 million. Its combined Fourier term alone is then above $.027453278(360/332)^{10}>.05$ since every summand in FCW3 has at least the tenth inverse power and the determinant and Haar bounds stay fixed. Thus a count reduction does not follow just by keeping that proof. The control concerns a sufficient estimate and gives no failure guarantee for an actual learner.

After registration the first pilot with the correction Gram encountered the old upper residual guard $48I$. Raising the guard to $50I$ requires the changed signed moment checks in FEH4. A half-order ten screen at 330 million varied c from .012 to .032. Even the two directional terms around .016 consumed about .049 before dual charges. A pilot near three billion total with a smaller correction multiplier .00062 passed the numerical sum, but the diameter argument did not justify that multiplier. It is not used. Half-orders nine and ten with trial shifts from .031 to .045 suggested the order and tangent above. An early offset formula relying on $a^2K_0>z_0^2$ failed that test. The final majorant uses the positive part, valid for either ordering. A pilot at 330 million with a sharper exponential prefactor and .075 reserved for tables gave about .05084. All pilot screens are advisory. The checker includes the revised offset and baseline charges at the selected count. The exact minimum remains open.
