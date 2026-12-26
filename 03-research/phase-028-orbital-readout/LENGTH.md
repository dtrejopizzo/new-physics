# Bounding the false alarm without replacing the finite lattice by an infinite one

## Record check

12 December 2026, after the choice of the [counterpropagating circuit](COLLISION.md). Read the [design](DESIGN.md), [prior attempts](../../05-meta-and-planning/ROUTES-INDEX.md) through 027-27, [context](../../01-context/RESEARCH-BRIEF.md) and the [finite-line and graph formulas](../../00-references/finite-collision/). Searches used two-particle lattice scattering, nonuniform on-site interaction, Hubbard gates, trace-class scattering, Lippmann–Schwinger, finite Toeplitz inverse and momentum exchange. The finite contact is chosen to protect the entire antisymmetric subspace. Unlike the centered aperture of [GM5](RANGE.md), only one-sided leakage calibration is required. The spectral estimate uses the actual finite equations, without a circulant approximation, relative velocity cutoff, or a sample of momenta.

## GL4 · CITED · Stationary starting point

[Lima e Silva and Brod, (16)–(21), pp. 4–5](../../00-references/finite-collision/2303.04342v2.pdf) derive the finite scattering matrix on a line with on-site interaction. [Keller and Brod, Theorem 3.3, p. 5 and (20)–(25), p. 7](../../00-references/finite-collision/2503.11823v2.pdf) give the finite-support graph version and the scattering hypotheses. See also [Yafaev, p. 7](../../00-references/collision-range/2205.13204v1.pdf) for trace-class scattering. Our sign of hopping, zero of energy, relative momentum and measure are specified below. The carrier labels are fixed by guides, as for distinguishable particles. No novelty is attributed to the finite interaction or the stationary scattering formula.

## GL5 · PROVED · A scalar weighted approximation problem

Retain the [definitions](COLLISION.md), including $J=2$. For momenta $p_1,p_2$ put $K=p_1+p_2$ modulo $2\pi$ on $(-\pi,\pi]$ and $q=p_1-K/2$ modulo $2\pi$. This change on the torus has unit absolute Jacobian. The free two-body energy is
$$
 E=4J-b(K)\cos q,\qquad b(K)=4J\cos(K/2).
$$
Consider $0.1\le E\le4.1<4J$, containing all target mass. Put $a=4J-E$. The resolvent of $H_0-E-i0$ on the line of equal sites has Fourier symbol
$$
 g_E(K)=\int_{-\pi}^{\pi}\frac{dq}{2\pi}\frac{1}{a-b(K)\cos q-i0}
 =\begin{cases}
 (a^2-b^2)^{-1/2},&a>b,\\
 i(b^2-a^2)^{-1/2},&a<b.
 \end{cases}
$$
The substitution $\tan(q/2)$ gives the inverse square root, continued from real $a>b$ through the lower half plane. The square-root singularities at the two boundaries are locally integrable. For the boundary value, at fixed E in this range the product of the factors $a\pm b-i\eta$ gives domination by the same absolute boundary function away from the two null points. The integrals defining every finite matrix entry converge. Write $w=\operatorname{Im}g_E$. On the open region $b>a$ there are two opposite values of q. A wave even under coordinate exchange has the same ordinary momentum amplitude f on both. Its squared norm is
$$
 \|f\|_w^2=\int dE\int\frac{dK}{2\pi}\frac{w}{\pi}|f_E(K)|^2 .
