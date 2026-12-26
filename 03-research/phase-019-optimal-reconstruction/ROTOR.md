# Reconstruction cost of the adjacent rotor

## Record check

12 December 2026. Reviewed the [design](DESIGN.md), [routes through 018-14](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [rotor comparisons](../phase-011-temporal-aperture/bibliography/ROTOR-REVIEW.md), [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md), [interval data](../phase-012-joint-register/experiments/target.txt), [AT1](../phase-017-asymmetric-records/TEMPORAL.md) and [RR1–RR3](RISK.md). Project searches covered adjacent modes, calibrated effect directions, Haar, the sign event and joint Fisher information. The sign test in JT2 groups the central labels. Reconstruction needs their continuous weight and phase.

**CITED.** Supplemental web and arXiv search on qubit Haar POVMs, Fisher information, covariant tomography and conditional scores. [Zhu, v1, p. 11, following (76)](https://arxiv.org/pdf/1404.3453v1) evaluates logarithmic factors for a covariant qubit measurement. See [RR](RISK.md) and the [phase bibliography](bibliography/) for the comparison scope. Here each adjacent pair undergoes its own nonunitary compression, and the null has a nonzero Bloch vector. No priority claim.

## RC1 · PROVED · Fisher information of two reflected blocks

Fix the **full** primary record of JT1 with visibility $v=0.133$, efficiency $\eta=4/5$, the same 100 ps aperture and full temporal mass $t=\eta\operatorname{tr}(G)/2$. Use $G=J^*J$ for the aperture Gram matrix. In x,z,y order the report mean and normalized null vector are
$$
 m=v(2G_{13},G_{11}-G_{33},0)/\operatorname{tr}G,\qquad p_0=-tm/(1-t).
$$
The logical dilution of AT1 scales the normalized effect vectors by v and keeps the center weights. We calculate (2) of RR1 for this specified output law, with J below denoting information. The result depends on the chosen readout law, independently of how a decoder realizes it.

For each $k\ge0$ take the real matrix $A=[r_k,r_{k+1}]$ of JT2. The unit column $y=(\sqrt{1-\lambda},e^{i\theta}\sqrt{\lambda})^\top$ has uniform Bloch vector n since $1-2\lambda$ and the azimuth are independently uniform. The index $-k-1$ just swaps the two columns by reflection, leaving the same distribution after integrating over y. For Pauli matrices in the stated frame, write
$$
 Q=y^*A^\top A y=q+b\cdot n,\qquad
 H_i=y^*A^\top\sigma_i A y=u_i+R_i\cdot n .
$$
The constants and slopes are the half traces against the identity and each Pauli matrix. In particular the y row has only the y coefficient $\det A$. Each of the two labels has center density $\eta Q/2$ and normalized effect vector $v H/Q$. Thus the pair has center mass $\eta q$, first moment $\eta v u$ and information at state s
$$
 J_k(s)=\eta v^2 E\frac{HH^\top}{Q+v s\cdot H}. \tag{1}
$$
Both terms are added with the continuous labels retained. Invertibility from JT2 gives $Q>0$ and $|H|=Q$ by purity. In particular the central pair alone has positive definite information.

Put $\alpha=q+v s\cdot u$, $d=b+v R^\top s$, $\beta=|d|$. The denominator is $\alpha+d\cdot n$, with $\alpha>\beta$ for $|s|\le2$ because $2v<1$. For $\beta>0$ set $l=Rd/\beta$ and $z=n\cdot d/\beta$. Conditional on z the perpendicular part of n has mean zero and isotropic second moment on its plane with trace $1-z^2$. Thus
$$
 \frac{J_k(s)}{\eta v^2}
 =I_0 uu^\top+I_1(ul^\top+lu^\top)+I_2 ll^\top
  +\frac{I_0-I_2}{2}(RR^\top-ll^\top),
$$
where $I_j=\tfrac12\int_{-1}^1 z^j/(\alpha+\beta z)\,dz$. Direct integration gives
$$
 I_0=\operatorname{atanh}(\beta/\alpha)/\beta,\qquad
 I_1=(1-\alpha I_0)/\beta,\qquad I_2=-\alpha I_1/\beta .
$$
For $\beta=0$ use $(uu^\top+RR^\top/3)/\alpha$ directly. In the x,z plane the y coordinate decouples. Conjugation changes the sign of the y component while preserving the center law, so the inverse trace is even in the y coordinate of s.

## RC2 · PROVED · Enclosing the whole experiment from finitely many pairs

Keep $0\le k<K$ and pool the remaining successful labels into one, separate from failure. Its center mass W and vector p satisfy
$$
 W=t-\eta\sum_{k<K} q_k,\qquad
 Wp=tm-\eta v\sum_{k<K} u_k .
$$
Write $J_b$ for the sum of the K matrices (1), $W pp^\top/(1+p\cdot s)$ and $(1-t)p_0p_0^\top/(1+p_0\cdot s)$. If $W=0$ omit its term. For $W>0$ the missing information $\Delta=J-J_b$ is positive semidefinite by Cauchy–Schwarz applied to every scalar projection of $X/\sqrt{1+X\cdot s}$ and $\sqrt{1+X\cdot s}$ on the pooled set under the center law. The original tail vectors have exact length v. Therefore
$$
 \operatorname{tr}\Delta-v^2 s^\top\Delta s
   =\frac{W(v^2-|p|^2)}{1+p\cdot s},\qquad
 \operatorname{tr}\Delta\le
 T(s)=\frac{W(v^2-|p|^2)}{(1+p\cdot s)(1-v^2|s|^2)} . \tag{2}
$$
Indeed for an original vector X the trace minus the indicated quadratic form in its contribution is $v^2(1-X\cdot s)$ by factoring $1-(X\cdot s)^2$. Subtracting the pooled term gives the identity. This bound keeps the small angular spread of the tail even when its mass is substantial.

Put $F_b=\operatorname{tr}J_b^{-1}$, $F=\operatorname{tr}J^{-1}$ and $\ell=\lambda_{\min}(J_b)$. The inverse trace inequality in RR5 at $M=J_b^{-1}$ and inverse monotonicity give
$$
 F_b(s)-T(s)/\ell(s)^2\le F(s)\le F_b(s). \tag{3}
$$
These formulas extend to $|s|\le2$ since $|p_0|<v$ here. The affine likelihood still defines a probability measure there and the algebra of RR2 applies. The extension is only for bounding derivatives.

For **any** unit s in the x,z plane let $g=\nabla F_b(s)$, whose y component is zero. By concavity the forward secant in each coordinate is a lower bound on that derivative and the backward secant an upper bound, including at a physical boundary point. The whole-ball coefficient of RR3 satisfies
$$
 F_b(s)-T(s)/\ell(s)^2\le C_{\rm rotor}
 \le U(s)=F_b(s)+|g|-g\cdot s . \tag{4}
$$
The upper bound maximizes the tangent plane of $F_b$ over **all three** coordinates. For numerical stability the last difference is $(g_xs_z-g_zs_x)^2/(|g|+g\cdot s)$ when the denominator is positive. No correctness condition on the method for selecting s is needed.

## RC3 · NUMERICAL · Full coefficient and boundary of the state space

The [outward calculation](checks/rotor.py) and [output](experiments/rotor.txt) give
$$
 \boxed{2133.29743058<C_{\rm rotor}<2133.29743065}.
$$
The selected direction is $s=(2a,1-a^2,0)/(1+a^2)$ with $a=-142225/10^6$. The table rounds the bounds from (4) outwards.

| Pairs | Reference | Lower | Upper |
|---:|---|---:|---:|
| 1 | $m/\lVert m\rVert$ | 2127.82379 | 2134.40113 |
| 1 | $a=-141705/10^6$ | 2129.94380 | 2134.11788 |
| 10 | $m/\lVert m\rVert$ | 2131.27529 | 2133.58482 |
| 10 | $a=-142225/10^6$ | 2133.29743058 | 2133.29743065 |

**Location.** The unique worst state $r_*$ lies in the x,z plane by reflection and strict curvature. At the selected direction for ten pairs, $|g|>120$, $U-F_b(s)<5\cdot10^{-10}$ and $U-C_{\rm rotor}<6\cdot10^{-8}$ using the unrounded [bounds](experiments/rotor.txt). With $d=g/|g|$, the tangent plane gives $|r_*-d|^2\le2(U-C_{\rm rotor})/|g|$ and $|s-d|^2=2(U-F_b(s))/|g|$. Thus $|r_*-s|<0.00004$.

In fact $|r_*|=1$. Set $s'=s+10^{-5}e_z$. The lower endpoint of the printed z derivative interval is the lower forward secant bound, above 115. Hence $F_b(s')>F_b(s)+0.00115$. Since all normalized vectors have length at most v, $\ell(s')\ge\ell(s)(1-2v)/(1+2v)>0.0004$. With $W<0.000008$ and $|p|>0.13299998$, (2) gives $T(s')<10^{-13}$. Thus (3) makes $F(s')>U(s)$. An interior physical maximizer would have zero gradient and by concavity would maximize F on the extended ball as well, a contradiction. The coefficient uses the approach through interior states in RR3, without imposing a pure-state model.

**Reproduction and checks.** The program was read before execution. Run from this phase directory with the Python standard library.

    python3 -I -S -B -W error checks/rotor.py

Only the three Gram intervals are needed from JT4. The first two rows there also serve as cross-checks. Recompute the vectors $r_k$ directly by substituting $x=k-q$ in the JT2 sinc integral. For rail $j\in\{1,3\}$ put $a_\pm=\pi(1\pm j/2)$. The component is $(-1)^{\lfloor kj/2\rfloor}/(2\pi)$ times the following primitive evaluated between $k-1$ and $k+1$.

* For even k use $\operatorname{Si}(a_+x)+\operatorname{Si}(a_-x)$.
* For odd k use $\operatorname{Cin}(a_+x)-\operatorname{Cin}(a_-x)$.

Here Si and Cin integrate $\sin x/x$ and $(1-\cos x)/x$ from zero. The formulas follow by multiplying the sine of $\pi x$ by the shifted rail cosine. Use integer outward rounding at scale $10^{105}$ and integer square roots. Machin's identity with 80 alternating terms per arctangent leaves less than one grid unit per series. For Si and Cin the terms have absolute size $|x|^n/(n!\,n)$ for odd and positive even n respectively. Stop when $n>|x|$ and the next omitted term is enclosed below $10^{-52}$ in magnitude, padding both ways by its bound. For atanh use the half-argument transformation $x\mapsto x/(1+\sqrt{1-x^2})$ and double the result until the series argument is at most one half. Pad the positive series by its next term divided by $1-x^2$. Secants use step $10^{-5}$, with interval arithmetic through the quotient.

**Choices after inspection.** The two central labels alone with the rest pooled gave a useful lower bound but left several units of tail uncertainty. A six-pair check narrowed it to less than 0.001. Retain ten pairs and rationalize the tangent correction to reduce cancellation. For each retained count the deterministic search bisects integer indices from $-10^6$ to $10^6$ for the parameter a in millionths, moving the left endpoint on a positive midpoint estimate of $g_x s_z-g_z s_x$. Use the final left endpoint. This is only a search heuristic. The inequalities in (4) validate the result independently of any assumption about a stationary point. The limits describe the fixed idealized law per incident copy, with no sample data or systematic error model.

## RC4 · PROVED · Independent bound from the central energy pair

Use only the aperture Gram and the first two rows of [JT4](../phase-012-joint-register/JOINT-TARGET.md). Set $a=|m|$, $e=m/a$ and $f=-ta/(1-t)$. Under the center law write $Z=e\cdot X$ for the projection of the effect vector in RR1. Group the central energy indices $-1,0$ together, all other reports together and the null separately. If $r_0=(A,C)^\top$ and $r_1=(B,D)^\top$, the first group has mass w and unnormalized first moment z of Z given by
$$
 w=\frac{\eta}{2}(A^2+B^2+C^2+D^2),\qquad
 z=v\eta\left[e_x(AC+BD)+\frac{e_z}{2}(A^2+B^2-C^2-D^2)\right].
$$
Indeed each angular integral removes the cross term and the uniform weight gives half of each adjacent projector. Reflection interchanges the two rows, so the undiluted sum is $\eta(r_0r_0^\top+r_1r_1^\top)$. The other successful group has mass $t-w$ and moment $ta-z$.

At state e the full longitudinal information $j=E_0[Z^2/(1+Z)]$ obeys
$$
 j\ge j_c=\frac{z^2}{w+z}+\frac{(ta-z)^2}{t-w+ta-z}
                  +\frac{(ta)^2}{1-t-ta}
$$
by convexity within each group. The complementary transverse trace P of the **full** information obeys an exact identity. Use $E_0Z=0$, $1/(1+Z)=1-Z+Z^2/(1+Z)$ and the fixed length v on reports to get
$$
 P=\psi(j)=v^2(1+j)-j-\frac{(1-t)(v^2-f^2)}{1+f}.
$$
In a basis starting with e the diagonal entries of the inverse dominate the reciprocal diagonal entries. The two transverse reciprocals sum to at least $4/P$. Thus whenever $2\sqrt{1-v^2}\,j_c>\psi(j_c)>0$,
$$
 C_{\rm rotor}\ge \operatorname{tr}J(e)^{-1}
 \ge\frac1j+\frac4{\psi(j)}\ge\frac1{j_c}+\frac4{\psi(j_c)} .
$$
The last function of j has positive derivative on the indicated range. Grouping enters only to bound j from below. Taking the inverse information of the grouped experiment itself could instead overestimate the full risk.

## RC5 · NUMERICAL · Independent check and finite-sample separation

The [precision calculation](checks/precision.py) and [receipt](experiments/precision.txt) give $w\simeq0.40332885078$, $z\simeq0.04531720150$ and conditional projections about $0.11235794665$ and $-0.03120282202$ in the two report groups. They enclose $j_c$ in $[0.00841898278,0.00841898279]$ and $\psi(j_c)$ in $[0.00260394596,0.00260394597]$, verifying the derivative condition. The resulting lower bound exceeds **1654.90938**. The code computes the same transverse trace using the affine relation in [RO2](OPTIMUM.md). This check needs no integration of the inverse likelihood within a block.

Compare at the full temporal yield and the same entire success effect. Both the [original rotor](../phase-017-asymmetric-records/TEMPORAL.md) and the [four-label analyzer](OPTIMUM.md) fit the source-off ceiling 0.370 and therefore also 0.42. Let $R_N^{\rm rotor}$ denote the minimax risk of the full rotor experiment and $R_N^{\rm four}$ that of the specified analyzer. From [RR3](RISK.md) and RO4, $N R_N^{\rm four}\le N C_{\rm four}/(\sqrt N+1)^2<C_{\rm four}<1345.538169$. The grouped bound alone gives a reduction exceeding 18.69 percent in the asymptotic coefficient. For finite N, inserting RC4 in RR3 with $\delta=1/10$ and $3\pi^2<30$ gives the following lower bounds from the receipt.

| Incident copies N | Lower bound on $N R_N^{\rm rotor}$ |
|---:|---:|
| $10^8$ | 1425.71390 |
| $10^9$ | 1482.79294 |

The sharper RC3 enclosure gives an asymptotic reduction exceeding **36.92 percent** in squared error at fixed exposure, since
$$
 1-\frac{C_{\rm four}}{C_{\rm rotor}}
 >1-\frac{1345.538169}{2133.29743058}>0.3692 .
$$
It also separates the finite risks for every $N\ge5\cdot10^6$. Indeed take $\delta=1/4$ and use just $C_{\rm rotor}>2133$. The lower bound increases with N and the coefficient, giving
$$
 N R_N^{\rm rotor}>
 \frac{1599.75}{1+30\cdot16\cdot1599.75/(5\cdot10^6)}
 >1386>N R_N^{\rm four}.
$$
This is a sufficient exposure for the strict comparison. The smallest such exposure and the exact finite-sample minimax risks remain undetermined.
