# An arithmetic distinction between two calibration classes

## Record check

2026-12-12. [Design amendment](DESIGN.md), [TA5–7](EXACT-RESOLUTION.md) and [search review](bibliography/RESOLUTION-REVIEW.md). Unlike the universal comparison, the integer-covariant class permits gaps in the required zeros of the error characteristic function. Lattice moments, compactly supported characteristic functions and arithmetic tests in the pointwise Turán problem have precedents. The particular comparison here remains DERIVED.

## TA14 · PROVED · classification of equality of the two prices

Write $r=w/T$, $a=1-r$. Measure additive error in cells, $X=Z/\Delta$ with $\Delta=h/T$. After centering, let $v(r)$ denote the minimum of $\mathbb E X^2$ subject to
$$
 \varphi(t)=\mathbb E e^{-2\pi i t X}=0
 \quad\text{if } |t-m|\le r,\quad m\in\mathbb Z\setminus\{0\}.
$$
This is exactly TA6 including endpoints by continuity. Centering and subsequent reflection averaging preserve feasibility and centered cost. TA7 gives an upper bound $1/(4a^2)$, the optimum for the larger measurement class. A minimizer exists. A sequence of centered feasible laws of bounded second moments is tight by the tail bound. A weakly convergent subsequence exists, retains its zero mean by uniform integrability of the first moment, retains every characteristic zero by weak convergence and cannot increase the limiting lower cost by truncating the square.

For $0<r<1$ the two minima are equal **exactly** at
$$
 r\ge1/2\qquad\text{or}\qquad r=r_p=\frac{p}{2p+1},\quad p=1,2,\ldots .
$$
On every intervening interval, including $r_0=0$ as a left endpoint,
$$
 r_p<r<r_{p+1}
 \quad\Longrightarrow\quad
 \frac{1}{4(1-r_p)^2}<v(r)<\frac{1}{4(1-r)^2}.
$$
These bounds characterize when changing the allowed measurement class strictly changes the optimal erasure price. They do not evaluate every intermediate optimum in closed form.

### Lower bound from a second lattice

The case $r\ge1/2$ is TA6. Otherwise choose the largest p with $r_p\le r$. Put $b=1-r_p=(p+1)/(2p+1)$. Every nonzero multiple jb is within $r_p$ of a nonzero integer, since residues have denominator $2p+1$ and $b>1/2$. Hence $\varphi,\varphi',\varphi''$ vanish at every such point. At a closed endpoint this uses the continuity of both derivatives from the finite second moment, and vanishing on the adjacent open interval.

For $Y=bX$ and $U=Y\bmod 1$ these identities say that U is uniform and
$$
 \mathbb E[Y\mid U]=0,\qquad \mathbb E[Y^2\mid U]=b^2\mathbb E X^2.
$$
Indeed the finite signed measures weighted by $1,Y,Y^2$ have zero nonconstant Fourier coefficients on the circle. At $U=u$, $(Y-u)(Y-u+1)$ is nonnegative as a product of consecutive integers. Thus $b^2\mathbb E X^2\ge u(1-u)$ almost everywhere and hence at least $1/4$. For $r=r_p$ this meets the upper bound.

If $r>r_p$, take $z=(r-r_p)/(2b)>0$. Around every nonzero integer the characteristic function of Y vanishes up to and including distance $2z$. In particular
$$
 F(Y)=(\cos(2\pi zY)-\cos(\pi z))^2
$$
has constant conditional expectation given U. Its only frequencies are $0,\pm z,\pm2z$, so every nonconstant integer Fourier coefficient of its residue-weighted measure vanishes. Write $V=\mathbb E Y^2$. When $|U-1/2|<\delta$ one has $|Y|\ge1/2-\delta$. The conditional mean of $(|Y|-1/2)^2$ on that event is therefore at most $V-1/4+\delta$. The Lipschitz estimate and then $\delta\downarrow0$ give $\mathbb E F\le (2\pi z)^2(V-1/4)$.

On the event that U is within $\delta$ of zero on the circle, either $|Y|\le\delta$ or $|Y|\ge1-\delta$. The latter has conditional probability at most $V/(1-\delta)^2$ by the same second-moment identity. Letting $\delta\downarrow0$ gives $\mathbb E F\ge(1-V)(1-\cos(\pi z))^2$. Consequently, for $C=[(1-\cos(\pi z))/(2\pi z)]^2>0$,
$$
 b^2 v(r)\ge\frac{1/4+C}{1+C}>1/4 .
$$
The bound is explicit. It uses no fourth moment of the unknown error.

### Strict upper improvement away from the exceptional ratios

For $r<1/2$ outside the listed ratios there is an integer $k\ge2$ with $\operatorname{dist}(ka,\mathbb Z)>r$. For irrational r the multiples are dense modulo one (arbitrarily small nonzero steps follow by pigeonholing, then take their multiples). For reduced $r=c/q$ outside the list, $q\ge2c+2$ and the grid contains the interior residue $(c+1)/q\in(r,1-r)$. The first multiple is excluded since its distance is exactly r.

Let $0<d<\min(a,\operatorname{dist}(ka,\mathbb Z)-r)$. The dimensionless density of the TA7 law for length l in units of T is
$$
 f_l(x)=\frac{4l(1+\cos(2\pi l x))}{\pi^2(1-4l^2x^2)^2}
