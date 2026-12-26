# Endpoint tests for stationary and retained modes

12 December 2026. [Phase design](DESIGN.md) and [Paper 02](../../04-papers/02-optimal-capture-modes/main.pdf), Appendices A–B.

## Record check

Read the [route register](../../05-meta-and-planning/ROUTES-INDEX.md), [claim ledger](../../05-meta-and-planning/CLAIMS.md), [state](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) and [goal](../../05-meta-and-planning/05-GOAL.md). Searched project and context for endpoint, conjugation, stationary and real-plane tests. Route 004-9 allows reopening with the new switching constraint. [The interval references](../phase-004-global-modes/bibliography/) and [phase 005 screen](bibliography/) give the background. Boundedness of the ideal profiles in G11 does not decide their zero traces. The following tests are specific to the two prescribed inputs and make no priority claim.

## Plan before computation

Test whether the right-edge polynomial factor of $(q-A)^{-1}b_1$ can vanish for $q\ge 5/4$. Strip the scalar normalization and the phase predicted by G11. Use exact integer recurrence for the translated monomials, rational approximations to the profiles through degree 70 and interval Horner evaluation on 128 equal closed subintervals of $[0,13/50]$ for the translation parameter. Bound all profile and series tails by $10^{-14}$ in that factor. Require a certified modulus above $10^{-8}$ throughout. Compare at zero with the exact endpoint value of $b_1$. Prove non-retention separately by the endpoint of the two normalized signal lines. As a comparison for real receiver planes, enclose the sum of the two singular values of the overlap of $S$ with its ordinary pointwise conjugate to width below $10^{-9}$ using rational Gram and bilinear integrals. Use no random inputs or external packages. Any failed criterion leaves its test open unless separately resolved and documented.

## Notation

Use $y=2s-1=2t/T$, normalized measure $dy/2$, and $\gamma=21/20$. The two analytic profiles before Gram–Schmidt are
$$
 b_j(y)=\int_{-1}^{1}\cos(\pi j v/2)e^{-i\pi(v+\gamma)y}\,dv,\qquad j=1,3 .
$$
As in [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), $A$ is the bounded compression of the negative-frequency projection with positive-sign line Fourier transform. Write $S=\mathrm{span}\{b_1,b_3\}$, $P$ for its orthogonal projection, $e=(\alpha+i\zeta)/\sqrt2$ and $v=(\alpha-i\zeta)/\sqrt2$ in the real-coefficient Gram–Schmidt basis $(\alpha,\zeta)$ of these two profiles. In the remainder v denotes the signal mode, except when used as a dummy integration variable. The physical profiles have an additional factor $T^{-1/2}$. The affine coordinate change and that constant leave the zero-trace question unchanged. In one dimension $H^1$ functions on a bounded interval have absolutely continuous representatives, and $H^1_0$ imposes both zero endpoint values.

## Proposition EP1 — PROVED. No retained line

At either endpoint,
$$
 |b_1(\pm1)|=\left|\operatorname{sinc}(1-1/2)+\operatorname{sinc}(1+1/2)\right|=\frac4{3\pi},
 \qquad \operatorname{sinc}(x)=\frac{\sin(\pi x)}{\pi x}.
$$
Indeed the integrand splits into two exponentials times the common carrier. After removal of this carrier, both normalized basis functions are real even functions. Thus $|e|^2=|v|^2=(|\alpha|^2+|\zeta|^2)/2$. The raw norm $\|b_1\|\le1$ follows from aperture restriction of the normalized orbital on the line. Both endpoint squared moduli are therefore at least $8/(9\pi^2)$. No plane contained in $H^1_0$ contains either of the two ideal lines. The ideal retained benchmark remains well defined in the larger aperture space.

## The right resolvent edge

Let $q\ge5/4$ and put
$$
 \sigma=\frac1{2\pi}\log\frac{q}{q-1},\qquad x=\log\frac{1+y}{1-y}.
$$
Then $0<\sigma\le\log(5)/(2\pi)<13/50$. The last strict inequality is checked by summing ten positive terms of the exponential with a rational lower bound for $\pi$. For a scalar $z$ in the open unit disc define
$$
 \sum_{l\ge0} d_l(\sigma) z^l=\exp[-2\sigma\arctan z],\qquad
 T_n(y,\sigma)=\sum_{l=0}^n d_l(\sigma)(-iy)^{n-l}.
$$
Write $b_j(y)=\sum_{n\ge0}a_{jn}(-iy)^n$. [G11](../phase-004-global-modes/ELECTRONIC-TEST.md) with $c=q,b=-1$ gives
$$
 (qI-A)^{-1}b_1(y)=\frac{e^{i\sigma x}}{\sqrt{q(q-1)}}P_1(y,\sigma),
 \qquad P_1(y,\sigma)=\sum_{n\ge0}a_{1n}T_n(y,\sigma).
