# A convex polynomial test for finite calibration error

## Record check

13 December 2026. [Design](DESIGN.md), [register through 039-152](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [comparison](bibliography/README.md). Searches of the register, context and phase for Haar, polynomial, positive part moment, stop loss, shifted moment, Pinelis and Bentkus, extended across project Markdown to convex polynomial, generalized Chebyshev, cumulant and polynomial majorant, locate the single powers of [FCV3–4](DIRECTIONS.md), [FCW3](PAIRED.md), [FDH4–5](SIGNED.md) and [FEH4](TRACE.md). The tangent there lower bounds a Haar integral by a linear function of a spectral parameter. Here the test of the random norm itself has alternating signs. This changes routes 039-128, 129, 145 and 147 because coefficientwise upper moment bounds alone cannot justify the subtraction. Keep both [FEH5 tables](TRACE.md) and all original quantifiers.

The [catalogue](../../00-references/training-cost/README.md) entries 3, 4, 17 and 19 cover the Hesse states, Gaussian auxiliary variable, simplex distribution and sphere moments. Web queries on 13 December 2026 included “polynomial probability inequality moments semidefinite Bertsimas Popescu optimal inequalities” and “site:arxiv.org cumulants method normal approximation Döring Eichelsbacher bound cumulants bounded random variables”. The [Bertsimas–Popescu journal abstract](https://doi.org/10.1137/S1052623401399903) concerns optimal probability bounds from moments. The [Döring–Jansen–Schubert survey abstract](https://arxiv.org/abs/2102.01459) concerns cumulant bounds for normal approximation. These are search leads only. The finite remainder below is derived explicitly. No asymptotic approximation is invoked. A dedicated comparison with higher convex orders, historical, citing and cited sources and specialist databases remains deferred. There is no priority or hardware claim.

## FFP1 · PROVED · A test with a monotone quotient

Use [FEH1–4](TRACE.md), [FCW3](PAIRED.md) and [FDH4–5](SIGNED.md) with the same $H',R$, signed shift $a=.037$, coefficient majorant $l$ and weights $w_i$. Set $r=m/10^{12}$. Failure of the directional test means $B_0\ge\sqrt r$ with $Z,B_0$ as in FDH4. For a real polynomial P and $s=0$ or 1 define f by
$$
 f'''(x)=x^s P(x)^2,\qquad f(0)=f'(0)=f''(0)=0 .
$$
On the positive half-line f is nonnegative, increasing and convex, and
$$
 f(x)/x^2=\int_0^1 (1-t) f''(tx)\,dt
$$
is increasing weakly. In particular $f(px)\le p^2 f(x)$ for $0\le p\le1$.

Fix the training outcomes. On failure, project onto the maximizing output direction as in FDH4. Monotonicity, $B_0^2/r\ge1$ and conditional Jensen for the convex function $y\mapsto f(y^2)$ give
$$
 \mathbb E_\sigma f(\|Z(\sigma-aI)\|^2/r)\ge
 J_f(b)=2\int_0^1 t f\big([1-a(1+2b)+(b-1)t]^2\big)dt .
$$
Here b lies in $[-1,1]$, and the pure state average is Haar. This lower bound is convex in b. The smaller endpoint of any supporting tangent suffices as denominator for a failure bound, provided it is positive. The numerator is the expectation of the left side over all training records.

For fixed $\sigma$ put $Y_*=Z(\sigma-aI)$, $D=R^{-1/2}\sigma R^{-1/2}$, and
$$
 C=\sum_i c_i(D-aR^{-1})^2 V_i/\gamma_i .
$$
This dominates the covariance of $Y_*$ by FCW3. Add an independent centered Gaussian with covariance equal to the difference, obtaining U. Jensen gives $\mathbb E f(\|Y_*\|^2/r)\le\mathbb E f(\|U\|^2/r)$. U need not be Gaussian. Only its covariance is matched. This step permits either sign in the polynomial without needing a lower bound on the unknown covariance.

Write g for a standard nine-dimensional real Gaussian and $v_i=g^tV_i g/\gamma_i$. A separate Gaussian of covariance C has squared norm distributed as $g^t Cg$. For $p=\sum_i w_i\in(0,1]$ Jensen with two independent indices of probabilities $w_i/p$ gives
$$
 f(g^t Cg/r)\le\sum_{i,h} w_iw_h f(l^2(v_i+v_h)/(2r)).
$$
Indeed the left argument is p times the mean argument on the right under those probabilities. The quotient property pays for the missing $p^2$. This step is applied before expansion into signed powers.

## FFP2 · PROVED · Absolute correction to the Gaussian part

Fix g. Each independent centered scalar training summand of $g^tY_*$ has absolute bound $B=l\|g\|/(.8\sqrt m)$ and variance $q\le B^2$. Write
$$
 A(t)=e^t-1-t,\qquad L(t)=-\log(1-A(t)).
$$
In formal series the absolute coefficients of its moment generating function minus one are bounded by $(q/B^2)A(Bt)$. Expanding the logarithm and using $(q/B^2)^j\le q/B^2$ bounds absolute log coefficients by $(q/B^2)L(Bt)$. The case $B=0$ follows by continuity. Summing logs, including the independent Gaussian completion, gives the same bound with $q$ replaced by $v=g^t Cg$. The quadratic coefficient is exactly $v/2$.

In exponentiating the sum of logs, the term with n factors at degree $2n$ is exactly the Gaussian contribution $v^n/(2^n n!)$. The absolute error in the scalar moment divided by $(2n)!$ is therefore at most
$$
 \sum_{j=1}^{n-1}[t^{2n}]L(t)^j\, v^j B^{2(n-j)}/j! .
$$
Averaging over g converts the scalar moment to the vector norm moment by [FCV4](DIRECTIONS.md). For each n use $M_{nj}$ equal to FCW3's $M_j$ at $k=n$ with FDH5's signed Haar weights. Thus $M_{nj}$ integrates the paired power of order j multiplied by $l^{2n}w_iw_h$ and summed over indices. The absolute error in the averaged normalized norm power is at most
$$
 D_n=\frac{2^n n!}{r^n}
 \sum_{j=1}^{n-1}\frac{(1+\mathbf1_{j=1})[t^{2n}]L(t)^j M_{nj}}{(.64m)^{n-j}j!}
 \prod_{d=j}^{n-1}(9+2d).
$$
This uses FDH5's paired Jensen for positive powers with $p>1/2$ and the radial identity of FCV4. The auxiliary Gaussian used to project U is taken independent of U.

Consequently for $f(x)=\sum_n a_n x^n$ the numerator ceiling is
$$
 \sum_n a_n M_{nn}/r^n + \sum_n |a_n| D_n .
$$
Only the Gaussian term allows subtraction. The scalar cumulant argument charges the full finite-sample discrepancy, including the effect of odd moments in products.

## FFP3 · NUMERICAL · Four charges

Use $m=324000000$. In FEH3 use $m u_j^2\ge12W$ in place of $16W$ for its fixed tilt branch only, retaining its other two conditions. Replace $1/8$ by $1/7$, since $.431(1.106)/(.98\sqrt{12})<1/7$. All other branches, the convex shift argument and the FEH1–2 margins stay unchanged.

In increasing degree order the coefficients of P are

| Test | s | Coefficients |
|---|---:|---|
| E | 1 | −5494, 287850, −3155992, 10051946, −7788229, 1000000 |
| T and X | 0 | −702, 58189, −836934, 3320768, −3469688, 1000000 |

All signs in f are determined by integrating the indicated third derivative three times. The tangent location follows 22 bisections on the derivative sign in $[-1,1]$. Its optimality is unnecessary. Each $M_{nn}$ uses upper or lower arithmetic according to the coefficient sign. For the determinant weights check $R>43I$ on both tests by leading minors, hence $\tau<1/43$. Use the FDH5 telescoping error $5\cdot10^{-9}/43^{2n}$ in either direction and round outwards on the $10^{-80}$ grid, truncating negative lower bounds at zero. The Gaussian covariance traces themselves are exact rational computations on the majorant.

Run `python3 -I -S -B -W error checks/polynomial.py` from the phase directory. The [checker](checks/polynomial.py) was tested with Python 3.9.6, no randomness, retaining the FEH4 digests, [grid helper](checks/gridcheck.c) and isolatable input layout. The [receipt](experiments/polynomial.txt) gives upper charges, in units of $10^{-9}$, of 1554319 for state frequencies, 5805242 for the dual guards, 16244291 for E and 24918104 for both Fourier laws. The non-Gaussian remainder portions in the last two are at most 252906 and 391009 in these units.

These choices followed inspection. Floating generalized eigenvalue screens varied the degree of P through five and the exponent on the square. The numerator and the tangent value at fixed b are quadratic forms of the coefficients for fixed alternating signs. A preliminary screen used the wrong parity for some signs and produced matrix multiplication warnings. Those values were discarded. The revised screen used the sign parity for each exponent and filtered for alternating signs. Testing two integrations alone suggested no decisive gain and would require an extra justification for the quotient bound. A first exact check at 325 million with FEH3 unchanged passed with .049880224. The broader tilt branch above was selected after seeing the dual charge. All choices in the final certificate are checked directly without a numerical optimizer.

## FFP4 · CONDITIONAL · Shorter schedule

The sum is .048521956. With the fixed phase 038 assignment, the trusted Hesse probes of [FCL1](LEARNING.md) and independent launches on one stationary device in the full phase 039 ball, **2,916,000,000** incident calibration launches and equally many reference attempts suffice. For each phase factor the cyclic groups take 356400000, 259200000 and 356400000 launches respectively. Retain the signed decoder and [FEH5](TRACE.md) table approximation, including fresh continuous uniforms. The same 81 unsigned 32-bit counters suffice for training. The joint event ensures strict worst marginal TV below .00005 for all signal states and both late requests with confidence at least .951478044. No hardware performance, latency or reduction in the cost per launch is assumed.

As control, with the same m the two old FEH4 directional charges alone sum to more than $.042797952(332/324)^9>.05$ by the minimum inverse power in FCW3 and the printed ceilings rounded upward by at most $10^{-9}$ each. This concerns that proof only. It does not rule out better learners or prove the exact required budget.
