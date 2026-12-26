# How often must the reference record survive?

## Record check

12 December 2026. This is an extension of the flagged-erasure case of [FQ9](FRONTIER.md), after the [initial design](DESIGN.md). Read the [profile reduction](REFERENCE-PROFILE.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [prior audit](bibliography/PRIORITY.md) and context. Searched the project and context for MMSE, partial erasure, retention, posterior and side information. Supplemental web searches combined binary symmetric channels, information combining, MMSE, chi-square contraction, extrinsic variance, Fisher information and finite phase references with flag erasures. They did not settle priority for the constrained receiver below. The linear estimator bound is elementary. A separate citation and equivalence audit of this extension remains due.

## FQ12 · PROVED · Sharp limit with independent record loss

Keep all prices and the phase correction of [FQ1](INSTRUMENT.md). The reference has already been used before any deletion. A flag distinguishes recorded from deleted data. Let r be the probability that the entire sector label survives an independent recording failure. On downstream misses only, let a further independent coin retain a fraction $\theta$ of those labels. Both coins are independent of sector, input rail and incident state. Partial phase errors, state-dependent missing data and a detector that reads the reference only upon a click are different channels. The binary score for the two equatorial hypotheses is unchanged by deletion. The reconstruction score need not be.

Set $y=1-r$, $q=Q$ for the full pure record, and $t=1-uv=1-\mathbb E_D Z^2$ for the pixels. Here t is unrelated to the geometric ratio in FQ9. Pure replacements suffice by FQ7. Write $H=\bar H$ before deletion. By (1) and the flagged-erasure law, the two attainable information components are
$$
 A=rH+yt,\qquad U=rH+yV^2 t,\qquad
 J_z=\eta(1-A)+\theta(1-\eta)rq,\qquad J_\perp=\eta c U.
$$
Both transverse eigenvalues attain the latter value with the same three equal arcs for all records. Consider all finite ladders, with a common reference for both tasks, $V\ge s$, $0\le s<1$. Write
$$
 H_0(q,t)=\frac{(1-q)t}{1-q+qt}
$$
with zero at the removable corner $(1,0)$ by $H_0\le\min(t,1-q)$. The **exact supremum** of the weakest Fisher eigenvalue is
$$
 \max_{\substack{0\le q\le 1-s^2\\0\le t\le1}}
 \min\left\{
 \eta(1-rH_0-yt)+\theta(1-\eta)rq,\
 \eta c\,[rH_0+y(1-q)t]\right\}. \tag{4}
$$
This is a bound across support budgets. At fixed d use the finite simplex construction in FQ9.

### Proof of the envelope

Introduce a fair sign S. Conditional on S, draw independent X and Z with laws $(1+Sx)\mu(dx)$ and $(1+Sz)D(dz)$. These are probability measures by the zero means. The joint law has density $1+xz$ relative to $\mu D$ and the posterior mean is $(x+z)/(1+xz)$ almost surely. Its mean squared prediction error is exactly H by the identity in FQ4. In particular
$$
 H\le \mathbb E\left(S-\frac{tX+(1-q)Z}{1-q+qt}\right)^2=H_0 .
$$
Indeed $\mathbb E[SX]=\mathbb E[X^2]=q$, $\mathbb E[SZ]=\mathbb E[Z^2]=1-t$ and $\mathbb E[XZ]=q(1-t)$. At the corner X alone determines S. For independent conditional channels with symmetric base laws at $X=\pm\sqrt q$ and $Z=\pm\sqrt{1-t}$, multiplication by $1+XZ$ verifies that the linear predictor equals the posterior mean.

Increasing H at fixed t can reduce $J_z$. Instead choose $t'\le t$ so $rH_0(q,t')+yt'=A$. This is possible by continuity and the bound just proved. It keeps $J_z$ fixed and improves or preserves U, since
$$
 U=A-y(1-V^2)t\le A-yqt'=rH_0(q,t')+y(1-q)t'.
