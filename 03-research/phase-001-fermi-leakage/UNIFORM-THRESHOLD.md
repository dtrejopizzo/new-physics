# A uniform threshold for one-sided spectral weight

2026-12-12 · Route 001-2 · [Design](DESIGN.md)

## Record check

Read [001-1](../../05-meta-and-planning/ROUTES-INDEX.md) and searched the project and context for growing order, Hahn, Rodrigues, Gram polynomials, band edge and Chebyshev. The register contains a two-block counterexample at one trace. This is a different question about a joint limit and uses orthogonal polynomial witnesses of growing degree. The [screen](bibliography/SEARCH-2026-12-12.md) covers this formulation and the [Hahn normalization](../../00-references/approximation/). The polynomial construction was chosen after seeing the common denominator in [001-1](COHERENT-BANDS.md). The scaling test is unchanged.

## Theorem H2 — PROVED

For every sequence of integers $N\to\infty$, $W\ge1$ and $0\le p<W$, the worst-case filled weight on the [specified gates](DESIGN.md) obeys
$$
 D(N,W,p)\longrightarrow0
 \quad\Longleftrightarrow\quad
 \frac{W}{N(p+1)^2}\longrightarrow0 .
$$
This is a threshold for convergence. The constants below are deliberately coarse. No exact extremal value or detector precision is claimed.

## Uniform upper bound

By [R3](COHERENT-BANDS.md), $c$ annihilates all polynomials of degree below p on $j=0,\ldots,W-1$. For $p\ge1$, $a=N+x$ and $x\ge0$, form
$$
 R(j)=\frac{T_p(1-2j/W)}{T_p(1+2a/W)} .
$$
Here $T_p$ is the ordinary Chebyshev polynomial, defined by $T_p(\cos t)=\cos(pt)$. The cosine recurrence also gives $T_p(\cosh t)=\cosh(pt)$. For $t\ge0$, $\sinh(pt/2)\ge p\sinh(t/2)$ by convexity. Hence $T_p(1+u)\ge1+p^2u$ for $u\ge0$. Since $R(-a)=1$, $(1-R(j))/(a+j)$ is a polynomial of degree at most $p-1$. Subtract it from the resolvent. By Cauchy–Schwarz,
$$
 |S_c(a)|^2\le
 \frac{\sum_{j=0}^{W-1}(a+j)^{-2}}{(1+2p^2a/W)^2}
 \le \frac{W^2}{2p^4a^3}.
$$
The sum is at most $a^{-2}+\int_0^\infty(a+t)^{-2}dt\le2/a$. Integrating (1) of R3 gives
$$
 D\le\frac{W^2}{4\pi^2p^4N^2}\qquad(p\ge1). \tag{3}
$$
Use (2) of R4 for $p=0$. Since $(p+1)/p\le2$ for $p\ge1$, this also handles sequences alternating between zero and positive orders.

## Lemma — positive resolvent coefficients

Write $\Delta f(j)=f(j+1)-f(j)$. For $1\le k<W$ set
$$
 B_k(l)=\binom{l}{k}\binom{W-1-l+k}{k}
 \quad(k\le l\le W-1),\qquad Q_k(j)=\Delta^k B_k(j)
$$
with $B_k$ zero elsewhere on the integers. The support of $Q_k$ is inside $[0,W-1]$. On that grid it agrees with a polynomial of degree k since the binomial polynomials already vanish on the omitted edges $0,\ldots,k-1$ and $W,\ldots,W+k-1$. Its leading coefficient is $(-1)^k(2k)!/(k!)^3$ by differencing the leading term of $B_k$.

Shifting the finite sums gives
$$
 \sum_{j=0}^{W-1} Q_k(j) f(j)
 =(-1)^k\sum_{m=0}^{W-1-k} B_k(m+k)\Delta^k f(m). \tag{4}
$$
Thus $Q_k$ annihilates lower degrees. Taking $f=Q_k$ on the grid,
$$
 \|Q_k\|_2^2=\binom{2k}{k}\binom{W+k}{2k+1}
 =\frac{W\prod_{s=1}^k(W^2-s^2)}{(2k+1)(k!)^2}
 \le \frac{W^{2k+1}}{(2k+1)(k!)^2}.