$$
The phase is defined on the open interval. The factor $P_1$ extends continuously to the closed interval. Indeed $|a_{jn}|\le 2\cdot 7^n/n!$ by direct integration of the exponential series. On $|z|=1/2$, the arctangent series gives $|\arctan z|\le\operatorname{atanh}(1/2)<2/3$. Cauchy's estimate and $2(13/50)(2/3)<1/2$ imply $|d_l|\le2\cdot 2^l$, hence $|T_n(y,\sigma)|\le4\cdot2^n$ uniformly on $|y|\le1$ and the entire tested shift interval. The resulting factorial majorant is summable. This uniform convergence also identifies the series with the bounded resolvent acting on the $L^2$ limit.

The endpoint generating function is $\exp[-2\sigma\arctan z]/(1+iz)$. Multiplying its logarithmic derivative by $1+z^2$ gives $-2\sigma-i-z$. Thus for $R_n=n!T_n(1,\sigma)$,
$$
 R_{-1}=0,\quad R_0=1,\quad R_{n+1}=-(2\sigma+i)R_n-n^2 R_{n-1}.
$$
Both real and imaginary coefficient lists are integers.

## Proposition EP2 — NUMERICAL. Uniform edge and overlap enclosures

The reviewed [certificate](checks/endpoint.py) supplies these [outward bounds](experiments/endpoint.txt).

| Quantity | Bound |
|---|---:|
| $\lvert P_1(1,0)\rvert$ | $[0.424413181578,0.424413181579]$ |
| $\inf_{0\le\sigma\le13/50}\lvert P_1(1,\sigma)\rvert$ | $\ge0.240256981295$ |
| $d$ | $[0.377995486474,0.377995486475]$ |
| Singular-value sum $\sigma_1+\sigma_2$ of the conjugate-space overlap | $[0.659179844661,0.659179844662]$ |

Here the two subscripted singular values refer to the overlap matrix below. They are independent of the shift variable. The endpoint test encloses the whole parameter interval. The value at zero agrees with EP1, and d agrees with the [independent spectral calculation](../phase-004-global-modes/experiments/certificate.txt).

### Rational error bounds

Take $N=70$, $P_\pi$ the 40-decimal truncation of $\pi$ and $\delta=10^{-40}$. The [Machin bound of phase 003](../phase-003-fermionic-readout/ENCLOSURE.md) is checked anew to give $P_\pi<\pi<P_\pi+\delta$. The code substitutes $P_\pi$ in each profile, expands the cosine through degree 68 and integrates polynomial moments exactly. Each coefficient is rounded downward to a multiple of $10^{-44}$. With $E=3\delta/2+5^{70}/70!$ the resulting $\widetilde a_{jn}$ obey
$$
 |a_{jn}-\widetilde a_{jn}|\le 2(E+n\delta/3)7^n/n!+10^{-44},\qquad 0\le n\le N.
$$
The cosine has the same Taylor polynomial through degree 69, with argument bounded in modulus by 5. The mean value theorem for $\pi^n$ gives the relative bound $n\delta/3$ since $\pi>3$. The factor 2 is the integration length.

In the unweighted profiles take $(r,M,J)=(7,2,N+1)$. In the endpoint sum take $(14,8,4\cdot2^{N+1})$ by the Cauchy bound. The corresponding total error is at most
$$
 M(E+r\delta/3)3^r + J\,10^{-44}
 +\frac{M r^{N+1}}{(N+1)!}\frac1{1-r/(N+2)} .
$$
The first term sums the coefficient errors using $e^r<3^r$. The last term dominates the omitted factorial tail by a geometric series. The program checks this expression is below $10^{-30}$ in the first case and $10^{-14}$ in the second. It accumulates $\sum_{n\le N}\widetilde a_{1n}R_n/n!$ with common denominator $10^{44}N!$. On each of 128 closed panels with endpoints $13k/(50\cdot128)$ it applies interval Horner arithmetic to the two components. The Euclidean distance of the resulting rectangle from the origin gives a lower bound, reduced by the endpoint error before taking the minimum. Rational square roots are bounded by integer square roots on a $10^{-25}$ grid. Displayed bounds round outward to 12 decimal places.

### Ordinary conjugate overlap

