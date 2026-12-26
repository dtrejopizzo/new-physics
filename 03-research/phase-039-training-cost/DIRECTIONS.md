# Uniform calibration by integrating the error over pure inputs

## Record check

13 December 2026. Compared the [design](DESIGN.md), [state interpolation](LEARNING.md), [earlier concentration bounds](CONCENTRATION.md), [envelopes and tails](../phase-038-common-accuracy/CERTIFICATE.md), [raw signal laws](../phase-032-three-packets/MARGINALS.md), [context](../../01-context/), [routes through 039-41](../../05-meta-and-planning/ROUTES-INDEX.md) and [probability references](bibliography/). Searched for Haar averages, finite directional moments, variance-optimal duals and uniform prediction over a Hermitian input family. Reopen 039-34 to 039-39 using different weights, individual inverse controls and a moment bound on the actual state supremum instead of the norm of the stacked probe errors. The physical learner remains FCL1. All numerical choices were selected after inspection. [angles.py](checks/angles.py) provides the finite checks in the [receipt](experiments/angles.txt).

## FCV1 · NUMERICAL · A separate allowance per inverse column

Use the same nine probes and nine messages, now with $m=590,000,000$ independent launches per probe. Apply FCL2 with state TV error $d=.00015$. In label order the printed upper spectral limits $v_j$ of the duals and chosen limits $\eta_j$ for row half-norms of L in FCU1 are
$$
 v=(8.10,8.78,8.84,8.16,8.30,8.33,8.75,8.92,2),\qquad
 10^6\eta_j=(9050,9670,9670,9400,9400,9400,9650,9670,9000)_j .
$$
Let $\eta=.00967$ be their maximum. Positive minors compare $\widehat B_j$ with $v_j P$ and every ordered difference with $12.82P$ where $P=\widehat G^{-1}$. JXA2 gives physical spectra in $[-6.71,v_j+.01]$ and diameter below 12.83. Bound each absolute trace norm by $t_j=\max(14.42,2(v_j+.01)-1)$ as in FCU1. Set
$$
 u_j=\eta_j-.0005 t_j-24(1.1\cdot10^{-9}),\qquad
 c_j^*=\frac{4(1.005)^2(\|\widehat B_j\|_F^2+10^{-6})-1}{3}
$$
with $c_j^*$ rounded up to hundredths. The latter bounds the squared SIC expansion norm by FCL1 and the Gram error. Apply the two-sided scalar bound of FCL2 to each dual and 255 subset classes. The total dual failure is at most $\sum_j510\exp(-2m u_j^2/c_j^*)$. For the state test $x=4md^2$ lies between 9 and 81, so $\sqrt{x/9}<3$ in the FCL2 bound. Since $3(12.83)\eta/(1-2\eta)+10^{-6}<.38$, the signed diameter remains below .624.

Use the [FCU2 energy interpolation](CONCENTRATION.md) with each row multiplier $\eta_j/(1-2\eta)$ rounded up to millionths. The largest is .009861, so the same .0001 allowance holds. The weighted order check passes at 10600000 and the total upper bound is 10615316 in units of $10^{-12}$. Charge .00001063. For time round JXA5 up to .000004331. For position keep the interior cost .000003663247. On the exterior, the JXA2 lower envelope uses $\widehat B_j+(11.12/3)P$ with $\widehat B_j\succeq-6.7P$. Thus the negative density is at most
$$
 .08(3\cdot6.7-11.12)(1+2\cdot10^{-11})\mu<.72\mu
$$
for the physical mixed law $\mu$. The ratio allowance follows by comparing the inverse Gram matrices with the JXA2 error, since $G\preceq1.005I$. At common zeros the inequality holds directly. The exterior cost is at most $.72(3.4\cdot10^{-6})$, making .00000612 sufficient for X.

## FCV2 · PROVED · Response-specific norms

