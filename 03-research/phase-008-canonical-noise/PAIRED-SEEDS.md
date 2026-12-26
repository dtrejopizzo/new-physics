# An explicit pair with matched full position and momentum calibration

## Record check

12 December 2026. See the [design and post-inspection extensions](DESIGN.md), [routes 006-4 and 007-8](../../05-meta-and-planning/ROUTES-INDEX.md), [inference audit](bibliography/INFERENCE-REVIEW.md), [quadrature search](bibliography/CALIBRATION-REVIEW.md) and [general finite-list proof](FINITE-CALIBRATION.md). An ambiguity caused by reflecting the entire state preserves the present loss. Here the relative sign on one disjoint pair is varied, and a separate angular bound avoids a small-perturbation assumption. The finite readout is treated in [CN12](INDEPENDENT.md).

## CN9 · PROVED · Equal marginals, spectrum and excitation law

For integer $l\ge 2$ define $\sigma_{ab}$ on the span of levels $0,1,l,l+1$. Give those four levels diagonal probability $1/4$ each and set
$$
 \sigma_{0,l}=ia/4,\qquad \sigma_{1,l+1}=ib/4,\qquad a,b=\pm1,
$$
with conjugate entries below and all others zero. Each is the equal mixture of $(|0\rangle-ia|l\rangle)/\sqrt2$ and $(|1\rangle-ib|l+1\rangle)/\sqrt2$. It has spectrum $1/2,1/2,0,\ldots$, mean excitation $(l+1)/2$ and the same entire excitation distribution. There is no outcome label for the mixture. Real Hermite functions make the imaginary coherences invisible in the position density. Rotation by angle $\phi$ multiplies each off-diagonal contribution by a phase of frequency l, as follows by conjugating the ladder operators with $e^{-i\phi N}$. Every quadrature at integer multiples of $\pi/l$ therefore has the same complete law. All polynomial moments below order l agree by the ladder bandwidth. In particular for even $l\ge4$, both position and momentum laws match and $V=(l+2)I/2$. For $l=4$, our primary comparison, $\langle N\rangle=5/2$, $V=3I$, $C=7I/2$ and the physical ellipse area is $6\pi\hbar$. The rms scales and both smeared marginal observables on every probe match. The two devices share the same joint Gaussian **covariance benchmark**, not a joint Gaussian outcome law.

### Smoothed click law

Let $w=1+s$, $v=s/w$, $r=|y|$, $\phi=\arg(q+ip)$, $m=r^2/(2w^2)$. On a click, averaged over shifts,
$$
 m_{s,ab}(y)=\frac{e^{-r^2/(2w)}}{8\pi w}
 \left[P(m)-(-1)^l\left(aB(m)+bD(m)\right)\sin(l\phi)\right],
$$
$$
 \begin{aligned}
 P&=D_0+D_1+D_l+D_{l+1},&
 D_n&=\frac1{n!}\sum_{j=0}^n {n\choose j}^2 j!\,v^j m^{n-j},\\
 B&=\frac{2m^{l/2}}{\sqrt{l!}},&
 D&=B\,\frac{m+(l+1)v}{\sqrt{l+1}} .
 \end{aligned}
$$
Here $D_n$ denotes the diagonal polynomial and D without a subscript denotes the second interference term. Indeed each matrix element in the Husimi law is a Gaussian times $\bar z^j z^n/\sqrt{j!n!}$, with $z=(\theta_q-q+i(\theta_p-p))/\sqrt2$. Completing the square under the prior leaves complex Gaussian z of mean $-r e^{i\phi}/(\sqrt2 w)$ and circular variance v. A centred complex Gaussian has zero unequal moments and balanced moment $j!v^j$ by angular and radial integration. Expanding gives the displayed density, including the sign from $i z^l$. At zero shift width take $v=0$ for calibration. Positive s makes the convolved density strictly positive, even at its angular minimum.

## CN10 · PROVED · Strict comparison for every positive prior width