$$
Here $V^2\le1-q$ also implies $q\le1-s^2$. This proves the upper bound with the same pixel choice in both flag branches.

For sharpness use [the finite symmetric truncations](FRONTIER.md) with ratio $\rho=(1-\sqrt q)/(1+\sqrt q)$ and symmetric pixels of contrast $\sqrt{1-t}$. If e is the outer weight, the interior sectors give the symmetric law at $\pm\sqrt q$. Thus
$$
 H=(1-e)H_0,\qquad Q=(1-e)q+e,\qquad V^2=(1-q)(1-e)^2 .
$$
These identities include uniform populations at $q=0$. At $q=1$ the point mass gives zero transverse information. Errors in H and Q are at most e and in $V^2$ at most $2e$, with $e\le1/(2N+1)$. Consequently the errors in the displayed components are at most $e$ and $2\eta c e$, respectively. Approach any positive visibility constraint at equality from smaller q before taking N sufficiently large. This proves (4) for strict or weak visibility thresholds below one.

For $r<1$ the supremum is positive (take $q=0$ and balance), and no finite ladder attains it. Positive information needs $V,t>0$. Then Jensen is strict in FQ7 and the substitution strictly increases U. If necessary decrease the positive $t'$ slightly to increase $J_z$ as well, preserving strict improvement in the minimum. The truncations approximate this improvement. At $r=1,\theta=1$ use the attainment test of FQ9.

### Scalar optimization and a threshold

Take $0<\eta<1$, $w=\theta(1-\eta)r/\eta$, $\alpha=\eta c/(1+c)$ and $q_b=c/(r+w+c)$. At $q\ge q_b$ the optimum uses $t=1$ and has value $\eta c(1-q)$, decreasing in q. Below the switch the first term decreases with t and the second increases. Their unique intersection is
$$
 (1+c)t-1=q(w+c y t)+(1+c)r f(q,t),\qquad
 f(q,t)=\frac{q t^2}{1-q+qt}.
$$
Taking the weighted average $(cJ_z+J_\perp)/(1+c)$ at equality gives the common value
$$
 F(q)=\alpha[1+q(w-y t(q))].
$$
On this branch the derivative of the left minus right side of the balance equation with respect to t is
$y(1+c-cq)+(1+c)r(1-q)^2/(1-q+qt)^2>0$. With $D=1-q+qt$,
$$
 f_q=t^2/D^2,\quad f_{qq}=2t^2(1-t)/D^3,\quad
 f_{qt}=2t(1-q)/D^3,\quad f_{tt}=2q(1-q)^2/D^3 .
$$
Implicit differentiation gives $t'>0,\ t''\ge0$ since the right side has positive q derivative and all its second partials are nonnegative here. Thus for $r<1$, $F''=-\alpha y(2t'+qt'')<0$. Optimize by the unique derivative zero if interior, otherwise the appropriate endpoint of $[0,\min(q_b,1-s^2)]$. At $r=1$ F is affine on this interval. This also handles $\theta=0$.

Since $t(0)=1/(1+c)$ and $F(0)=\alpha$, a finite ladder can **strictly exceed** the aligned, untagged [phase 006 benchmark](../phase-006-modular-reconstruction/RECONSTRUCTION.md) at any given $s<1$ if and only if
$$
 \boxed{r>\frac{\eta}{\eta+\theta(1-\eta)(1+c)}}. \tag{5}
$$
Necessity follows from the initial slope and concavity. For sufficiency choose a sufficiently small positive q strictly inside the visibility constraint with positive improvement, then approximate by a finite ladder. At $\eta=4/5,\theta=1$ the cutoff is about 0.74879. At $\theta=0$ no retention fraction works. At $r=0$ maximizing (4) recovers the aligned limit as a supremum. The extra record on missed particles supplies the advantage over the untagged experiment. The cutoff is for beating that score, **not** for invertibility, for the binary decision or for clock bandwidth. See the [finite witness](experiments/retention.txt) and [test conditions](ELECTRONIC-TEST.md).
