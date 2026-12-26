# From aperture vectors to counted incident electrons

## Record check

12 December 2026. Read the [brief](../../01-context/RESEARCH-BRIEF.md), [routes through 020-16](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md), [MA2](../phase-020-fixed-marginals/APERTURE.md), [finite tests](TRANSFER.md), [obstruction](OBSTRUCTION.md) and [priority search](bibliography/PRIORITY.md). This quantifies the dense-range argument in 020-14. Local and external searches included positive bandwidth, finite Fourier restriction, Legendre moments, yield, leakage and superoscillation. **CITED.** [Karmakar and Jordan, preprint v1, pp. 2–3](../../00-references/finite-probes/2306.03963v1.pdf) use spectral moments and Legendre expansions for band-limited approximation. No priority claim for this method. The endpoint correction, trial degrees, grouping and tolerances below were selected after inspection.

## FN1 · PROVED · Positive-band preparation with a finite second moment

Take $s=t/T$, $\gamma=21/20$ and
$$
 (K a)(s)=\int_{-1}^1 a(q)e^{-2\pi i(q+\gamma)s}\,dq,\qquad |s|<1/2 .
$$
A unit spectrum gives time amplitude $T^{-1/2}$ times the same integral on the full line. At 100 ps the frequencies are between 0.5 and 20.5 GHz above the edge. Let $L_\ell$ be Legendre polynomials with $L_\ell(1)=1$, $w_\ell=(2\ell+1)/2$. For integer j and $n\ge1$, set $P_j=\sum_{\ell=0}^{2n+1} c_{\ell j} L_\ell$ with
$$
 c_{\ell j}=\begin{cases}
 w_\ell L_\ell(j)& \ell\le n,\\
 -w_\ell\,\dfrac{\sum_{a\le n,\ a\equiv\ell\ (2)} w_a L_a(j)}
 {\sum_{n<a\le 2n+1,\ a\equiv\ell\ (2)}w_a}&\ell>n.
 \end{cases}
$$
Each parity sum vanishes, so both traces vanish and extension by zero is in $H^1(\mathbb R)$. A bare spectral cutoff of the uncorrected kernel generally has a jump, giving infinite temporal second moment. Orthogonality with $\int L_\ell^2=1/w_\ell$ gives $\int P_j p=p(j)$ on all polynomials of degree at most n, including extrapolation outside the band. Independently, integrating the Rodrigues derivative of $(q^2-1)^\ell/(2^\ell\ell!)$ by parts $\ell$ times gives zero moment at $q^k$ if $k<\ell$ or the parity differs. Otherwise the remaining beta integral gives $2 k!/[(k-\ell)!!(k+\ell+1)!!]$.

Taylor expansion through n of the demodulated exponential with the integral remainder on the imaginary axis, $|2\pi s|\le\pi$ and Cauchy–Schwarz give
$$
 \|KP_j-u_j\|\le
 \delta_{nj}=\frac{\sqrt2\|P_j\|\pi^{n+1}+(\pi|j|)^{n+1}}{(n+1)!}.
$$
The Legendre three-term recurrence gives $|L_\ell(j)|\le(2|j|+1)^\ell$ by induction. Thus $\|P_j\|^2=\sum c_{\ell j}^2/w_\ell$ grows at most exponentially times a polynomial for each fixed j. The factorial drives the error to zero. The required source norm can be very large.