Set $A=e^{-r^2/(2w)}P/(8\pi w)$, $b_1=B/P$, $b_2=D/P$ and $d_\pm=b_1\pm b_2$. At every $r>0$, $0<b_1,b_2$ and $|d_-|<d_+<1$. Absorb the common angular sign by an angle shift. The click laws compared are $A(1-d_\pm\sin(l\phi))$. For $u(d)=\sqrt{1-d^2}$ set $F(d)=1/[u(d)(1+u(d))]$. The angle-averaged contribution to $J_s$ before multiplication by $2\pi r\,dr$ is
$$
 \frac{(A')^2}{A}+
 A\left[(d')^2 F(d)+\frac{l^2}{r^2}(1-u(d))\right]. \tag{5}
$$
In polar coordinates the radial cross term integrates to zero. The angular averages of $1/(1-d\sin)$, $\sin^2/(1-d\sin)$ and $d^2\cos^2/(1-d\sin)$ are respectively $1/u$, $F$ and $1-u$. For the first, shift sine to cosine and use the tangent half-angle to integrate $2/[(1-d)+(1+d)t^2]$ over the real line divided by $2\pi$. Polynomial division gives the others, including the continuous limit $F(0)=1/2$.

The radial gain alone need not have a definite sign. Since F increases with absolute d, its difference between the two radial terms inside the brackets is at least $4F(d_-)b_1'b_2'$. But
$$
 0\le (\log(b_2/b_1))'=\frac{2m}{r(m+(l+1)v)}\le 2/r,\qquad
 b_1'b_2'\ge-b_1 b_2/r^2
$$
by completing the square in the two log slopes. Write $u_\pm=u(d_\pm)$. The angular gain is
$$
 \frac{l^2}{r^2}(u_- -u_+)
 =\frac{4l^2 b_1b_2}{r^2(u_-+u_+)}
 \ge\frac{2l^2 b_1b_2}{r^2u_-}.
$$
This exceeds the possible radial penalty because $4F(d_-)\le4/u_-$ and $2l^2>4$. Thus (5) is strictly larger for the aligned signs **at every positive radius**. The total is finite by (2). Integrating and applying [CN3](RISK.md) proves
$$
 R_{++}(s)=R_{--}(s)<R_{+-}(s)=R_{-+}(s)
 \quad\text{for every }s>0,\ \eta>0.
$$
The equalities follow by reflection. The general-l extension was made after the four-level comparison. The requirement of equal Q and P calibrations and isotropic covariance is imposed at even $l\ge4$. Scaling both off-diagonal entries by the same fraction in $(0,1]$ preserves the proof. At zero fraction both seeds are diagonal and the separation is zero.

This pair allows nonlinear estimation to exploit correlations without changing the marginal histograms. For $s=1,\eta=4/5,l=4$, any optimal affine click estimator uses $2Y/9$ and the total affine risk is $2-16/45=1.64444\ldots$. A thermal seed at matched covariance has this minimum even for nonlinear rules. The free vacuum-seed optimum is 1.2 at a different energy. The advantage here concerns **fixed matched calibrations**, not that global bound.

## CN11 · NUMERICAL · Outward integration for the primary pair

[Code](checks/enclose8.py) · [Certificate](experiments/enclose8.txt) · [Independent posterior quadrature](INDEPENDENT.md)

For $l=4,\ s=1$ substitute $x=r^2/4$ so $m=x/2$, $v=1/2$, and write $B\pm D=x^2 L_\pm$ with $L_\pm=1/(2\sqrt{24})\pm(x+5)/(4\sqrt{120})$. Set $d=x^2L_\pm/P$ and $u=\sqrt{1-d^2}$. Then (5) gives
$$
 J_s=\int_0^\infty\frac{e^{-x}}{4P}\left[
 x(P'-P)^2+\frac{x((x^2L_\pm)'-dP')^2}{u(1+u)}
 +\frac{4x^3L_\pm^2}{1+u}\right]dx .
$$
Primes in this equation are x derivatives. The final term rationalizes $1-u$ so there is no division by x. The radial probability density in x is $e^{-x}P/4$.

- On [0,80] use 1,280 equal cells. For each integrand keep derivatives divided by factorials through order eight. Products are coefficient convolutions. For reciprocals and square roots solve respectively $fg=1$ and $g^2=f$ successively for each coefficient. All required positive denominators are checked on entire cells. Integrate even terms through order six at the midpoint. Taylor's remainder after degree seven lies between the interval endpoints for the eighth coefficient over the cell times the eighth power of the displacement. Odd moments cancel. The code uses signed integer endpoints scaled by $10^{60}$ and directed division, including integer square roots. The exponential advances by the alternating terms through degrees 31 and 32 at the negative half-step, propagated as an interval.
- The tail probability p uses $\int_{80}^\infty e^{-x}x^jdx=e^{-80}j!\sum_{i=0}^j80^i/i!$. The omitted score integral is nonnegative and at most $\sqrt{8p}$ by (2), conditional Jensen and Cauchy–Schwarz with $\mathbb E|\Theta|^4=8$. No score cutoff is imposed.

| Quantity per incident electron | Lower | Upper |
|---|---:|---:|
| Aligned risk | 1.6090089541599 | 1.6090089541601 |
| Opposed risk | 1.6266773677821 | 1.6266773677823 |
| Opposed minus aligned | 0.0176684136221 | 0.0176684136223 |

These are arithmetic enclosures for the exact model. The independently integrated posterior values agree within $10^{-7}$. The [finite-alphabet theorem](INDEPENDENT.md) establishes a distinct consequence without continuous storage.