$$
This follows by changing variable from q on each half of its circle, with $|dE/dq|=1/w$. Extend f by zero to closed channels. In particular the unit wave $W_+(F\otimes F)$ has amplitude $F(p)F(p')/\sqrt2$ for $p_1=p>0$, $p_2=-p'<0$, and its exchanged copy on the other half. Both p and $p'$ here denote magnitudes.

Write $\mu=1/U$, and let $\mathcal T_M$ be the trigonometric polynomials of degree at most M in K. At each energy solve for $z\in\mathcal T_M$ from
$$
 \int\overline v(\mu+g_E)z\,\frac{dK}{2\pi}
 = i\int\overline v w f\,\frac{dK}{2\pi}\qquad(v\in\mathcal T_M).
 \tag{1}
$$
Then $(I+S)f/2=f-z$ on the open channels. To verify normalization, the map D from equal-site coefficients to free momentum space gives $\sum_{|j|\le M}d_j e^{-ijK}$. Its energy restriction $D_E$ has adjoint taking the Fourier coefficients of $wf/\pi$. The compressed free resolvent is $D^\dagger(H_0-E-i0)^{-1}D$ with entries given by the Fourier coefficients of $g_E$. In the stationary formula the correction to identity is $-2\pi i D_E(\mu I+D^\dagger(H_0-E-i0)^{-1}D)^{-1}D_E^\dagger$. Substitution gives (1). Invertibility follows by taking real parts since $\mu>0$. As a check, taking imaginary parts with $v=z$ gives $\|z\|_w^2=\mathrm{Re}\langle z,f\rangle_w$ and thus $\|f-2z\|_w=\|f\|_w$. Both scattered directions and closed-channel shifts are included.

Use $m=\mu+|g_E|$ in the same norm convention with K now over the whole circle. All norms integrate only the stated energy interval. For any measurable family $h_E\in\mathcal T_M$ of finite m norm,
$$
 \|f-z\|_w
 \le(1+\sqrt2)\|h-f\|_m+\sqrt2\,8/U .                       \tag{2}
$$
Indeed the rotated real part of $e^{-i\pi/4}(\mu+g_E)$ is at least $m/\sqrt2$ while $|\mu+g_E|\le m$. Subtract (1) from the form evaluated on h and test with $h-z$. Cauchy–Schwarz bounds the residual from h minus f by $\|h-f\|_m\|h-z\|_m$. The other residual is $\mu f$ on open channels since $g_E f=iwf$. It costs at most $\mu\|f\|_{1/m}\|h-z\|_m\le8\mu\|h-z\|_m$, using $w\ge1/8$ there and $\|f\|_w=1$. Divide unless $h=z$, when the asserted estimate follows immediately. The triangle inequality proves (2).

## GL6 · PROVED · Explicit length and interaction bound

For $U\ge25$ the total m measure is less than one. To see it enlarge the energy interval to $(0,4J)$ for the nonnegative weights. At fixed K the w integral is $\pi/2$ almost everywhere. The closed part contributes $\operatorname{arcosh}(1/\cos(K/2))\le\log(2/\cos(K/2))$, whose mean is $\log4$. The latter follows by adding the equal integrals of log sine and log cosine on a quadrant and using the double-angle identity. The constant term contributes at most $4.1/U$ on the original energy interval. Thus the measure is at most $1/2+(\log4+4.1/U)/\pi<1$.

At fixed E the extended target amplitude is Lipschitz on the K circle with constant 112. On its support $v(p)=\epsilon'(p)=\sqrt{u(8-u)}$ lies in $(.63,3.5)$ and $|v'|\le4$. Hence
$$
 \|F\|_\infty\le\sqrt{2\pi\,3.5},\qquad
 \|F'\|_\infty\le\sqrt{2\pi}(2/\sqrt{.63}+(\pi/2)3.5^{3/2})
$$
in the weak derivative sense with zero extension. In the contributing quadrant $K=p-p'$ with no wrap. At fixed E, $dp/dK=v(p')/(v(p)+v(p'))$ and $dp'/dK=-v(p)/(v(p)+v(p'))$. The absolute values sum to one. The product derivative is bounded by $\|F\|_\infty\|F'\|_\infty/\sqrt2<112$. The support stays away from equal momenta, zero individual velocity and the K cut. Its moving endpoints have zero amplitude because at least one F vanishes. Thus zero extension across every other part of the shell preserves the bound. This is the reason for using opposite directions.

Choose h as circular convolution in K with
$$
 J_M(t)=\left|\sum_{j=0}^M \sqrt{2/(M+2)}\,\sin\frac{(j+1)\pi}{M+2}\ e^{ijt}\right|^2 .
$$
The kernel has degree M and unit mean by orthogonality. Its mean cosine is $\cos(\pi/(M+2))$ by the sine recurrence with zero end values, as in [YQ2](../phase-027-memory-witness/CHARGE.md). Cauchy–Schwarz and $|t|\le(\pi/2)|1-e^{it}|$ on this interval give mean absolute displacement at most $\pi^2/(2(M+2))$. This h is an approximation for the proof. No experimental Fourier filter is required. The m norm is bounded by the uniform error. Equations (1)–(2) and GL3 therefore give
$$
 \boxed{q_0\le\tfrac12\left[(1+\sqrt2)\,\frac{112\pi^2}{2(M+2)}
             +\frac{8\sqrt2}{U}\right]^2.}                         \tag{3}
$$
For $M=120000$, $U=2000$, the bound is below $0.000141$. This is a conservative sufficient cost at finite interaction length and strength, derived for a finite scatterer with infinite leads and asymptotic measurement. It gives no minimum length and no clock-speed guarantee. See the [numerical controls and physical price](TRIAL.md).
