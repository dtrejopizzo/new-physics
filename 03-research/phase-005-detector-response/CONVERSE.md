# A derivative dual bound against the entire aperture

## Record check

12 December 2026. [Design and failed tests](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [background](bibliography/), [Paper 02 §5](../../04-papers/02-optimal-capture-modes/main.tex). The project search for derivative price, dual test, curvature, resolvent and tail located the unpriced G5 residual test. What follows changes both the optimization and the test. The Hilbert space of competitors is never truncated.

## DR11 · PROVED · A lower certificate for B

Use the [G5 notation](../phase-004-global-modes/GLOBAL-BOUNDS.md). Write $S_0=[e,v]$, $J_z=\mathrm{diag}(1,-1)$. For a successful plane with optimized score at least a, take $1<f\le(2a-1)/(\eta d)$. By reflection if needed (preserving **B**) its graph satisfies $\Phi_f\ge0$. Take a trial graph $Y=S_0+X$ with N finite sine harmonics, $X=[h,k]$, Gram $G=Y^*Y=I+M$, $M_{11}=H,M_{22}=K,M_{12}=w$. Set $s=\sqrt{(2+H+K)^2-4|w|^2}$, $\ell=(2+H+K-s)/2$, $v_0=\det M$. Its threshold value is
$$
 \Phi=1+K-\ell+\eta[(Y^*AY)_{11}-(Y^*AY)_{22}]-f\det G .
$$
Use a competitor $Y+U$, $S_0^*U=0$, $G_U=(Y+U)^*(Y+U)$. Write $B_0=\operatorname{tr}(G^{-1}Y'^*Y')$ with all column products integrated. Fix a dual scale $0\le\rho\le1$. The G5 argument minorizes the determinant by
$$
 \|(h+U_1)\wedge(k+U_2)\|^2
 \ge 2\rho\,\Re\langle h\wedge k,(h+U_1)\wedge(k+U_2)\rangle-\rho^2 v_0 .
$$
The omitted square is nonnegative. Relative to G5 this adds $f(1-\rho)^2v_0$ to the upper constant, changes the derivative of the determinant by a factor $\rho$ and bounds its mixed remainder by $2f\rho\sqrt{v_0}\|U_1\|\|U_2\|$. The convex tangent for $\ell$ is unchanged. Put
$$
 D_0=\mathrm{diag}(f,f-1)+f\rho\,\mathrm{adj}(M)+
 s^{-1}\begin{pmatrix}-\ell&w\\\bar w&-\ell\end{pmatrix}.
$$
Thus the linear term in the upper bound on $\Phi_f(X+U)$ is twice the real Hilbert–Schmidt pairing of U with $\eta AYJ_z-YD_0$, using $S_0^*U=0$.

For a derivative test field V and multiplier $\lambda>0$, completing the square gives
$$
 B(Y+U)\ge2\Re\langle Y'+U',V\rangle-\operatorname{tr}(G_U V^*V).
$$
Use $V_l=Y'G^{-1}$ and $S=V_l^*V_l$. The bound at $U=0$ is exact with this test alone. Integrate by parts against zero traces. Before the high-frequency correction, the residual in $\Phi_f-\lambda B$ is
$$
 R=\eta AYJ_z-YD_0+\lambda(V_l'+YS)-S_0L .
$$
Any constant matrix L works because $S_0^*U=0$. Choose L as $Y^*$ times the first three terms since $Y^*S_0=I$.

Let $R_n$ be sine rows. Add to $V_l$ the field $V_h$ whose normalized cosine rows are $R_n/(\lambda n\pi)$ for $n>N$ and zero otherwise. It is $H^1$ by Parseval, satisfies $\lambda V_h'=-P_{>N}R$ and is orthogonal to $V_l$ columnwise. The high linear residual cancels exactly. With
$$
 z\ \ge\ \sum_{n>N}\frac{\|R_n\|^2}{\lambda (n\pi)^2},
$$
we have $\lambda V_h^*V_h\le zI$. The added cost is bounded by $z\,\mathrm{tr}(G_U)$, giving a constant $z\,\mathrm{tr}G$, linear addition $zX$ and quadratic allowance $zI$. For the linear term one must retain the high part of X **or use $zY$**, since U is orthogonal to the signal.

### Accounting for the projected residual

The rejected run used the low coefficients of $P_{\le N}R+z(Y-S_0)$. Its omitted part was $-zP_{>N}S_0$. The accepted code uses $P_{\le N}R+zY$ throughout. Its high part vanishes exactly.

Let x,y be the norms of those two final residual columns. Define
$$
 a_1=f-\eta-\ell/s-\lambda S_{11}-z,\quad
 a_2=f-1-\ell/s-\lambda S_{22}-z,\quad
 c=|w|/s+f\rho\sqrt{v_0}+\lambda |S_{12}|.
$$
When $a_1>0$ and $a_1a_2>c^2$, maximize the remaining concave quadratic in $(\|U_1\|,\|U_2\|)$ by completing its square. Using the target condition gives
$$
 B(Y+U)\ge B_0-\frac{1}{\lambda}
 \left[\Phi+f(1-\rho)^2v_0+z\,\operatorname{tr}G+
 \frac{a_2x^2+a_1y^2+2cxy}{a_1a_2-c^2}\right].
$$
This bound holds for both decision orientations. Apply the [orientation-independent conversion DR3](CAPTURE.md) only after bounding B.

## Computing the dual tail

The [program](checks/converse.py) uses N = 160. Above N only $\eta AYJ_z-S_0L$ contributes to R. For $161\le n\le1280$ compute these coefficients by the [sine formula](PULSES.md) and the profile moment recurrence. For the new Si values, integrate $\int_{n\pi}^\infty \sin(t)/t\,dt$ by parts twelve times. At integer n only the six even derivatives contribute, with the last absolute remainder bounded by $11!/(n\pi)^{12}$. The low sine values and profile norms use the same Machin, polynomial and rational error bounds as the pulse test. Column products of the original profiles allow $3\cdot10^{-30}$ per entry by unit norm.

For each column F of $\eta AYJ_z-S_0L$ and $m=1280$, integration by parts and Bessel's inequality give
$$
 \|P_{>m}F\|\le
 \frac{\sqrt{2}(|F(0)|+|F(1)|)}{\pi\sqrt m}+
 \frac{\|F'\|}{\pi(m+1)}.
$$
Square this bound and divide by $\lambda\pi^2(m+1)^2$ for its remaining contribution to z. Zero-extension of Y is $H^1$ so the line projection commutes with its weak derivative and contracts the derivative norm. Each $b_j$ has derivative norm bounded by $2\pi(2.05)<13$ from the physical band in the scaled coordinate. Use the absolute linear combination coefficients. The endpoint contributions of $A\phi_n$ are $i\sqrt2\,{\rm Si}(n\pi)/(2\pi)$ times $-1$ and $(-1)^{n-1}$ at zero and one respectively by direct integration of the kernel. This also checks the Fourier sign.

## DR11a · NUMERICAL · Accepted outward bounds

Using [the final output](experiments/converse.txt), with the low residual increment zY, gives the following strictly rounded floors. The relaxed f values are below the normalized G7 targets. The search tests eleven equally spaced factors from 0.5 to 1.5 times the original pulse penalty multiplied by $\det(G)/(\eta d)$, and eleven $\rho$ values from 0.50 to 1.00. The choice among valid certificates can depend on outcomes since each certificate is unconditional within the same model.

| Target | f | Price factor | $\rho$ | B greater than | C greater than | Pole greater than, GHz |
|---|---:|---:|---:|---:|---:|---:|
| Ideal retention | 1.0904155444 | 0.9 | 0.70 | 345.246 | 134.743 | 20.903 |
| Half gain | 1.1031979414 | 1 | 1 | 854.070 | 333.327 | 32.877 |

The two price intervals for B are disjoint even after including the finite feasible upper bounds from [DR10](PULSES.md). The looser C intervals overlap. Strict ordering of their thresholds follows independently from [DR7](THRESHOLDS.md). The one-step estimate, curvature failure and provisional projection error are retained in [the dated protocol](DESIGN.md).

For the conversion to GHz, the logarithm routine uses 400 odd terms of twice the inverse hyperbolic tangent after power-of-two reduction. For 2 and the reduced argument of 5 the absolute series parameter is at most $1/3$. The tail is bounded by $2(1/3)^{801}/[801(1-1/9)]<10^{-340}$ for these arguments. The routine's wider domain guard alone would not justify that tolerance for arbitrary inputs.
