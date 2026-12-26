# A sharp tradeoff between the two tasks

## Record check

12 December 2026. Read the [fixed protocol](DESIGN.md), [instrument](INSTRUMENT.md), [profile reduction](REFERENCE-PROFILE.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) and [theory audit](bibliography/). Additional project and web searches covered shifted geometric laws, squared Hellinger affinity, triangular discrimination, phase visibility, harmonic means of adjacent occupations and joint Fisher/decision frontiers. The geometric truncation below is a post-derivation sharpness test. The familiar scalar inequality is not claimed as original.

**CITED FQ7a.** For a pure ladder, the adjacent harmonic overlap appears for a different loss in [Šafránek, Ahmadi and Fuentes, preprint v1, (31)–(32)](https://arxiv.org/pdf/1404.6421v1) and [Zhang and Jennewein, preprint v3, (13)–(14) and Appendix C](https://arxiv.org/pdf/2501.16670v3). With the overlap conventions below, the inequality $B^2\le h$ is a classical affinity/triangular-discrimination bound, compare [Nishiyama, preprint v2, (27)–(28)](https://arxiv.org/pdf/2210.09571v2). We give an independent elementary proof and a construction for a pair of distributions constrained to be translates.

## FQ7 · PROVED · Pure references suffice for the two optimized objectives

For any R with given diagonal p, replace it by the pure state with amplitudes $\sqrt{p_i}$. This simultaneously increases or preserves every corrected edge coherence by positivity. Thus the binary V cannot decrease. The weights and x in (1) stay fixed for every stochastic recording channel and every $v_l$ weakly increases. At fixed pixels the transverse term cannot decrease and the longitudinal term is unchanged. The replacement is admissible because support size, record and charge populations are priced here, while an independently imposed entropy or purity constraint would require a different comparison.

For the full sector record and a pure reference, put
$$
 B=\sum_{i=0}^{d-2}\sqrt{p_i p_{i+1}}=V,\qquad
 h=\sum_{i=0}^{d-2}\frac{2p_i p_{i+1}}{p_i+p_{i+1}},\qquad
 Q=1-h .
$$
A $0/0$ summand is defined as zero. The local symbol B means affinity, not the derivative price of phase 005. Now $v_n^2=1-x_n^2$, $\nu=(1-x^2)\mu$ and $h=\sum w_n(1-x_n^2)$. Jensen and $v_n^2\le v_n$ give $V^2\le h\le V$. Equality on the left requires all occupied conditional visibilities equal. At the outer edge of any finite nonempty support at least one has zero visibility, so $V>0$ gives strict inequality. Equality on the right requires each visibility to be zero or one, equivalently equal neighboring populations within each positive run.

For pure R with full labels $\bar H=\bar U$ and every value in $[0,h]$ is possible. Indeed $u=v=a$ gives
$$
 \bar H(a)=\sum_{|x_n|<1} w_n(1-x_n^2)\frac{1-a^2}{1-x_n^2 a^2}.
$$
It decreases continuously from h to zero, strictly when $h>0$. The upper bound h for any pixels follows from $F_x\le1$ in FQ5. Set $c=27/(8\pi^2)$ and $q_*=\eta c/(1+\eta c)$. The optimum is
$$
 \boxed{\Lambda=L(Q)=\min\left\{\eta c(1-Q),\
 \frac{c}{1+c}\,[\eta+(1-\eta)Q]\right\}.} \tag{2}
$$
To prove it intersect the decreasing longitudinal information $\eta(1-\bar H)+(1-\eta)Q$ with the increasing transverse cap $\eta c\bar H$, clipping the intersection to h. Equality is achieved with equal arcs and the a found above. When $Q\ge q_*$ use $a=0$. For $Q<q_*$ solve $\bar H(a)=[\eta+(1-\eta)Q]/[\eta(1+c)]$. In particular the best reconstruction over all Q occurs at $Q=q_*$ when $0<\eta<1$, with value $q_*$. The population information available before a downstream failure is a physical resource. If all tags on failures are lost the exact formula becomes
$$
 L_{\rm hit}(Q)=\min\{\eta c(1-Q),\eta c/(1+c)\}.
$$
Thus a pure reference with tags retained on misses can exceed the phase 006 optimum only by using that extra record. There is no such improvement with labels retained only on successful trials. The two experiments have different outcome sets. Neither violates the single-qubit Fisher trace bound. If all tags are discarded after correction, [FQ6](REFERENCE-PROFILE.md) instead gives $\eta c V^2/(1+c V^2)$, monotone in the same resource as the binary decision.

## FQ8 · PROVED · Dimension-by-dimension verdict

For efficiency $4/5$ and full tags, the global optimum over d-level references is as follows. The binary optimum always uses the sine profile in FQ3.

| d | A population vector optimizing reconstruction | Optimal weakest Fisher eigenvalue |
|---:|---|---:|
| 1 | $(1)$ | 0 |
| 2 | $(1/2,1/2)$ | $\eta c/2$ |
| 3 | $(a,1-2a,a)$, $a=1-1/\sqrt2$ | $\eta c(12-8\sqrt2)$ |
| 4 | $(3,5,5,3)/16$ | $\eta c\,25/32$ |
| at least 5 | any pure profile with $Q=q_*$ | $q_*$ |

For the first four rows maximize h. Each summand $2ab/(a+b)$ is concave by its negative semidefinite Hessian on the positive quadrant, extending by continuity to zero. Reflection averaging cannot decrease the sum. At d = 2 the largest h is $1/2$. At d = 3 the symmetric value $4a(1-2a)/(1-a)$ has its maximum at the root of $1-4a+2a^2=0$ in $[0,1/2]$. For d = 4 use $(a,1/2-a,1/2-a,a)$ and maximize $1/2+3a-8a^2$. The largest h so obtained is $25/32$ and $1-25/32>q_*$ at this efficiency, establishing the decreasing branch of (2) in all four cases. For d at least 5 the uniform distribution on five consecutive charges has $Q=1/5<q_*$. Interpolating continuously with a point mass reaches $q_*$. Extra levels may remain empty under a maximum support budget.

**The optima separate.** In the binary sine state h equals $2/3$ at d = 3 and is strictly below $25/32$ at d = 4 since its outer mass is different from $3/16$. At d = 5 its populations are $(1/12,1/4,1/3,1/4,1/12)$ so $h=23/28$ and $Q<q_*$. At d at least 6, $Q\le1-V^2=\sin^2(\pi/(d+1))\le\sin^2(\pi/7)<q_*$. Use $\sin x\le x$ and $\pi<22/7$ for the last bound. Uniqueness up to phases in FQ3 proves that no common optimal reference exists for any $d\ge3$ in this model. For d = 1 or 2 the optima coincide. With the record entirely deleted, a common optimizer exists at every d. With deletion on misses only, the high-d compromise disappears once the sine profile reaches $Q\le c/(1+c)$.

## FQ9 · PROVED · Best reconstruction subject to a decision requirement

Keep the same reference design in the two independent downstream experiments. An electron is never used twice. Let $s\in[0,1)$ be a **minimum visibility**, corresponding to binary success at least $1/2+s(p_0(b)-1/2)$ at fixed receiver budget b with $p_0(b)>1/2$. At full tags with $0<\eta<1$, over the union of all finite ladders,
$$
 \boxed{\sup_{V\ge s}\Lambda=\frac{c}{1+c}
 \left[\eta+(1-\eta)\min\{q_*,1-s^2\}\right].} \tag{3}
$$
For a fixed d the feasible set is empty when $s>\cos(\pi/(d+1))$. The upper bound (3) follows from FQ7 and $Q\le1-V^2$ for pure replacements. Also $V^2\le\int d\nu\le1-Q$ holds for the full mixed record. The formula is sharp **despite** the neighboring-charge constraint.

**Construction.** For $N\ge1$ take d = $2N+1$ and $p_{N+k}=a t^{|k|}$ for $-N\le k\le N$, with $a=(1+2\sum_{k=1}^N t^k)^{-1}$, $0\le t\le1$. Let $e_N=a t^N$ be the combined weight of the two outer sectors. Their visibility is zero. Every interior occupied adjacent pair at $t>0$ has the same visibility $b=2\sqrt t/(1+t)$. Hence
$$
 V_N=b(1-e_N),\qquad Q_N=1-b^2(1-e_N),\qquad 0\le e_N\le1/(2N+1).
$$
For $s\ge\sqrt{1-q_*}$ choose N with $2N/(2N+1)>s$. By continuity choose t so that $V_N=s$, taking the positive solution between zero and one. Then $0\le(1-s^2)-Q_N=s^2e_N/(1-e_N)\le s^2/(2N)$. Substitution in the increasing branch of (2) gives an explicit upper bound $c(1-\eta)s^2/[2N(1+c)]$ on the gap. No singular state is needed for any positive tolerance. The supremum in this regime is unattained at finite d by strict Jensen, including the transition. For lower s choose instead $Q_N=q_*$ by continuity once $1/(2N+1)<q_*$. Then $V_N^2=(1-q_*)(1-e_N)$ eventually exceeds $s^2$, giving actual attainment. At $s=1$ no finite ladder qualifies. A strict visibility requirement below one has the same supremum by continuity from the right. In the nonattainment regime this limiting construction consumes increasing ladder size, record space and possibly charge energy. It is not a finite-budget equality.

**Fixed d and simultaneous constraints.** For $0\le s\le V_{\max}(d)$ the probability simplex cut by $B(p)\ge s$ is compact and convex by concavity of the geometric mean. Its image under continuous Q is an interval. Clamp $q_*$ to that interval and apply (2). This gives the exact fixed-d frontier. At $s=V_{\max}$ use the sine state directly. If $s<V_{\max}$ take simplex grids of denominator m. Rounding all but the last coordinate down costs $\epsilon=2(d-1)/m$ in one-norm. The path Rayleigh quotient changes by at most $2\sqrt\epsilon$ by the square-root embedding. Each harmonic summand has partial derivatives between zero and two, giving $|\Delta Q|\le4\epsilon$. For upper bounds retain grid points with $B\ge s-2\sqrt\epsilon$ and add $4\epsilon$ to the best L (its slopes have modulus below one here). For lower witnesses require $B>s$. Intersect refinements. A convergent subsequence of relaxed maximizers is feasible. Any boundary point can be approximated from the strict side by mixing its populations with the sine populations and using concavity before rounding. Outward evaluation with vanishing excess slack gives convergence even for near ties. This handles all mixed references by the simultaneous dominance in FQ7.

**Flagged random erasure.** If a fraction r of tags survives an independent deletion before the detector, the surviving tagged data and the erased branch are distinguishable. For pure p, substitute
$$
 Q'=rQ,\quad
 \bar H'=r\bar H+(1-r)(1-uv),\quad
 \bar U'=r\bar H+(1-r)V^2(1-uv)
$$
into (1), including the actual rule for failure tags. FQ7 and a joint simplex/pixel grid still apply. To give an explicit penalty, for any fixed z the kernel $(1-x^2)(1-z^2)/(1+xz)$ is at most 2 and 4-Lipschitz in x as in FQ5. Changing p by $\epsilon$ in one-norm changes the arrays w and wx each by at most $\epsilon$ in one-norm. Therefore the weighted kernel changes by at most $10\epsilon$, by bounding $w|x-x'|\le|wx-w'x'|+|w-w'|$. The change of $V^2$ is at most $4\sqrt\epsilon$. Adding $14\epsilon+4\sqrt\epsilon+8/m$ to the relaxed grid maximum suffices. This is a constructive global comparison, not a claim that a general partially retained record depends only on two scalars.