$$
with removable values defined continuously, by transforming the normalized half cosine. Its characteristic support is $[-l,l]$, it is even, and its variance is $1/(4l^2)$. Use
$$
 H(x)=f_d(x)\,[1-(-1)^k\cos(2\pi ka x)].
$$
This is nonnegative. Its additional characteristic bumps lie within d of $\pm ka$, away from both zero and every forbidden interval. Consequently H has unit mass, zero mean and variance $1/(4d^2)$, and obeys TA6. The sign in the bracket ensures H vanishes at all zeros of $f_a$.

For clarity a global domination bound follows from
$1-(-1)^k\cos(kz)\le k^2(1+\cos z)$ by putting $z=\pi+u$ and bounding $|\sin(ku/2)|$ by $k|\sin(u/2)|$. On $|x|\le1/d$, Cauchy–Schwarz on the time support gives $f_d\le d$, and $|1-4a^2x^2|\le4a^2/d^2$. On $|x|>1/d$, $f_d\le8/(9\pi^2 d^3 x^4)$. Substitution gives everywhere
$$
 H\le 40\, k^2(a/d)^3 f_a
$$
since $4\pi^2<40$ and $32/9<40$. Thus for $0<\epsilon<[40 k^2(a/d)^3]^{-1}$ the law
$$
 \frac{f_a-\epsilon H}{1-\epsilon}
$$
is feasible. Its variance $(1/(4a^2)-\epsilon/(4d^2))/(1-\epsilon)$ is strictly smaller than $1/(4a^2)$. This proves the dichotomy. The subtraction is a construction of a positive density. An implementation would sample this density directly.

### TA14a · PROVED · equal price with different minimizers

For an exceptional ratio $r=r_p$ with $p\ge1$, the centered optimizer in TA6 is **not unique**, even though its price matches TA7. Take $k=2p+1$, $ka=p+1$, $s=p+5/2$ and $0<d<1/2-r$. Define
$$
 H_0(x)=f_d(x)\cos(2\pi s x)\,[1+\cos(2\pi ka x)] .
$$
All six characteristic bumps are centered at half-integers $\pm s,\pm(s+ka),\pm(s-ka)$, clear of the forbidden intervals and of zero. Thus mass and first two moments of this signed function are zero. As k is odd, its absolute value is bounded by the previous H with the same k and d, so the same domination estimate applies (it used only $d<a$). Both $f_a\pm\epsilon H_0$ for sufficiently small positive $\epsilon$ are feasible centered minimizers. They differ near zero. This also shows why equality of optimized variances does not identify the optimal kernel.

## TA15 · PROVED · a variational description between the exceptional ratios

Enumerate a countable dense set $t_i$ in the union of the forbidden intervals. The following exact increasing lower hierarchy specifies the value even without a closed form:
$$
 v(r)=\lim_{n\to\infty}\sup_{c\in\mathbb R^n}
 \inf_{x\in\mathbb R}\left(x^2+\sum_{i=1}^n c_i\cos(2\pi t_i x)\right).
$$
Indeed restrict to even probability laws. In the finite problem the set of pairs of cosine moments and a real upper bound on the second moment is closed and convex. Closedness follows by tightness, bounded continuous moment tests and lower semicontinuity as above. A point $(0,u)$ below its optimal section is strictly separable from this set. The coefficient on the cost coordinate in the infimum over the set is nonnegative by upward closure and strictly positive since a law with all zero specified moments exists. Normalize it to one. The infimum over laws equals the infimum over symmetric point pairs, giving a certificate above u. Taking expectations proves the reverse inequality. Finite minimizers have a uniform moment bound by TA7. Extracting a weak limit along increasing n enforces all countably many constraints and then all by continuity. This proves convergence without a rate.

## TA15a · PROVED · an explicit improvement at one quarter

A stronger witness than the initial quarter example uses equality at the allowed support edge. Put $c=d/a$, $u=2\pi d |x|$. By the same trigonometric inequality, the ratio $H/f_a$ is at most
$$
 k^2 c^{-3}(1+\cos u)\left(\frac{\pi^2 c^2-u^2}{\pi^2-u^2}\right)^2
 \le 2 k^2 c^{-3}(1+\pi/2)^2<14 k^2 c^{-3}.
$$
Indeed use $|\cos(u/2)|\le\min(1,|\pi-u|/2)$ after writing the ratio inside the square as $1-\pi^2(1-c^2)/(\pi^2-u^2)$. Limits cover removable points. At $r=1/4$ take $k=2,d=1/4$. Touching the forbidden boundaries is allowed since the bumps vanish at their endpoints. With $\epsilon=c^3/(14k^2)=1/1512$ the achievable variance divided by the universal optimum is $1503/1511$. This analytic improvement followed the conservative example below.

## TA16 · NUMERICAL · finite controls

For $r=1/4$ choose $k=2,d=1/8$ and $\epsilon=1/40000$. The price is strictly below the universal one. At $r=1/3$ the universal and integer-covariant prices agree. See the [rational checks and crossover calculation](checks/resolution.py) and [output](experiments/resolution.txt). Exact equality for the second ratio is an analytic statement in TA14. The examples are not fits or device predictions.