Write $J_b=[b_1,b_3]$ and use the two real symmetric matrices $G=J_b^*J_b$ and $L=J_b^*\overline{J_b}$. The bar means pointwise complex conjugation in the time representation, without time reversal. Reality follows from conjugate reflection of each raw profile. For raw powers $(-iy)^m,(-iy)^n$, odd total degree integrates to zero. For even degree the contribution to G is $(-1)^{(m-n)/2}/(m+n+1)$ and to L it is $(-1)^{(m+n)/2}/(m+n+1)$. Raw profile errors give an entrywise padding $3\cdot10^{-30}$ by Cauchy–Schwarz, since each true norm is at most one. In particular $d=\sqrt{\det G}$.

The two orthonormal frames $J_b G^{-1/2}$ and $\overline{J_b} G^{-1/2}$ have overlap matrix $G^{-1/2} L G^{-1/2}$. This real symmetric matrix is similar to $G^{-1}L$. If the latter has trace $a$ and determinant $b$, the square of the sum of the singular values of the **symmetric overlap matrix** is $a^2+4\max(0,-b)$ by its two real eigenvalues. Only the trace and determinant are transferred by similarity. All operations on the two-by-two matrices use rational interval endpoints.

## Proposition EP3 — PROVED using EP2. Obstruction for the right pole

For every finite $q\ge 5/4$, the function $(qI-A)^{-1}b_1$ fails to belong to $H^1_0$. Indeed the interior representative is continuous and its modulus tends to
$$
 \frac{|P_1(1,\sigma)|}{\sqrt{q(q-1)}}\ \ge\ \frac{0.240256981295}{\sqrt{q(q-1)}}>0
$$
at the right edge. Any continuous representative must coincide on the open interval. In fact for finite $q$ the phase winds without limit and two sequences with $\sigma x=2\pi n$ and $\sigma x=(2n+1)\pi$ give distinct limiting values. The function is therefore outside $H^1$ itself. No uniform positive lower bound for the normalized modulus as $q\to\infty$ is asserted.

## Proposition EP4 — PROVED using EP2. Real-plane exclusion

At $\eta=4/5$, every two-plane invariant under ordinary pointwise conjugation scores at most $\eta d$ in total variation. The plane may use any complex orthonormal measurement basis. Let $\Pi$ denote its orthogonal projector. Let $t,-u$ be the eigenvalues of its compression of $D=P_e-P_v$, and $x,y$ corresponding orthonormal eigenvectors. Write $a=t+u$. The triangle inequality for the trace norm gives $a\le\operatorname{tr}(\Pi P)$. Since $\bar\Pi=\Pi$,
$$
 \operatorname{tr}(\Pi P)=\tfrac12\operatorname{tr}[\Pi(P+\bar P)]
 \le1+(\sigma_1+\sigma_2)/2\le1.329589922331 .
$$
Indeed the nonzero eigenvalues of $P+\bar P$ are those of the Gram matrix of the two concatenated orthonormal frames, excluding zeros. Its diagonal blocks are identities and its off-diagonal block has singular values $\sigma_1,\sigma_2$, giving the eigenvalues $1\pm\sigma_i$. The trace of a rank-two compression is at most the sum of the two largest eigenvalues by expansion in an eigenbasis.

Ordinary conjugation swaps the two frequency half-lines. The zero-frequency set has measure zero, so $\bar A=I-A$ and $\operatorname{tr}(\Pi A)=1$. For $c_x=\langle x,Cx\rangle$ and $c_y=\langle y,Cy\rangle$, positivity of the two rank-one excess terms in $K_\pm=A+|u_\pm\rangle\langle u_\pm|$ gives $c_x+c_y\ge1+da/2$ by taking the two diagonal differences separately. The contraction $K_+\le I$ gives $c_x\le1-dt/2$. Writing $j=\eta(t c_y-u c_x)$ gives
$$
 t-j=t-\eta t(c_x+c_y)+\eta a c_x\le t+\eta u-\eta dat .
$$
Exchanging the roles of $x,y$ and the labels yields $u+j\le u+\eta t-\eta dau$. For $a\le1$ both expressions are at most one. For $1<a<1.33$ the first bound is decreasing in t at fixed a since $1-\eta-\eta da<0$. Use $t\ge a-1$ and $d>0.3779$ to bound it above by
$$
 a-1+\eta -\eta(0.3779)a(a-1).
$$
This polynomial is increasing on $[1,1.33]$ and is below one even at 1.33. The same reasoning applies to the other branch. The remaining normalized alternatives $t,u$ are already at most one. The [four-branch formula](../phase-004-global-modes/GLOBAL-THEOREM.md) proves the claim. Ordinary conjugation here differs from the conjugate reflection symmetry of the source.

## Reproduction

Run from this phase directory with isolated CPython and its standard library.

```sh
python3 -I -S -B -W error checks/endpoint.py
```

The two local runs agreed, including all margins in the pre-computation plan. The [stored output](experiments/endpoint.txt) uses dimensionless profiles. There are no stochastic, fitted or empirical inputs.
