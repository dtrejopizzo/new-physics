# A finite positive lower bound against all nine-message encoders

## Record check

13 December 2026. Read the [design](DESIGN.md), [context](../../01-context/), [routes through 036-22](../../05-meta-and-planning/ROUTES-INDEX.md), [ST2](../phase-033-single-shot/TAILS.md), [PL1](../phase-035-alphabet/LOWER.md), [ALR1](../phase-035-alphabet/ROBUST.md), [ER1–4](../phase-036-early-request/ET.md), [EY2–3](../phase-036-early-request/STABILITY.md) and [XMP1](bibliography/). Searches included calibrated perturbations, fixed points, singular postprocessing, quantitative deficiency, signed probes, opposite tails and finite events. Reopen 036-17 and 036-20–22 at nonzero output error. The proof below uses the same certified polytope with tolerance slack. It does not reprice it or interpret its trace in probability units.

## XML1 · PROVED · A finite approximation of the test directions

Use [the previous integer cut list](../phase-036-early-request/checks/et.py) with the exact frequency convention of ER4. Each item names a rank-one projector P on the orthonormalized packet span. Let A be the *ideal* spectral or temporal measurement of QM1, $\mu(B)=\mathrm{tr}(A(B))/3$. The following absolute estimates use the certified ER4 direction inventory and norm guards. For every cut choose an event B with
$$
 \mu(B)>1.8\cdot10^{-32},\qquad
 \|A(B)/\mu(B)-3P\|_{\rm op}<10^{-6}. \tag{1}
$$
They belong to a single finite partition **on each axis** after sorting all endpoints. Overlap between events is allowed. Only their individual probabilities will be needed.

Write $B_0=G^{-1/2}$ with singular values between .99 and 1.01. A nonzero amplitude row w determines the projector onto the adjoint of $wB_0$. Its displacement in operator norm under a change of row is bounded by the norm of the change after multiplication by $B_0$, divided by the initial transformed norm. This follows by taking the distance of the original unit vector to the perturbed line, equal to the sine of the angle between the lines. Multiply by three and average with mixed mass weights.

- **Energy.** Use the interval of length $5\cdot10^{-9}$ in u pointing toward the band midpoint, either direction at the midpoint. At the sole selected endpoint (index 4096) use $10^{-8}$ inward. Strip the common envelope. The row norm is $\sqrt3$ and derivative norm below 73, or 14 in the short endpoint interval, by differentiation of the two phases. This gives errors below $6.5\cdot10^{-7}$. All other centers are at least $1/16384$ from an edge. Since the envelope exceeds or equals the distance to the nearest edge on this band, mixed masses exceed $.98(5\cdot10^{-9})/16384^2$ or $.98(10^{-8})^3/3$ at the endpoint.
- **Finite time directions.** Center symmetric intervals in s at the prescribed frequencies. For ordinary times take half-width $1.8\cdot10^{-12}$ and for remote times $1.8\cdot10^{-15}$. The amplitude derivative after removing the midpoint phase is bounded by $\sqrt3\int|u-1.05|f(u)du\le\sqrt3$. The center guards in ER4, including its component errors, imply the row norm on these intervals is at least .999 times $10^{-5}$ and $10^{-8}$ respectively. This gives errors below $9.6\cdot10^{-7}$. In the worse case the mixed mass exceeds $(.99\cdot.999)^2(3.6\cdot10^{-15})10^{-16}/(6\pi)>1.8\cdot10^{-32}$.

### The two limiting phases

The selected limiting phases are $\theta=1257\pi/1024$ and $2459\pi/2048$. For each use **one event comprising two intervals**,
$$
 s=\sigma S+d+x,\quad S=10^6\pi,\quad
 d=-\theta/2,\quad \sigma=\pm1,\quad |x|\le10^{-5}.
$$
The opposite signs cancel the leading inverse-frequency term. To check this, let $p_y=(1,e^{2\pi i y},e^{-32i\sqrt y})$ and put
$$
 q_y(v)=\frac{\sinh(\pi v/2)}{\pi v/2}p_{y-iv},
 \quad H(x)=p_l+e^{i\theta-2ix}p_h,\quad
 J(x)=2(q_l'(0)+e^{i\theta-2ix}q_h'(0)).