$$
Indeed $\sum_m B_k(m+k)$ counts subsets of size $2k+1$ in $0,\ldots,W+k-1$ by their middle element $m+k$. The $q_k=Q_k/\|Q_k\|_2$ are orthonormal. For $f(j)=1/(a+j)$, induction gives $\Delta^k f(m)=(-1)^k k!/\prod_{i=0}^k(a+m+i)$. In (4) all contributions therefore have the same sign. Expanding the binomials and using the norm bound yields
$$
 S_{q_k}(a)\ge\sqrt{\frac{2k+1}{W}}
 \sum_{m=0}^{W-1-k}\frac{1}{a+m}
 \prod_{i=1}^k
 \left(\frac{m+i}{a+m+i}\right)
 \left(1-\frac{m+i}{W}\right). \tag{5}
$$

## Uniform lower witness

If the ratio in H2 fails to tend to zero, pass to a subsequence with $W\ge\delta N(p+1)^2$ for a fixed $0<\delta\le1$. Take $\delta N\ge256$, $b=\delta/64$ and $K=\lceil\sqrt{W/(\delta N)}\rceil$. Then
$$
 K\ge p+1,\qquad \delta NK^2/4\le W\le\delta NK^2.
$$
For each $K\le k<2K$ we have $k<W$. In (5) keep only integers $bkN\le m\le2bkN$ and fix $N\le a\le2N$. There are at least $bkN/2$ such integers since $bN\ge4$. They lie in the summation range because
$$
 m+k\le3bkN,\quad (m+k)/W\le24b/(\delta K)\le3/8,\quad
 k(m+k)/W\le48b/\delta=3/4.
$$
Using $\log(1+y)\le y$ and $\log(1-y)\ge-2y$ for $0\le y\le1/2$ in the second inequality, the first product in (5) is at least $\exp(-ka/m)\ge e^{-2/b}$ and the second at least $\exp(-2k(m+k)/W)\ge e^{-3/2}$. Since $a+m\le4kN$, define $C_\delta=(b/8)e^{-2/b-3/2}>0$. We obtain
$$
 S_{q_k}(a)\ge C_\delta\sqrt{2K/W}.
$$
Now take $c=K^{-1/2}\sum_{k=K}^{2K-1}q_k$. It has norm one and annihilates every required moment. Its transform on the whole strip has
$S_c(N+x)\ge C_\delta K\sqrt{2/W}$ for $0\le x\le N$. The integral in R3 is bounded below by
$$
 \ell(g)\ \ge\ \frac{C_\delta^2 NK^2}{\pi^2 W}
 \ \ge\ \frac{C_\delta^2}{\pi^2\delta}>0 .
$$
This contradicts uniform suppression on the subsequence and proves necessity. The exponential here is an exact real number. Evaluating it in machine arithmetic can underflow.

## Corollaries and scope

- **PROVED H1.** At fixed p, suppression is equivalent to $W=o(N)$. At $p=W-1$ the ratio is $1/(NW)$, so even the one-dimensional allowed class is covered.
- **PROVED R8.** For $p\to\infty$, $W=N(p+1)$ gives suppression despite nonvanishing $W/[N(p+1)]$. Taking $W=N(p+1)^2$ rules out suppression by diverging order alone.
- **PROVED R9.** The witness has at least one vanishing trace even for $p=0$. By [R6](COHERENT-BANDS.md) its root mean square energy is bounded by $h(N+W-1)/T$. At fixed $N/T$ this bound grows when $W/N$ diverges. Choosing $T=(N+W)/\nu_*$ caps it by $h\nu_*$ but brings the lowest label towards the edge in that regime. The theorem does not fix both resources simultaneously. Route 001-1 supplies the separate fixed-scale obstruction.
- **OPEN P1.** The Fourier estimate itself needs no fermionic statistics. To establish an electron-specific bound one must connect an actual instrument, the many-body reference and an estimation loss. No conclusion on novelty, hardware, optimal risk or a universal kinematic principle follows.
