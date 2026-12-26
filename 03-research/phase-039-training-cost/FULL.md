# Finite decisions for either Fourier window at the original separation

## Record check

13 December 2026. See [design](DESIGN.md), [status](../../05-meta-and-planning/02-STATUS.md), [FCO1](OVERLAP.md), [FDF3–4](FINITE.md), [FGR1–6](REGION.md), [FGD1–7](ENDPOINT.md), [FGW1–5](WINDOWS.md), [FGT1–5](TIGHT.md), [FGH1–2](GLOBAL.md), [bibliography](bibliography/), [context](../../01-context/) and [routes through 039-218](../../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-214 at its original separation using the global signed cubic and fourth moment bounds in FGH1–2. The FGW5 high-information restriction alone would leave late switches to lower-information probes untreated. The new comparison retains the variance lost by changing the signed third moment and cancels the common part of that moment across the previous history. The density estimate uses the FGT2 Gaussian comparison at multiple scales. Choices of constants and grids followed inspection. No priority or hardware claim.

## FGH3 · Score refinement for the original pair

**PROVED.** Keep the FGD1 experiment with $a=.000393$, testing the two fixed devices at $x=0,2a$. Use any adaptive bare probe and even allow a different assignment after each history provided each qualifies for the same nominal window. Retain rejection and condition on the independent policy seeds. For an upper bound on performance, resolve every mixed preparation into pure preparations and disclose the independent component choice. The original policy may ignore the extra data. Thus it suffices to have the following bounds per pure action, with X the word score at the common midpoint, $u=E X^2$ and $m=E X^3$.
$$
 I(0)\le.958019,\quad I(2a)\le.958052,\quad
 u+.015|m+.0418|\le.95818,\quad E X^4\le30 .
$$
Here the endpoint bounds are FGW4 and the latter two follow separately from FGH1 and FGH2. Use FGR5 also, so $|m|\le2.4$, $E|X|^3\le4.8$ and $|X|\le73$. All midpoint expectations are conditional on the past and the selected action. Write
$$
 U=.9580356,\quad D=a^2 U,\quad m_0=-.0418,
 \quad t=|m-m_0|\le Q=2.443,\quad \beta=.0099,\quad p=.015.
$$
The first two bounds fit inside $U\pm a m_0$ respectively. By FGT1, $u+at\le U$. Since $U+(p-a)\beta\ge.95818$, the cubic certificate gives
$$
 u+\Delta\le U,\qquad
 \Delta=a\min(t,\beta)+p(t-\beta)_+ .
$$
Apply the FGT1 split with $\theta=U-u-\Delta$. The refined score Y has conditional mean X given the original word and squared value $X^2+\theta$. Its third moment is m, its absolute third moment at most 6.3 and its fourth at most $M=31$, since $2u\theta+\theta^2\le U^2$. With $z=aY$,
$$
 0\le D-Ez^2=a^2\Delta\le\delta D,\qquad
 \delta=p Q/U,\qquad |\operatorname{atanh} z|<.03.
$$
Forgetting the split recovers the original experiment. This refinement is used only for the converse.

## FGH4 · Smoothed densities at several scales

**PROVED.** Use FGD2's auxiliary process at half log prior odds zero. Set $N=18\,284\,380$, $c=.000013$, $V=c+ND$ and $\mu_j(f)=e^{jD/2}E[w_j f(y_j)]$. Write $\phi_v$ for the centered Gaussian density with variance v, $K(v,y)=e^{-v/2}\phi_v(y)$ and F for the FCO1 smoothed overlap. Define
$$
 S(h)=\sup_{0\le j\le N,\ u\ge h,\ t\in\mathbb R}
 \sqrt{u+jD}\,\mu_j(\phi_u(t+\cdot)).
$$
This is finite and decreasing in h in the weak sense. Use the FGT2 derivative bounds $|\phi_v^{(i)}|\le b_i v^{-i/2}\phi_{2v}$ with
$$
 b=(1.415,1.214,1.63,2.8,9,110).
$$
For the last entry maximize each monomial of $x^5-10x^3+15x$ separately against $\sqrt2\exp(-x^2/4)$. For $i=0,1$ put $(B,C,G,H,J)=(b_i,\ldots,b_{i+4})$, $A_0(v)=1+1/v$ and $A_1(v)=b_1+b_3/v$. Define
$$
 L_i(v)=v^{-i/2}\left[
 \tfrac\delta2 A_i(v)
 +\frac{1.003a(6.3)}{6U}
 \left(.09(B+G/v)+(C+H/v)/\sqrt v\right)(1+.0061/\sqrt v)
 +\tfrac D8(B+2G/v+J/v^2)\right].
$$

For any shift b and $f(v,t)=K(v,t+b)$ the normalized one-step difference
$$
 e^{v/2}\mu_l\left(E[\sqrt{1-z^2} f(v,y_l+\operatorname{atanh}z)\mid\text{past}]-f(v+D,y_l)\right)
$$
is bounded above by
$$
 D\,L_0(v)\frac{S(v)}{\sqrt{v+lD}} .
$$
Here $\mu_l$ on history functions means the same weighted expectation before projecting to $y_l$. For $K_y$ the absolute error is bounded by the same expression with $L_1$. To verify this, use the FGD3 identities with $f=\partial_y^i K(v,\cdot)$. The quadratic mismatch is $(D-Ez^2)(f-f'')/2$. For i=0 the sign of the variance deficit is essential here.
$$
 (D-Ez^2)(K-K_{yy})/2
 =(D-Ez^2)K(1+1/v-y^2/v^2)/2
 \le \delta D K(1+1/v)/2 .
$$
This is an upper bound only. For i=1 bound both signs by the Gaussian derivatives of orders one and three. For the third derivative remainder the FGT2 convolution inequality applies with $S(v)$, since the two convolution factors have variance v. At Taylor fraction r the shift is at most $.03r$, and the mean fraction under $3(1-r)^2$ is $1/4$. The shift factor is at most $1+.0061/\sqrt v$. The variance expansion costs $D^2/8$ times the order i, i+2 and i+4 bounds with coefficients 1,2,1, at variances at least v. This gives the stated $L_i$. No conditional symmetry is assumed.

Telescoping the first estimate for a target variance $u\ge h$ gives
$$
 S(h)\le .399+1.00001\sqrt{1+D/h}\left[
 D L_0(h)S(h)+\int_h^{h+2.71} L_0(v)S(v)\,dv\right].
$$
Indeed the step at l has $v=u+(j-l-1)D$, hence $v+lD=u+(j-1)D$. The exponential normalization costs $e^{D/2}<1.00001$. Use monotonicity for the first term plus integral. The initial density contributes at most $1/\sqrt{2\pi}$. The checker evaluates the inequality on increasing widths starting at .000025 with ratio 1.055, stopping as soon as the width exceeds three. Work backwards, using left endpoints for the integral. On the first interval use the unknown $S(h)$ on both sides and divide by one minus its coefficient, checked positive. At the largest width charge the full interval length 2.71 at the first value. Between tested widths use monotonicity and, at any larger tested width H, the pointwise comparison $S(v)\le\sqrt{H/v}\,S(H)$ for $v\le H$. Write $s(v)$ for any of these upper bounds or their minimum.

## FGH5 · The common skew and the skew chosen from the data

**PROVED.** Put $v=c+(N-j-1)D$, $0\le j<N$. In the FGT3 overlap comparison the quadratic and cubic terms minus the first variance derivative are
$$
 a^2\Delta K(v,y_j)-a^3(m-m_0)K_y(v,y_j)/3-a^3 m_0 K_y(v,y_j)/3.
$$
The coefficient in the last term is the same at every history. The initial derivative $K_y(v+jD,0)$ vanishes. Telescoping the absolute one-step error for the derivative proved above, **before** taking the absolute value of its full expectation, gives
$$
 e^{(v+jD)/2}|E[w_j K_y(v,y_j)]|
 \le1.00001\sum_{l<j}D L_1(r_l)\frac{S(r_l)}{\sqrt{V-2D}},
 \qquad r_l=v+(j-l-1)D=c+(N-l-2)D.
$$
In particular $r_l+lD=V-2D$. Summing over j, each l occurs $N-l-1$ times and $D(N-l-1)=r_l+D$. After adding the nonnegative unused last grid point, the normalized cost is bounded by $1.00001 D\sum_j C(v)$ where
$$
 C(v)=(v+D)\frac{a|m_0|}{3U}\frac{S(v)}{\sqrt{V-2D}} L_1(v).
$$
A second normalization factor $e^{D/2}$ for the outer overlap telescope will be applied to all costs.

For $0<z'\le2$ put $P_{z'}(v)=S(z'v)/\sqrt{V-D+(z'-1)v}$. With $q>0$ define
$$
 R(q,v)=\frac{.405}{\sqrt v}\exp(-x/\sqrt2-x^2/8)P_2(v),
 \qquad x=3q\sqrt v .