$$
Use the continuous value at zero, the positive-real square-root branch, $l=.05,h=2.05$. As in ST2 deform the two sides vertically. Removing a unit phase and multiplying the amplitude by $S^2/(\pi/2)$ gives
$$
 F=(S/s)^2[H(x)+J(x)/s+R],\quad \|R\|\le70000/s^2 .
$$
Indeed each endpoint factor inside the brackets is $\int_0^\infty t e^{-t}q_y(t/s)dt$ with the displayed relative phase. The horizontal integral vanishes for $|s|>74$. Componentwise $|q_y'(0)|\le74$ and $|q_y''(v)|\le6300e^{74|v|}$ by the integral of $\cosh(a\pi v/2)$ over $0\le a\le1$, $16/\sqrt{.05}+\pi/2<74$ and $74^2+8/.05^{3/2}<6300$. The integrated remainder bound is $2\sqrt3\cdot3\cdot6300(1-74/|s|)^{-4}/s^2$.

The first and third entries give $\|H(0)\|>.92/\sqrt2>.65$ by the ST2 phase separation and the triangle inequality. The norms of H and its first two derivatives are bounded by 3.5, 3.5 and 7. Both J and its derivative have norm below 520. Put $r=\sigma(d+x)/S$. Use $|d+x|<4$, $|(1+r)^{-2}-1+2r|\le4r^2$ and $|(1+r)^{-3}-1|\le4|r|$ to get
$$
 F=H(0)+xH'(0)+\sigma[J(0)-2dH(0)]/S+U,\qquad
 \|U\|\le3.5x^2+560|x|/S+80000/S^2 .
$$
In particular the two omitted cross terms from the linear factor and the H increment cost at most $(2\cdot4\cdot3.5+2\cdot3.5)|x|/S$. With $B_0$ included, the base vector v has norm above .64, the two linear terms together have norm below $2.12\cdot10^{-4}$, and the remainder is below $1.04\cdot10^{-8}$. The linear terms have zero mean over the two intervals with uniform measure. The mean of the outer products therefore differs from $v^\dagger v$ in trace norm by a fraction of its trace at most
$$
 \gamma=2(1.04\cdot10^{-8})/.64+
 [(2.12\cdot10^{-4}+1.04\cdot10^{-8})/.64]^2 .
$$
Renormalizing to trace three costs at most $6\gamma/(1-\gamma)<10^{-6}$. The mass exceeds $4\cdot10^{-5}(.63)^2[1.5/(3.142\cdot10^6)^2]^2/19>1.8\cdot10^{-32}$, since the transformed scaled row has norm above .63.

**NUMERICAL XML2.** The 1260 cut tests have 1249 distinct IDs, with 602 spectral, 520 ordinary, 125 remote and two limiting time directions. There are at most 1251 component intervals. At 100 ps the remote half-width is about $2.86\cdot10^{-26}$ s in physical time, and the paired intervals occur near ±50 microseconds. Energy widths are $5\cdot10^{-9}h/T$ or $10^{-8}h/T$. This mathematical witness is far beyond the resolution of the histogram in [XMC2](CERTIFICATE.md). The scalar checks and index inventory run in [the verifier](../../05-meta-and-planning/verify.py).

## XML3 · PROVED · A robust obstruction with approximate event scores

Suppose some fixed nine-report encoder works to TV error strictly below $10^{-38}$ on the partition above for every calibration. On any one event from (1), multiply conditional probabilities by $12.5/\mu(B)$. The resulting nonnegative scores f (bounded by that same factor) give an expansion of $K=11.5I+3P$ with operator error at most
$$
 \kappa=8\cdot10^{-6}>10^{-6}+\frac{12.5\cdot10^{-38}}{1.8\cdot10^{-32}} .
$$
Indeed the target is $.92\mu I+.08 A(B)$ and uniform probability error bounds the operator norm. We may now relax the requirement to a separate feasible score vector for each event. No common choice across cuts is needed in the converse.

