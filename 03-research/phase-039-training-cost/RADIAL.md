# How much of a five-dimensional response can one rule cover?

## Record check

13 December 2026. See the [prior decision](DESIGN.md#several-input-directions-from-one-output-residual), [route register](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-235, [brief](../../01-context/RESEARCH-BRIEF.md) and [literature](bibliography/). The planar comparison in [FGL1–4](VOLUME.md) and [FGL13](CENTERS.md) uses a scalar for each of two residuals and a boundary estimate in dimension two. Here [FGU1–2](COLUMNS.md) use all complex input directions of **one** residual. This changes both the geometry of a successful decision and the trace of information at a common adaptive history. Use [the same order of actions](CRITERION.md), stationary raw error model and uniform criterion. No lower bound on the number of possible labels is assumed in the converse.

Constants, prior, cutoff and contrast coefficients were selected after exploratory calculations. All parameter radii below are dimensionless. The independent trials count incident calibration launches, including rejections. The comparison makes no inference about the internal structure of an electron.

## FGU3 · PROVED · A section of an operator norm ball

Let the input dimension be n, let f be a unit vector and set $L=(if)^\perp$ for the **real** Euclidean inner product on $\mathbb C^n$. Its real dimension is $d=2n-1$. For $r\in\mathbb C^n$ put $a=\Re\langle f,r\rangle>0$. The volume in L of $\{x:\|rx^\dagger+xr^\dagger\|_{\rm op}\le l\}$ is
$$
 \frac{2 V_{d-1}}{d+1}\frac{l^d}{a\|r\|^{d-1}},
$$
where $l>0$ and $V_i$ is the Euclidean unit ball volume in i dimensions. Orthogonal projection onto $(ir)^\perp$ leaves the operator unchanged. Its Jacobian is $a/\|r\|$ by decomposing into the common hyperplane and the remaining angle between the normals. This also holds when the two planes coincide. In the projected plane write $x'=t r/\|r\|+z$ with t real and z complex orthogonal to r. On their span, diagonalizing gives norm $\|r\|(\sqrt{t^2+\|z\|^2}+|t|)$, also for $z=0$. At unit scale $l=\|r\|$, the slices have squared radius $1-2|t|$ on $[-1/2,1/2]$. Integration proves the formula. In particular the prefactor at $n=3$ is $5V_5/16$.

**Application with the FGU1 guards.** Use the first row with $X=x^\dagger$, $h=.00042,\ s=.000020,\ R=1.605,\ T=3,\ e=.00005,\ u=.421$. The likelihood experiment exists through radius T since $h^2T^2<s$. The raw TV promise holds on the whole ball of radius R since $.712hR+s=.0004999592$. Outside R no accuracy promise is needed.

Fix the learner seed and completed transcript, hence its deployment rule. Test just the spectral event at angle zero. Write $Q=V^\dagger D V,\ r=V^\dagger D Y,\ H=H_1$ for that event as in FGU2. A necessary condition on the same x for **all** probe states is
$$
 \left\|
 \frac{Q+h(rx^\dagger+xr^\dagger)+s(Y^\dagger D Y) I}{1+s\ell}
 -A_0\right\|_{\rm op}\le e.
$$
Here D may be randomized. The closed constraint on the ball is a measurable superset of success. If nonempty, $ua>.04993$ by FGU2. If $\|r\|\le .122$, take its trace pairing with H at any feasible x. H is traceless and the response term in the numerator has pairing of magnitude at most $2hR\|H\|\|r\|$. Thus
$$
 ua\ \ge\ (1+s\ell)(.08\cdot .6387-2.10e)
             -2hR(1.05)(.122)-.0000021>.05080 .
$$
For larger norm use $.04993(u\cdot .122)^4>.05080^5$. In both cases $u^5a\|r\|^4\ge .05080^5$. The factor involving $\|r\|^4$ is important when the decoder tilts the measured direction.

For any half-difference of feasible vectors the displayed operator in the volume formula has norm at most $l=e(1+s\ell)/h$ by subtraction. Brunn–Minkowski bounds the volume of the feasible set by that of its half-differences. Thus every rule covers volume at most $V_5\rho^5$ for $\rho=.782$, since
$$
 (5/16)\big[e(1+s)u/(h\cdot .05080)\big]^5<\rho^5 .
$$
An empty set already satisfies this bound. There is no factor charging a union over transcripts.

## FGU4 · PROVED · Radial concentration with a trace excess

Let K be the open radius T ball in $d\ge2$ dimensions. Suppose f is positive and twice continuously differentiable inside, continuous and zero on the boundary, with $-\nabla^2\log f\succeq bI$, $b>0$. Here f is a density of arbitrary finite mass, unrelated to the reference packet above. Put $\mathcal C=-\Delta\log f$, $D_*>0$, $j=D_*/d$. Let $0<\rho<T$ and $j\rho^2>d-1$. With $Q_d$ the survival function of a chi-square with d degrees of freedom, set
$$
 p=Q_d(j\rho^2),\qquad J=(j\rho^2-d+1)^{-1}.
$$
For any measurable $S\subset K$ of volume at most $V_d\rho^d$,
$$
 \int_{K\setminus S}f\ \ge\ p\int_K f-\frac Jb\int_K f(\mathcal C-D_*)_+ .       \tag{1}
$$
This controls an integrated trace, allowing exceptionally curved transcripts. The reference p is the exact outside mass for the centered full-space Gaussian of precision j and a concentric success ball. That benchmark uses an infinite domain.

**Proof.** Match the superlevel $U_r$ of f to volume $V_d r^d$. Denote its level by $F(r)$ and put $I(r)=dV_dr^{d-1}$. Strict log concavity gives a unique interior maximum. All other levels are regular and compact inside K. Integration over levels shows that the left side of (1) is at least $\int_\rho^T IF$. The divergence theorem gives $\int_{U_r}\mathcal C=\int_{\partial U_r}|\nabla\log f|$. Coarea gives $\int_{\partial U_r}1/|\nabla\log f|=-IF/F'$. By Cauchy–Schwarz and Euclidean isoperimetry, $I^2$ is at most the product of these two integrals. Hence
$$
 F'+jrF\ \ge\ -\frac{F}{I}\int_{U_r}(\mathcal C-D_*)_+ .
$$

A second estimate uses rays from the mode. At log drop $a=\log(\max f/F(r))$, let the distance along direction $\omega$ be $\tau_\omega$. Strong convexity gives $\partial_a\tau_\omega\le1/(b\tau_\omega)$. Differentiating the volume in polar coordinates and applying Hölder on the sphere gives
$$
 I(r)\frac{dr}{da}\le b^{-1}\int\tau_\omega^{d-2}\,d\omega
 \le d V_d r^{d-2}/b,
$$
since the spherical mean of $\tau_\omega^d$ is $r^d$. Therefore $F(r)/F(t)\le \exp[-b(r^2-t^2)/2]$ for $0\le t\le r<T$.

Use $g(r)=I(r)e^{-jr^2/2}$ on the full half-line, $w=IH$, where
$$
 H(r)=
 \begin{cases}
 p\int_0^r g(v)\,dv/g(r), & r\le\rho,\\
 (1-p)\int_r^\infty g(v)\,dv/g(r), & r\ge\rho .
 \end{cases}
$$
The definitions coincide at $\rho$ and $jr w-w'=I(1_{r>\rho}-p)$ away from the join. Substitution $v=ry$ makes $H/r$ increasing below $\rho$ and decreasing above it. At $\rho$, the tangent-line upper bound for $\log g$ gives $H(\rho)\le [j\rho-(d-1)/\rho]^{-1}$. Thus $H(r)\le Jr$. Multiply the differential inequality by w and integrate by parts, with $w(0)=0$ and $F(T)=0$. By Tonelli the cost per point of rank t, before multiplying by its excess curvature, is at most
$$
 \int_t^T H(r)F(r)\,dr\le JF(t)\int_t^\infty r e^{-b(r^2-t^2)/2}\,dr=(J/b)F(t).
$$
This proves (1), by taking interior limits if needed. Infinite charge is vacuous.

## FGU5 · PROVED · Application to adaptive affine records

Condition on a common independent seed and pad short policies. At each history let the next probabilities be $P_i v_i$, $v_i=1+x\cdot Z_i$ with $z_i=\|Z_i\|\le z$, $Tz<1$. Omit identically null words. Assume $c z^2<1$ and $\sum P_i z_i^2/(1-c z_i^2)\le M/N$ uniformly. For $q,k>0$ require
$$
 q z^2/(1-Tz)^2<2,\qquad
 \frac{k}{1+kT^2}\left(\frac{c}{1+kT^2}-\frac{q}{2(1-Tz)}\right)>1/4 .
$$
Let S be the negative log likelihood Laplacian of a complete record, the sum of realized $z_i^2/v_i^2$. As in [FGL3](VOLUME.md), $e^y\le1+y/(1-y/2)$ for $0\le y<2$. The denominator
$$
 v_i-qz_i^2/(2v_i)\ \ge\ (1-cz_i^2)/(1+k\|x\|^2)
$$
follows by bounding $v_i\ge1-\|x\|z_i$ and completing a square using the second condition. Thus the conditional exponential moment for one step is at most $1+q(1+k\|x\|^2)M/N$. Iteration gives $\mathbb E_x e^{qS}\le e^{q(1+k\|x\|^2)M}$. The proof uses no independent or identical choice of probes.

Use the normalized full-space Gaussian of precision b, multiplied on K by
$$
 \chi(r)=\left[1-\left((r-T+w)_+/w\right)^3\right]^2,\qquad 0<w<T-R .
$$
This is twice continuously differentiable and log concave in the open ball. Multiply by each transcript likelihood. The result satisfies (1) because all its likelihood factors are positive affine functions with fixed coefficients along that history. Let $D_*=db+M+\delta$, $\delta>0$. The curvature cost beyond $D_*$ has two contributions.

* For the likelihood, use $y_+\le e^{qy-1}/q$, sum over histories at x, drop $\chi\le1$, then integrate the Gaussian. At $b>2qMk$ this gives at most $e^{-1-q\delta}(b/(b-2qMk))^{d/2}/q$.
* For the cutoff, $-\chi\Delta\log\chi$ vanishes before $T-w$. With $v=(r-T+w)/w$ thereafter its radial part is $(12v+6v^4)/w^2$ and the angular term is $6(d-1)v^2(1-v^3)/(rw)$. Their integral against the Gaussian is at most $[30/w^2+6(d-1)/((T-w)w)]Q_d(b(T-w)^2)$.

Denote the sum of these bounds by B. Define failure P relative to the original full Gaussian by counting all points outside R as failures and using the necessary success test within R. The missing mass from the cutoff and truncation is all outside R. Adding it to (1) only improves the lower bound by $(1-p)$ times that mass. Summing histories and averaging independent seeds therefore gives
$$
 Q_d(j\rho^2)-(J/b) B \le P \le .05+.95 Q_d(bR^2) .                  \tag{2}
$$
The upper bound requires the claimed uniform .95 success probability. A contradiction excludes the policy. No device outside R is required to satisfy the raw TV guarantee.

## FGU6 · CONDITIONAL · More than 79 million launches

Apply (2) in dimension five to FGU2 with one residual. Use
$$
 N=79{,}000{,}000,\quad M=4Nh^2=55.7424,\quad z=.094,\quad
 c=s/(4h^2),\quad q=3,\quad k=.01180,\quad
 b=5.5,\quad w=.5,\quad\delta=1.5 .
$$
The [rational check](checks/radial.py) proves the conditions above, using the constants certified in [columns](experiments/columns.txt). The two sides in the [receipt](experiments/radial.txt) give
$$
 P>.064618542,\qquad P<.063847135,
$$
a contradiction. The first inequality uses Gaussian tail above .065544447, with charges below .000917933 and .000007973. The exact subtraction precedes rounding. Padding rules out every shorter budget. All histories can be exposed at raw resolution because FGU2 permits taking the raw cells themselves as the next words. This holds even if the learner later selects the encoding from those histories. It uses the same deployed rule across all inputs and an unassisted, fresh probe per launch. Entangled reference probes or retained quantum outputs would change the calculation. Calibration of a restricted physical drift model need not contain this perturbation family.

The [sufficient count](TRIPLET.md) is unchanged. The count is a guarantee at a strict worst marginal TV of .00005 and .95 confidence under the specified stationary detector ball. It is unrelated to the duration of each launch and to the number of controls in a known-device test.

## FGU7 · NO-GO · A loose two-row section costs too much

As a control keep both residuals, $h,s$ as above and $M=8Nh^2$. Use the two masks and **only** their first-row norm consequences in FGU2. Stack the two w rows as W. From the real first column x and two remaining complex columns Z of the half-difference, map to the two real coordinates $2\Re(W)x$ and two complex columns $WZ$ plus the linear shears in x. The absolute real Jacobian is $4|\det\Re(W)|\,|\det W|^4$. Each of the two five-dimensional output rows has norm at most $e(1+s\ell)u/h$. Lower bound each determinant by $a_*^2$ with $a_*=.04993-.001194-.000004$ by the diagonal and off-diagonal bounds and the imaginary row norms. The resulting product-volume allowance expressed as an equivalent ten-dimensional ball radius is
$$
 \left(\frac{V_5^2}{4 V_{10}}\right)^{1/10}
 \frac{e(1+s\ell)u}{h a_*}\ >\ 1.05 .
$$
Here $V_5^2/(4V_{10})=128/(15\pi)$. The guaranteed raw ball from the bound $.792hR+2s\le.0005$ has radius below 1.55. These are limits on **this relaxation**. They do not bound the true volume from below.

Even favoring the comparison with $\rho=1.05,\ R=1.55$, no cutoff cost, no curvature cost and zero slack, at $N=60{,}000{,}000$ the ideal gap
$$
 Q_{10}((b+8Nh^2/10)1.05^2)-.05-.95 Q_{10}(b\,1.55^2)
$$
is negative for every $b\ge0$. The checker takes the first tail at the lower end and the second at the upper end of each interval of length .1 up to 20, then drops the second above 20. The upper bound is below $-.02785$. Larger N can only lower it. This fails to improve FGU6. A tighter operator section, an anisotropic prior or a smaller trace estimate could change the comparison.

## Reproduction and selection

Run the [column check](checks/columns.py) before the [scalar check](checks/radial.py) with the commands in [checks](checks/). Both use Python 3.9.6 and the standard library, without simulation. The second uses rational bounds for $\pi$ via Machin's identity, alternating arctangent series, integer square roots, and Taylor polynomials of orders 120 and 121 with signed remainders. It integrates the Gaussian series on the unit interval using
$$
 Q_5(t)=1-\frac{\sqrt{2/\pi}}{3}t^{5/2}
 \int_0^1 v^4 e^{-tv^2/2}\,dv,\qquad
 Q_{10}(t)=e^{-t/2}\sum_{i=0}^4(t/2)^i/i!.
$$
The first formula follows by radial integration, the second by parts. The latter exponential uses a sixteenth argument raised back to the sixteenth power.

**After inspection.** A floating search varied the prior, extension radius, slack and moment exponent. A trial at 80 million failed the comparison. The first rounded coefficient .01165 at 79 million failed the exact quadratic test, even though the pilot suggested sufficient margin. Replacing the approximate quadratic root by a directly checked .01180 and absorbing its larger charge gives FGU6. The rounded radius .782 is upward. None of the pilots proves a limit on possible refinements. A planar control with a tuned exponent also fell far below the retained five-coordinate comparison and was not used. No optimum over priors or proof of scientific priority is asserted.