Integration by parts against $L_i$ for $i<\ell$ gives $\int L_i L'_\ell=1-(-1)^{i+\ell}$. Consequently
$$
 \|P_j'\|^2=\sum_{i=0}^{2n}2(2i+1)
 \left(\sum_{\ell>i,\ \ell-i\ {\rm odd}}c_{\ell j}\right)^2,\quad
 t_{\rm rms}=\frac{T\|P_j'\|}{2\pi\|P_j\|}.
$$
The second identity uses full-line Plancherel for the normalized source and is about time zero. The packets extend outside the aperture.

## FN2 · NUMERICAL · Eleven settings

For $n=28$, [exact rational checks and directed bounds](checks/probes.py) give the following [receipt](experiments/probes.txt). The norm is before source normalization. Success is $\eta\|KP_j\|^2/\|P_j\|^2$ with $\eta=4/5$ and includes all aperture loss.

| j | Squared norm, rounded | Error upper bound | RMS upper bound | Success, rounded |
|---|---:|---:|---:|---:|
| 0 | 9.399200 | $0.130\,10^{-15}$ | 420.215 ps | 0.08511363 |
| −1 or 1 | 561.334127 | $1.033\,10^{-15}$ | 6702.501 ps | 0.00142518 |

Use three spectra $P_{-1},P_0,P_1$. For each row $m=-1,0$ also use
$$
 P_m+P_{m+1},\quad P_m+iP_{m+1},\quad
 A_i-\sum_{k=m}^{m+1}r_{k,i}P_k\quad(i=1,3).
$$
Here $A_i(q)=\cos(\pi i q/2)$ in the band and $r_{k,i}=\langle u_k,KA_i\rangle$ is real. Each spectrum a is prepared as $a/\|a\|$. For the residuals, [JT4](../phase-012-joint-register/experiments/target.txt) gives side magnitudes between 0.184 and 0.268 for the first rail and 0.267 and 0.268 for the second, with center magnitudes below 0.949 and 0.059 respectively. The triangle and reverse triangle inequalities give $0.4<\|a\|<28$ for all eleven settings. In particular the first residual exceeds $0.184(23.69)-0.949(3.07)-1>0.4$. For $\delta=2\,10^{-15}$ the errors of the individual modes and residuals are below $\delta$ by the table and these overlap bounds. The polarizations have error below $2\delta$.

For a bounded real statistic in FT1, assign zero to every failure and multiply by $\|a\|^2/\eta$. Its expectation equals the aperture quadratic form at $Ka$. The operator norm is at most one before rescaling on the aperture. The difference from its value at the desired vector for the same measurement is at most $4\delta(\sqrt 2+\delta)<1.2\,10^{-14}$. In particular the approximation error is uniform over all competing normalized POVMs.

The first trials at degrees 93, 129, 165 for j of 2, 3, 4 failed the sufficient Taylor bound. Degrees 151, 201, 251 passed, with squared norm integer parts of 86, 153, 224 digits. These are costs of this construction only. In the numerical audit of FT4 the upper endpoint of the negative xz entry was corrected from the initially used lower endpoint to $-0.00008362350$. The revised lower bound is $2116.85311615$ rounded down. The decision is unchanged.

## FN3 · CONDITIONAL · A finite sampling protocol

Assume independent trials of one stationary extension, normalized preparations as specified, and the following uniform bounds on systematic errors including preparation, readout and reference calculation. For the 40 or fewer real FT1 statistics on the three modes and four polarization settings assume absolute bias at most $5\,10^{-12}$ in rescaled units in addition to FN2. Assume absolute sample values at most $b=28^2/\eta=980$ and variance at most $\nu=2.01 b$. In the ideal case the second moment is bounded by $b\|Ka\|^2$ using the success probability, which suffices by FN2. The variance condition is separate in the presence of error.

Use $M=6\,10^{26}$ incidents for **each** of the seven settings. Accept these tests if the sample means differ from the ideal reference R on the desired aperture vectors by at most $2\,10^{-11}$. With $a_*=10^{-11}$ the probability of any deviation from an actual expectation exceeding $a_*$ is bounded by
$$
 80\exp\left(\frac{-M a_*^2}{2(\nu+2 b a_*/3)}\right)<0.000019445.
$$
Indeed for a centered sample bounded by $2b$, bound absolute moments of order $k\ge2$ by $\nu(2b)^{k-2}$ and use $k!\ge2\cdot3^{k-2}$. The exponential moment is at most $\exp[\nu x^2/(2(1-2bx/3))]$ for $0<x<3/(2b)$. Apply the exponential Markov bound at $x=a_*/(\nu+2ba_*/3)$ to either sign and sum over tests. On the good event R passes and passage implies FT1 with $e_0=5\,10^{-11}$.

For the three mode leakage tests reuse the first $N=4\,10^{24}$ trials per mode. Use N per residual on the four remaining inputs. Require zero events in each specified wrong set, with absolute systematic error at most $10^{-29}$ in **raw incident probability**. A null is recorded as a non-event. Under R the event probability is at most $\eta\delta^2/0.4^2+10^{-29}=3\,10^{-29}$ per trial. Under any extension, if a true raw probability before bias is at least $10^{-23}$, observing zero events on that test has probability at most $\exp[-N(10^{-23}-10^{-29})]$. Otherwise the square root of the desired aperture mass is at most
$$
 \sqrt{980\cdot10^{-23}}+\delta<10^{-10}
$$
by the triangle inequality after applying the positive square root of the event effect. The trial cutoff $2\,10^{-23}$ would fail this bound. Summing the errors over tests gives false rejection below 0.000860 for R and false acceptance below 0.000019445 for a reduction of at least one percent by FT4. No independence across statistics of the same incident is required. The [receipt](experiments/probes.txt) bounds exponentials by reciprocals of positive Taylor sums.

This costs $7M+4N=4.216\,10^{27}$ incident electrons. Even one incident every 100 ps in series would take more than 13.35 billion Julian years, ignoring packet separation. This is an impractical sufficient certificate. Neither the duration nor the specified systematic precision is a necessary detector requirement. [FW1–FW3](PARENT.md) test a separate implementation assumption.

For FT5 take finitely many rows first, then increase n until the synthesis errors are small against the chosen positive tolerances. All desired residuals are nonzero because a restricted continuous-band profile cannot equal a finite trigonometric polynomial on an interval by analytic continuation and full-line square integrability. Each known source normalization is finite and positive for sufficiently accurate synthesis. If norms grow, leakage thresholds on raw probabilities should scale with the inverse squared norm. For ideal sampling one can instead estimate **every** rescaled mean, including leakage, to an absolute error below a quarter of its allowed tolerance. Choose synthesis errors below the same fraction, and accept discrepancies at most half the tolerance. The bounded-sample argument with the actual largest squared norm divided by efficiency and its square as variance bound gives finite incident cost at each positive target and confidence level. No positive fixed systematic floor is covered in that limit.