$$
This bounds the expectation under $\mu_j$ of $(|\phi_v'|/3-q\phi_v)_+$. Indeed the FGT3 maximum of $(t-x)e^{-t^2/4}$ over $t\ge x$ has log derivative $-t_*/2$ at $t_*=(x+\sqrt{x^2+8})/2$, with $dt_*/dx\ge1/2$. Integrating the extra derivative gives the quadratic in the exponential. Splitting the first two terms according to $\min(t,\beta)$ and $(t-\beta)_+$ in the variance deficit, the possible normalized loss costs at most $D\sum_j B(v)$ with
$$
 B(v)=\frac aU[\beta R(1,v)+ Q R(p/a,v)].
$$
This handles every adaptive sign using the full deficit. Replacing the third moment by a bound on its absolute moment at this step loses the comparison.

## FGH6 · A one-sided fourth derivative bound

**PROVED.** The FGT3 variance remainder costs $D\sum_j A(v)$ with
$$
 A(v)=\tfrac D4 P_1(v)(b_0+b_2/v).
$$
The normalized fourth derivative remainder costs $D\sum_j H(v)$, with
$$
 H(v)=\frac{1.005a^2 M}{12 U}\min\left\{
 P_1(v)(3.011b_0+.24 b_1/\sqrt v+b_2/v)(1+.0049/\sqrt v),\ 
 \min_{z'\in\{.05,.15,.3,.5\}}P_{z'}(v) J((1-z')v)\right\},
$$
$$
 J(b)=3.011(1+.0049/\sqrt b)
 +.24(.8/\sqrt b+.006/b)+.484/b+.0043/b^{3/2}.
$$
The first term follows as in FGT3. For the others use the sign in FGD3's fourth derivative, where $f''-f=-2K$. Only the positive part of the last Gaussian second derivative can reduce overlap. Split the Gaussian into convolution factors of variances $z'v$ and $b=(1-z')v$. On the second factor use the density, the absolute first derivative and the positive part of the second derivative. The absolute value and positive part can be taken inside the convolution by positivity.

For a nonnegative absolutely continuous integrable function with integrable derivative, the integral of its supremum over shifts $[-L,L]$ is at most its integral plus L times its total variation. Indeed at a point the increase is bounded by the integrated positive derivative on its right plus the integrated negative derivative in absolute value on its left. For the three functions above the integrals are bounded by $1,.8/\sqrt b,.484/b$. The variations are bounded by $.8/\sqrt b,.968/b,.714/b^{3/2}$ by the respective maxima at zero, one and $\sqrt3$ in units of the standard deviation, with two lobes in the last two cases. The mean L is at most $.03/5$ under the fourth Taylor weight $4(1-r)^3$. Taking the shifted supremum before expectation permits the shift to depend on the history. Convolving against the first factor costs at most $P_{z'}(v)$. These bounds give J.

## FGH7 · Decision and arithmetic

**CONDITIONAL.** With the initial hypotheses, twice fair error is at least
$$
 2\Phi(-\sqrt V)-e^{-V/2}\epsilon,\quad
 \epsilon=1.00001D\sum_{j=0}^{N-1}
 [A(v)+1.00001C(v)+B(v)+H(v)] .
$$
This is FGT3's lower comparison with $F(c,y)\le e^{-|y|}$. The four terms inside the outer factor, already summed with D, are below 310, 544, 2544 and 4211 billionths respectively. The checker gives $\epsilon<.000007608$, hence twice fair error above .1000001572. The lower bound is for the enlarged experiment, so also holds for the original one. FGT4 supplies both errors below .05 at 18,284,320 free launches. Thus the minimum budget difference is at least **61 launches** for either window and for either fair-prior or worst conditional error, by padding and integrality. It does not follow that either budget is optimal or experimentally resolvable. No change to the universal unknown-device training count follows.

For the outer sums, the checker divides $[c,V)$ into intervals with ratio 1.025, clipping the last interval to V. Both grids round each new endpoint upwards in units of $10^{-17}$. On $[l,h)$ use the bound $s(z'l)$ throughout for $S(z'v)$ and minimize the affine denominator at the appropriate endpoint. Use l for decreasing factors and h for the increasing factor in C. Count the grid points $c+jD$ by the difference of the ceilings of $(h-c)/D$ and $(l-c)/D$ and verify that the counts sum to N. Every intermediate rounding of an upper bound is upwards. Square roots use adjacent multiples of $10^{-18}$. Bound $e^{-x}$ for $x\ge0$ by $(1+x/4096)^{-4096}$ with upward rounding of the reciprocal and twelve squares. Use the FGT4 pi enclosure and signed Taylor expansion through degree 20 for the integral in FCO3. No random trials are used. See the [rational calculation](checks/full.py) and [receipt](experiments/full.txt).
