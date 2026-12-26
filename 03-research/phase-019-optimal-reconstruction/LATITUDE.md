# Least background compatible with optimal temporal precision

## Record check

12 December 2026. Read the [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [design amendment](DESIGN.md), [AT2 price](../phase-017-asymmetric-records/TEMPORAL.md), [angular allocation](../phase-015-spatial-scores/ALLOCATION.md), [RO2](OPTIMUM.md) and [literature review](bibliography/PRIORITY.md). The positive-part costs and the moment reduction are present separately in the record. Here the equality conditions decide which angular laws to price. This is a post-inspection consequence of the same design optimization. No general moment-problem priority is claimed.

## RT1 · PROVED · A two-moment lower boundary

Fix the temporal mean $m=a e$, $0<t\le t_0$ and visibility v in [RO2](OPTIMUM.md). Seek the least source-off probability for which its **unconstrained** coefficient is attained, still fixing the mean and visibility. By the equality conditions, every success has
$$
 p=m+b(xd+\xi y),\qquad x^2+\xi^2=1,\qquad Ex=E\xi=Ex\xi=0,\quad Ex^2=1/2.
$$
Here $E x^2$ means the raw second moment. For any distribution of x with these first two moments one may use equiprobable $\xi=\pm\sqrt{1-x^2}$. The projected AT2 lower bound depends only on x and the reflected implementation always attains it. Asymmetric implementations could be more expensive.

On this circle the two affine forms are $h=h_1(x+c)$ and $z=z_1(x-d_0)$, with $h_1,z_1>0$ and $0<c<1/2<d_0<1$ by [the interval check](experiments/precision.txt). Use
$$
 U=E(-x-c)_+,\quad V_+=E(x-d_0)_+,\qquad
 H=h_1(c+U),\quad Z=z_1 V_+ .
$$
For $-1\le x\le1$,
$$
 (x+c)(x-1)\le2(-x-c)_+,\qquad
 (x+c)(x-d_0)\le(1+d_0)(-x-c)_++(1+c)(x-d_0)_+ .
$$
Indeed on the middle intervals the products are nonpositive, and outside them one bounds the other factor by its extreme endpoint. Taking expectations gives
$$
 U\ge U_0=(1/2-c)/2,\qquad
 (1+d_0)U+(1+c)V_+\ge1/2-cd_0 .
$$
The lower boundary is the equality segment of the latter inequality between $U_0$ and $U_1=(1/2-cd_0)/(1+d_0)$. At the two ends take masses on $(-1,-c,1)$ and $(-1,-c,d_0)$ respectively. For three nodes the weights are
$$
 w_i=\frac{1/2+x_j x_k}{(x_i-x_j)(x_i-x_k)},\qquad \{i,j,k\}=\{1,2,3\}.
$$
These follow by evaluating the three quadratic Lagrange functions with moments $(1,0,1/2)$. All are positive since the middle numerator and denominator are negative and both outer ones are positive. The pointwise inequalities saturate as required. Mixing fills the segment. Beyond it the second endpoint is coordinatewise no more costly.

## RT2 · PROVED · Exact price and attainment for every yield

Write $W=\bar M-r_c H$, $S=\bar M-(r_c+u)H+uZ$. Use the calibrated $\bar\ell,\delta_A>0,\delta_B<0$ with $\delta_B+\delta_A/u<0$ from AT2. For given U and $V_+$, substitution of the optimal B load $\min(1,tW)$ into AT2 gives the price
$$
 t\bar\ell+\max\left\{
 \begin{aligned}
 &t\,[\delta_B\bar M+(\delta_A-r_c\delta_B)H],\\
 &\delta_B+\frac{\delta_A}{u}(1-t\bar M+t(r_c+u)H),\\
 &\delta_B+\delta_A tZ
 \end{aligned}\right\}. \tag{1}
$$
To see this, at B load $tW$ the A load is $tH$. At B load one the A lower bound is $\max(tZ,(1-t\bar M+t(r_c+u)H)/u)$. When $tW\le1$ the first branch dominates both others by the two price signs and $H\ge Z$. When $tW\ge1$ the second dominates the first. The second dominates the third precisely for $tS\le1$.

Expression (1) is nondecreasing in H and Z. On the segment RT1 the first two branches increase strictly, the third decreases strictly and S decreases strictly. Thus the exact minimum is (1) evaluated on the segment at
$$
 U(t)=
 \begin{cases}
 U_0 & t\le1/S(U_0),\\
 U_0+(U_1-U_0)\dfrac{S(U_0)-1/t}{S(U_0)-S(U_1)}
       & 1/S(U_0)<t<1/S(U_1),\\
 U_1 & t\ge1/S(U_1).
 \end{cases}
$$
RT1 and the AT2 mixtures give an explicit attaining rule. In the last range $Z=0$ and this coincides with the universal floor of RO3.

**Strict cost of precision at small t.** For $0<t\le0.26$ the first branch applies to every temporal law by AT2. Jensen gives $H\ge h_1c$, attainable by the constant direction $p=m$ with reflection. Every optimal-precision law instead has $H\ge h_1(c+U_0)>h_1 c$. At any strictly intermediate budget one can mix the constant law with a positive fraction of the optimal one, preserving the mean, null, and finite information in every direction. Report the mixture component only on success. Every admissible design at this budget falls short of the unconstrained precision, with a strict gap by compact attainment in [RR1–RR3](RISK.md). This proves a region with a real cost of precision. It does not give a closed formula for the suboptimal coefficient throughout that region.

## RT3 · NUMERICAL · Locations of the changes

[precision.py](checks/precision.py) encloses $c\simeq0.35698815$, $d_0\simeq0.92689769$, $U_0\simeq0.07150593$, $U_1\simeq0.08776206$. For the first endpoint the B load saturates at $1/W(U_0)\simeq0.27220700$. The minimizing moment starts moving at $1/S(U_0)\simeq0.30305295$ and reaches the other endpoint at $1/S(U_1)\simeq0.31614693$. These are center success probabilities. They depend on the calibrated parent and on the prescribed mean.