For energy retain the full printed six-dimensional QM3 covariance C in the FCU4 construction, enlarged to $C+10^{-6}I$. The absolute row error below $10^{-7}$ plus six print errors below $10^{-10}$ each is covered by this operator allowance. For either Fourier axis put $D=\mathrm{diag}(.4,1.3,1.3)$. In FCU3 use $wD^{1/2}$ and $\widetilde B=D^{-1/2}BD^{-1/2}$. The numerator is unchanged while $wDw^\dagger$ is the denominator. Each native packet has norm one, so the integral of the denominator and the bounds on the two derivative integrals are still three. Hence the same midpoint bound applies in units of $\|\widetilde B\|_F^2$. The mixed tail multiplier increases by at most 1.3. With $\|\widetilde B\|_F=1$, the original coefficient norm is at most 1.3, and entry floors cost at most $9(1.3)^2/10^{21}$ per node. Weighting row amplitudes and errors costs at most $\sqrt{1.3}$ in norm. The $10^{-10}$ FCU4 arithmetic allowance covers these changes. The verified total additions are .0026 and .0072. Their coordinate multipliers are $1/D_{ii}^2$ on a diagonal and $2/(D_{ii}D_{jj})$ on each real or imaginary off-diagonal.

Round and enlarge each label Gram as in FCU4. Write it as $H=FF^t$, where row $f_l^t$ has norm below .5. Keep the FCU5 covariance majorant $V_i=F^t V^t D_p V F$ at each known probe i, with the corresponding V and probability envelope. The transfer error is below $10^{-11}$. These are choices in a proof of risk. The decoder still uses the unweighted target laws.

## FCV3 · PROVED · Relate the maximum after learning to a pure-state average

For one axis let $X_{ia}$ be the feature of the observed word in draw a of block i minus the true block mean. All are independent and have norm below one. Use the SIC coefficients $c_i(\rho)$ in FCL1 and let
$$
 Y(\rho)=\sum_i c_i(\rho)\sum_{a=1}^m X_{ia}/\sqrt m,\qquad
 B=\sup_\rho\|Y(\rho)\|.
$$
The nominal random feature error in FCU1 has norm $\|Y(\rho)\|/\sqrt m$. Pure states satisfy $\sum_i c_i^2=1$. Under unitarily uniform pure input each $\mathbb E_\rho c_i^2=1/9$ by equal rank and invariance.

First fix the training data. The maximum is attained at a pure state by compactness and convexity. For $B>0$ project $Y/B$ onto the maximizing unit output direction. The resulting real linear functional of a Hermitian input is expectation of a Hermitian matrix with spectrum $1,\lambda_2,\lambda_3$ inside $[-1,1]$, since the absolute value is bounded by one and the maximum is one. In this eigenbasis the squared moduli of a uniform complex direction are uniform on the simplex. One derivation normalizes three independent complex standard Gaussians. Their squared magnitudes are independent exponentials, and the joint density in total mass s and proportions is proportional to $s^2e^{-s}$. See also [Życzkowski and Sommers](../../00-references/training-cost/quant-ph-0012101v3.pdf), Appendix (A5).

The sum t of the last two proportions has density $2t$ on $[0,1]$, with equal conditional means for the last two coordinates. Jensen for the even power $2k$, $k=10$, gives
$$
 \mathbb E_\rho\|Y(\rho)\|^{2k}\ge B^{2k} J((\lambda_2+\lambda_3)/2),\qquad
 J(b)=2\int_0^1 t(1-t+bt)^{2k}\,dt.
$$
The tangent of the convex polynomial J at $-.723$ is above .0015 at both endpoints of $[-1,1]$ by the rational binomial check. Thus the integral bounds $.0015 B^{20}$ from below, also for $B=0$. This direction average is performed after fixing each sample. The performance criterion still controls the worst state selected after calibration.

## FCV4 · PROVED · An even-moment bound with finite block size

