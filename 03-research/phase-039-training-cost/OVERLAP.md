# Finite testing with adaptive calibration probes

## Record check

13 December 2026. Read the [continuation design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-22, [context](../../01-context/), [model](MENU.md), [two-device proof](LOWER.md) and [prior work](bibliography/). Searched for adaptive discrimination, Gaussian trade-off composition, interactive Fano bounds and the noise of a Naimark extension. The multiple-device construction reopens 039-8. The smoothed family below controls even the likelihood change of a nearly dark cell. The constants were selected after inspection. The proof uses no normal approximation to the data.

## FCO1 · PROVED · A finite comparison from two one-step bounds

At any common history and probe write the next two laws as $q_i(1\pm x_i)$, with $q_i$ the conditional midpoint and $x_i=0$ when $q_i=0$. Assume uniformly
$$
 |x_i|\le r<1,\qquad \sum_i q_i x_i^2\le d,\qquad d>0 .
$$
The midpoint expectation of x is zero. Mixing probes with a common mixing law and stochastic pooling preserve the bounds by conditional expectation. Condition on the entire independent seed and pad shorter strategies to N probes. With transitions q at **each** history, start at $(y,w)=(0,1)$ and after each outcome update
$$
 (y,w)\longmapsto (y+\operatorname{atanh}x,\ w\sqrt{1-x^2}).
$$
The two transcript likelihoods relative to this auxiliary law are $w_N e^{\pm y_N}$ by multiplication. Their overlap, the integral of their minimum, equals $\mathbb E_q w_N e^{-|y_N|}$ including the seed. This equals the smallest sum of binary errors by choosing the larger density pointwise. The auxiliary law need not equal the midpoint of the two full transcripts.

For the normal density $\phi_v$ of variance $v>0$ set
$$
 F(v,y)=e^{-v/2}\int e^{-|y+z|}\phi_v(z)\,dz,\qquad K(v,y)=e^{-v/2}\phi_v(y).
$$
Gaussian derivatives are integrable on compact positive variance ranges. Integrate the heat equation twice by parts across the two half-lines. The first derivative of the exponential cusp jumps by $-2$, giving $F_v=(F_{yy}-F)/2=-K$. Thus $F(v,y)\le e^{-|y|}$ by continuity at zero variance. Completing the square gives $F(v,0)=2\Phi(-\sqrt v)$ for the standard normal CDF.

Let $G(x)=\sqrt{1-x^2}\,F(v,y+\operatorname{atanh}x)$. Differentiation cancels the first derivatives and yields
$$
 G''(x)=-2(1-x^2)^{-3/2} K(v,y+\operatorname{atanh}x).
$$
From $K\le(2\pi v)^{-1/2}$ and $|K_y|\le(2\pi\exp(1))^{-1/2}/v$,
$$
 |G'''|/6\le(1-r^2)^{-5/2}(.399r/\sqrt v+.0807/v).
$$
Also $|K_v|\le .2(v^{-1/2}+v^{-3/2})$ since $|z^2-1|e^{-z^2/2}\le1$ on the line. Taylor expansion of G at zero has conditional mean linear term zero, quadratic term at least $-dK$ and third absolute moment factor at most $rd$. Expanding F in variance to compare with $F(v+d,y)$ therefore gives
$$
 \mathbb E_q[G(x)\mid\text{history}]\ge F(v+d,y)
 -rd(1-r^2)^{-5/2}(.399r/\sqrt v+.0807/v)
 -.1d^2(v^{-1/2}+v^{-3/2}).
$$

Choose $c>0$ and put $v_*=c+Nd$. At step $j=0,\ldots,N-1$ take $v=c+(N-j-1)d$. Multiply by $0\le w_j\le1$ and telescope. Each decreasing power of v in the error sum, multiplied by d, is bounded by its first term times d plus its integral from c to $v_*$. Write
$$
 I_1=d/\sqrt c+2(\sqrt{v_*}-\sqrt c),\quad
 I_2=d/c+\log(v_*/c),\quad
 I_3=d/c^{3/2}+2(1/\sqrt c-1/\sqrt{v_*}).
$$
The transcript overlap is at least
$$
 B(N,d,r,c)=2\Phi(-\sqrt{v_*})-
 r(1-r^2)^{-5/2}(.399r I_1+.0807 I_2)-.1d(I_1+I_3).
$$
Only conditional bounds enter this finite inequality. It applies to history-dependent choices even when the next increment distribution depends on all previous results.

## FCO2 · PROVED · Two or three nearby raw detectors

Use the nominal raw isometry V of [FCB2](LOWER.md). Take a contraction Y into the same direct sum with $V^\dagger Y=0$, and $s>4t^2>0$, $t>0$. Put $W=(I+sY^\dagger Y)^{1/2}$ and define
$$
 V_\theta=\begin{pmatrix} V+\theta Y\\ \sqrt{s-\theta^2}\,Y\end{pmatrix}W^{-1}.
$$
Measure the same raw summand in both copies and forget the copy. Cross orthogonality gives $V_\theta^\dagger V_\theta=I$. Use either the pair $\theta=\pm t$ or the triple $-2t,0,2t$. The input dimension and raw alphabet are unchanged.

For a pure input $\psi$, write $\zeta=W^{-1}\psi$, $a_i=\|P_i V\zeta\|$, $b_i=\|P_iY\zeta\|$ for summand projections $P_i$. The law has components $a_i^2+sb_i^2+2\theta\Re\langle P_iV\zeta,P_iY\zeta\rangle$. Replacing $\psi$ by $\zeta$ in the original amplitudes costs at most $\|I-W^{-1}\|\le s/2$ in half absolute norm by factoring squared norm differences and applying Cauchy–Schwarz. The term $sb_i^2$ costs at most $s/2$ and the cross term at most $|\theta|$. Convexity gives TV drift at most $s+|\theta|$ on every state. In particular the center costs at most s.

Let D be any diagonal event rule with entries in $[0,1]$ and $Q=V^\dagger DV$. Its physical effect is
$$
 W^{-1}(Q+sY^\dagger DY+\theta(V^\dagger DY+Y^\dagger DV))W^{-1}.
$$
If the same rule succeeds on two of the selected devices, it also succeeds at zero tilt by affinity in $\theta$ or by direct inclusion. For event target $A_0$ and tolerance e this requires
$$
 \|Q-A_0\|\le e+s,\qquad
 2t|\Re\mathrm{tr}(\rho V^\dagger DY)|\le e(1+s)\quad\text{for every state }\rho.
$$
Use the center TV bound for the first requirement. For the second conjugate both errors by W and subtract, using tilt spacing at least $2t$. The [score test](PRICE.md) supplies Y and a state precluding this conjunction.

For adjacent devices with midpoint tilt m, $|m|=0$ for the pair and $|m|=t$ for the triple. Their midpoint probabilities dominate
$$
 a_i^2+s b_i^2-2|m|a_ib_i\ \ge\
 \max\{2(\sqrt s-|m|)a_ib_i,\ (1-m^2/s)a_i^2\}.
$$
Since $|q_ix_i|\le2ta_ib_i$ and $\sum b_i^2\le1$, use
$$
 r=t/(\sqrt s-|m|),\qquad d=4t^2/(1-m^2/s).
$$
The result extends to mixtures and all training encoders by FCO1. Raw access during training would also satisfy it.

## FCO3 · PROVED · Spend the central failure probability once

For disjoint success sets of a pair, $B>.10$ rules out simultaneous confidence .95 by binary testing. For three pairwise disjoint success sets let $p_-,p_0,p_+$ denote transcript densities including all learner coins. Pointwise,
$$
 \min(p_-,p_0)+\min(p_0,p_+)
 \le p_-+p_0+p_+-\max(p_-,p_0,p_+).
$$
If the middle is largest this is equality. Otherwise bound the adjacent minimum touching the largest by the middle and the other by the remaining outer term. At most one success is possible, so the integrated right side is at most the sum of the three failure probabilities. Consequently $2B>.15$ suffices to rule out the triple. Each adjacent lower bound can use its own midpoint process. The three devices must all be admissible for this argument to apply.

## Arithmetic for the overlap

[price.py](checks/price.py) uses $c=.02$. Bracket square roots with integer square roots at scale $10^{16}$. For logarithms remove powers of two, keeping a factor in $[1,2]$. For that factor x and $y=(x-1)/(x+1)$ sum $2\sum_{j=0}^{11} y^{2j+1}/(2j+1)$ and add $2y^{25}/(25(1-y^2))$ as an upper remainder. For the normal tail use
$$
 2\Phi(-\sqrt v)=1-\sqrt{2/\pi}\sqrt v\int_0^1 e^{-vu^2/2}du .
$$
The degree-16 Taylor polynomial in $-vu^2/2$ bounds the exponential from above by the sign of the remainder. Using $.798>\sqrt{2/\pi}$ yields the reported lower bound. The elementary constants $\pi>3.14159$ and $\exp(1)>2.71828$ suffice throughout. The independent check evaluates the normal tail directly and compares the signs and slack.