**Nominal rank.** Use the affine slice $D(y)$, cut polytope (3), negative mass n and prices from [ER3–4](../phase-036-early-request/ET.md). A nonzero Hermitian element H in the nominal grouped kernel has trace zero and zero rejection score. Every cut satisfies $|\mathrm{tr}(KH)|\le\kappa\|H\|_1$. The ray $D(0)+tH$ must hit a cut boundary because the polytope is bounded with zero strictly inside in reduced coordinates. On the boundary $n<22$, so $\|tH\|_1<45+1.01<47$. The active g would exceed $11.4-47\kappa$ while being at most $.0005(21)(23)=.2415$, a contradiction. Hence the nominal reader has an inverse. No rank assumption on recalibrated readers follows or is required.

**Bootstrap.** As in ER3, let $t\in[0,1]$ be the largest simultaneous rescaling with every nominal bright dual coordinate $z_j=t y_j$ inside the cut polytope. On an active cut for $t<1$, nominal feasibility gives $g(y_j)\ge-\kappa\|D(y_j)\|_1$. Because $t\|D(y_j)\|_1<47$,
$$
 (1-t)11.4\le .2415+47\kappa,\qquad t>.978 .
$$
The ER3 variational bound now gives $n_j<25$, hence $\|D(y_j)\|_1<51$ for every bright j, also when $t=1$.

**Consistent adverse calibration.** Fix j and one cut. Use the negative spectral projection of $D(y_j)$ as the second effect in the ALR1 binary replacement, applied with probability $\delta=.0005$. Unlike ALR1, permit probability vectors a and b over raw labels for the first and second outcomes. Every such linear perturbation is inside the allowed ball. On the product of their two simplices and the box $[0,12.5/\mu(B)]^9$ use this correspondence.

1. Choose a supported on maximizers of the pulled-back raw scores $Sf$ and b on minimizers. S here acts on scores, as in ER1.
2. Choose a feasible approximate score vector for the calibration determined by the input a,b.

Each factor has nonempty compact convex values. The first has closed graph by continuity of finite extrema and the second by continuity of the operator residual. [Kakutani's theorem, XMP1](bibliography/) gives a fixed point. Writing $L=\max Sf$, the ER1 identity then holds up to an additive residual bounded by $51\kappa$,
$$
 g(y_j)\ge(1-\delta)f_j+\delta[L+n_j(L-\min Sf)]-51\kappa .
$$
This remains true for ties and singular perturbations. The calibrated expansion evaluated on the direction P gives $L\ge14.5-\kappa$. For a signed probe W in ER1 the numerator can decrease by at most $\kappa\|W\|_1$. The true upper estimate on positive mass in the ER1 denominator contains $\delta\|W\|_1/2$. Thus $L\ge m-4000\kappa$ for each certified floor m, including the printed rounding allowances of ER4.

**Trace contradiction.** Let $E=\sum_{j=1}^8(1-\max_i S_{ij})$, $e=\min(1,E)$. Apply the same nonnegative-score calculation as ER2 to f. The factor of L is at most $26\delta$ and the leftover coefficient of $f_j$ is nonnegative. Hence
$$
 g(y_j)\ge\delta m[1+(1-e)n_j]-104\kappa .
$$
At an active cut replace n by its affine support and use the ER3 central bracket above eleven. This gives $1-t\le.021 e+104\kappa/11$. The exact trace identity is unchanged. Combining with the certified ER4 prices and $V>.023$ requires
$$
 1\le .9999050446+.021e-EV+104\kappa/11<1 .
$$
The contradiction rules out every such table. Taking the infimum yields the bound below without presuming an attained optimum.

**CONDITIONAL XML4.** Under the LF4 calibration class and [ER4 certificate](../phase-036-early-request/experiments/et.txt),
$$
 10^{-38}\le d_9^{\rm finite}(\mathrm{ET},.08)\le d_9(\mathrm{ET},.08).
$$
This particular finite partition uses (1). It can be refined to include XMC2 as well. It is a different partition from XMC2 alone. The bound quantifies an exact-simulation obstruction, with no claim of a detectable minimum in actual counts.