For fixed pure input and an independent standard real Gaussian g in dimension nine, consider the scalar summands of $g^tY$. Each has mean zero and modulus at most $b=\|g\|/\sqrt m$. The variance sum is bounded by $v=\sum_i c_i^2 g^t V_i g$. For a summand of variance a the absolute rth moment for $r\ge2$ is at most $ab^{r-2}$. Its moment generating series is therefore dominated coefficientwise in absolute value by
$$
 1+a\sum_{r\ge2} b^{r-2}t^r/r!.
$$
Multiply using independence, majorize each series by the exponential of its nonconstant part and extract degree $2k$. This bounds the scalar moment divided by $(2k)!$ by
$$
 \sum_{j=1}^k \frac{v^j b^{2(k-j)}}{j!}\,a_{kj},\qquad
 a_{kj}=[t^{2k}]\,(e^t-1-t)^j .
$$
Averaging $v^j$ over pure states costs at most $\frac19\sum_i(g^tV_i g)^j$ by Jensen with weights $c_i^2$. Let $M_j=\frac19\sum_i\mathbb E_g(g^tV_i g)^j$. The additional radial power $\|g\|^{2(k-j)}$ multiplies these degree-$2j$ Gaussian expectations by $\prod_{h=j}^{k-1}(9+2h)$. Indeed radius and direction are independent and integration by parts on the radial density proportional to $r^8 e^{-r^2/2}$ gives successive moment ratios $9+2h$. Conversely $\mathbb E_g(g^tY)^{2k}=(2k)!\|Y\|^{2k}/(2^k k!)$ by the scalar Gaussian moments. Using FCV3 and Markov gives
$$
 \Pr\{B\ge\sqrt m R\}
 \le\frac{2^k k!}{.0015(mR^2)^k}
 \sum_{j=1}^k\frac{a_{kj} M_j}{m^{k-j}j!}
 \prod_{h=j}^{k-1}(9+2h).
$$
This retains the finite-sample terms $j<k$. No Gaussian assumption on detector counts enters.

For each i, the series of $\det(I-2tV_i)^{-1/2}$ near zero has coefficients $s_j=\mathbb E_g(g^tV_i g)^j/j!$ by diagonalization and one-dimensional Gaussian integration. Taking a logarithmic derivative gives
$$
 s_0=1,\qquad j s_j=\sum_{\ell=1}^j 2^{\ell-1}\mathrm{tr}(V_i^\ell)s_{j-\ell}.
$$
By cyclicity the traces are those of powers of the rational matrix $D_p V H V^t$. This avoids the need to compute F with floating-point arithmetic.

## FCV5 · NUMERICAL · Joint coverage

| Axis | $10^6R$ | Clipping ceiling | $10^9$ failure ceiling | $10^{12}$ TV ceiling |
|---|---:|---:|---:|---:|
| E or P | 37.5 | .00001063 | 29940789 | 49940235 |
| T | 43.8 | .000004331 | 3269167 | 49941235 |
| X | 42 | .00000612 | 7818044 | 49930235 |

Add each clipping charge, $R$, $2d\eta(.624)$ and $10^{-11}$ by FCU1. The two FCL2 terms are below .000245967 and .004922213. The five ceilings sum to .046196180. Each term was rounded up. No independence between the five events is assumed.

**CONDITIONAL FCV6.** On the same stationary measurement ball and with the same learner, **5,310,000,000** trusted incident launches suffice with confidence above .953803 for strict worst marginal TV below .00005. Under the [trial accounting](TRIAL.md), this costs as many reference attempts. At an assumed rate of ten million independent pairs per second the duration is 531 seconds or 8 minutes 51 seconds, excluding setup, validation, reset overhead and computation. The 81 unsigned 32-bit counters still suffice. This is a conditional guarantee on a specified experiment. It gives no optimality assertion, hardware timing measurement or position–momentum sharp measurement.
