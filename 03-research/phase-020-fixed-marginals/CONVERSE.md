# The extra cost of calibrating the angular marginal

## Record check

12 December 2026. Reviewed the [design](DESIGN.md), [rules](../../GUIDELINES.md), [routes through 019-13](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md), [SA1](../phase-015-spatial-scores/ALLOCATION.md), [AT1–AT3](../phase-017-asymmetric-records/TEMPORAL.md), [RR1–RR5](../phase-019-optimal-reconstruction/RISK.md), [RC1–RC5](../phase-019-optimal-reconstruction/ROTOR.md), [RD5](../phase-019-optimal-reconstruction/TRADEOFF.md) and [019 conclusion](../phase-019-optimal-reconstruction/FINAL-MEMO.md). Project and context searches covered fixed marginals, conditional Fisher information, energy labels, rank, optimal reconstruction and charged budgets. RD5 keeps one event. The new question fixes operator measures and retains the same continuous weight on both sides.

**CITED.** Targeted web and arXiv passage checks on conditional scores, information loss, Gill–Massar bounds and qubit information regions. [Pollard, v2, Theorem 7](https://arxiv.org/pdf/1107.3797v2) gives the score after a statistic. [Gill and Massar, v2, pp. 18–19 through (87)](https://arxiv.org/pdf/quant-ph/9902063v2) construct a prescribed local information matrix using randomized spin measurements. The derivation below constrains each refinement by a calibrated effect and a common contrast cap, then uses a second marginal to quantify lost precision. See the [phase comparison](bibliography/) for wider coverage. No priority claim.

## MY1 · PROVED · Information forced by energy and weight

Let $C_E$ denote the infimum of the RR3 coefficient with the prescribed $(k,\lambda)$ marginal, allowing any conditional angular law. Let $C_{E\theta}$ impose also the prescribed $(\theta,\lambda)$ marginal. Both comparisons use the **same** seven charged BR2 words, a single null including 000 and the [design](DESIGN.md) resources. Energy index k is the integer called m in JT1. Here m is the normalized report mean, $v=0.133$, $\eta=4/5$, $t=\eta\operatorname{tr}G/2$ and $m=v(2G_{13},G_{11}-G_{33},0)/\operatorname{tr}G$ in x,z,y order. The null has mass $1-t$ and vector $f=-tm/(1-t)$. All information is per incident electron.

Under the center probability $P_0$ write X for the observed normalized effect vector and $P=E_0[X\mid E]$, where E retains energy index and weight on success and the null otherwise. Thus $P=f$ on failure. At state s the scores before and after keeping only E are
$$
 L=\frac{X}{1+s\cdot X},\qquad L_E=\frac{P}{1+s\cdot P}=E_s[L\mid E].
$$
This follows directly by weighting $P_0$ by $1+s\cdot X$. Put $J=E_s LL^\top$, $J_E=E_s L_E L_E^\top$. Then
$$
 \Delta=J-J_E=E_s (L-L_E)(L-L_E)^\top\succeq0.
$$
For every $|s|\le1$ define
$$
 W=I-v^2ss^\top,\qquad
 A=v^2-\frac{(1-t)(v^2-|f|^2)}{1+s\cdot f},\qquad
 B_s=A-\operatorname{tr}(WJ_E).
$$
One has
$$
 \operatorname{tr}(W\Delta)\le B_s
 =\int_{\rm success}\frac{v^2-|P|^2}{1+s\cdot P}\,dP_0. \tag{1}
$$
Indeed $X^\top W X/(1+s\cdot X)=v^2(1-s\cdot X)-(v^2-|X|^2)/(1+s\cdot X)$. Integrate, use $E_0X=0$ and retain the actual null. Equality requires $|X|=v$ almost surely on success.

**Scalar bound.** At $s=m/|m|$ put $j=s^\top J_Es$ and $\psi(j)=A-(1-v^2)j$. The proof of RC4 with the full statistic E applies whenever $2\sqrt{1-v^2}\,j>\psi(j)>0$. The true longitudinal information is at least j, and (1) limits the transverse trace as that longitudinal entry increases. Hence $C_E\ge1/j+4/\psi(j)$.

**Matrix bound.** Choose any q with $D=W-qq^\top\succ0$. Cauchy–Schwarz on $J^{-1/2}$ and $J^{1/2}\sqrt D$ gives, for a lower bound $\Gamma\le q^\top\Delta q$ valid throughout the comparison class,
$$
 C\ \ge\ \operatorname{tr} J^{-1}
 \ \ge\ \frac{(\operatorname{tr}\sqrt D)^2}{\operatorname{tr}(DJ)}
 \ \ge\ \frac{(\operatorname{tr}\sqrt D)^2}
 {A-q^\top J_E q-\Gamma}. \tag{2}
$$
Use $\Gamma=0$ under the energy constraint alone. At equality for this choice one needs full report length, $J^{-2}$ proportional to D and $q\cdot L=q\cdot L_E$ almost surely. Singular experiments have infinite coefficient. RR3 applies uniformly, also to sequences of legal choices depending on N, because all these effects lie in a common strict domain.

## MY2 · PROVED · Chord construction and an upper bound for energy alone

First ignore raw word budgets and fix s. For the energy marginal alone, every positive semidefinite increment satisfying (1) is attainable at that s. For a unit vector h and a conditional mean P on success, take the chord
$$
 X=P+r(I+P s^\top)h,\qquad |X|=v .
$$
Use its two ends with center weights giving mean P, by linear interpolation in r. If $|P|=v$ use P itself. The direction is nonzero since $1+s\cdot P>0$. These choices are measurable by the quadratic formula. Direct subtraction gives $L-L_E=r h/(1+s\cdot X)$. Thus all the increment is in direction h and (1) is saturated, yielding $B_s hh^\top/(h^\top Wh)$. Mix such choices by a spectral decomposition of the desired increment, with weight $x h^\top Wh/B_s$ for eigenvalue x, using the unresolved mean P for any unused weight. At $B_s=0$ no increment is needed. Distinct chord ends can be issued as distinct angles, or on disjoint angular intervals by a state-independent draw. Only $(k,\lambda,\theta)$ is reported. This construction prescribes the angle freely.

**A specific energy design.** Use unit s and nonzero q in the x,z plane. Write $n=q/|q|$, $h=(n_z,-n_x,0)$ and let $e_y$ be the remaining unit axis. Use only the h and $e_y$ chords, for
$$
 J=J_E+xhh^\top+y e_y e_y^\top,\quad
 c=h^\top Wh,\quad cx+y=B_s .
$$
All energy effects are real so $J_E e_y=0$. With $j=n^\top J_E n$, $k'=n^\top J_E h$, $l=h^\top J_E h$, choose
$$
 y=\frac{B_s+c(l-k'^2/j)}{1+\sqrt{c(1+k'^2/j^2)}},\qquad
 x=(B_s-y)/c .
$$
These values are positive in MY5. They minimize $1/j+(1+k'^2/j^2)/(l-k'^2/j+x)+1/y$, the inverse trace at s, along this split. The h chord has weight $\omega=cx/B_s$ independent of the label. Both chords preserve $q\cdot L=q\cdot L_E$ at s.

**Controlling the worst state.** Write $F=\operatorname{tr}J^{-1}$, $g=\nabla F(s)$, $\tau=1/y^2$, $R=J^{-2}-\tau D$ and $g_q=E_0[P(q\cdot L_E)^2]$ including the null. Then
$$
 \left|g-\tau\left(-2v^2 Js-
 \frac{(1-t)(v^2-|f|^2)f}{(1+s\cdot f)^2}-g_q\right)\right|
 \le\|R\|_F\,\frac{v\operatorname{tr}J}{1-v}. \tag{3}
$$
Insert $\tau D+R$ in RR2 (3). The W term uses $E_0X=0$, $E_0[X(s\cdot X)/(1+s\cdot X)]=Js$ and full visibility on reports. The q term follows by conditioning on E. Bound the remaining quadratic form by the Frobenius norm and use $|f|<v$. Reflection of y preserves this design in direction space, hence $g_y=0$. The global upper bound on its coefficient is
$$
 F(s)+|g|-g\cdot s
 =F(s)+\frac{(g_xs_z-g_zs_x)^2}{|g|+g\cdot s}
$$
by the RR2 tangent inequality, using the positive denominator checked below. This controls every state without assuming s is a maximizer.

## MY3 · PROVED · A second marginal forces positive score variance

Work at fixed $\lambda$ using the successful center measure per $d\lambda$, of total mass t. This is well defined almost everywhere by the common weight marginal and disintegration on the stated Borel spaces. Write effect coordinates as $(w,b)$ with center weight w and vector coefficient b. Let $r_i=J_{\rm ap}^*u_i$ be the real JT2 columns, $r_{-i}=r_i$, and put
$$
 B((a,c),(b,d))=\tfrac\eta2(ab+cd,\ v(ad+bc),\ v(ab-cd),\ 0),
 \quad V_i=B(r_i,r_i).
$$
At energy i the prescribed effect per $d\lambda$ is $(1-\lambda)V_i+\lambda V_{i+1}$. In particular the central pair $-1,0$ sums to $V_0+V_1$ independent of weight. Let $(w_T,b_T)=(t,tm)-V_0-V_1$ describe the other energies and $p_T=b_T/w_T$.

Choose the angular event $D_\theta=\{|\theta-\pi|\le\pi/8\}$. Its prescribed effect per $d\lambda$ is
$$
 (w_D,b_D)=\tfrac18(t,tm)-
 \frac{4\sin(\pi/8)}{\pi}\sqrt{\lambda(1-\lambda)}
 \sum_{i\ge0}B(r_i,r_{i+1}). \tag{4}
$$
Expand the JT1 projectors. Reflection interchanges each pair of adjacent columns and cancels the sine coefficient. The two cross terms and two reflected blocks give the factor four. The integral of cosine over the event with normalized circle measure is $-\sin(\pi/8)/\pi$.

Let $Y=q\cdot L$, $H_i=q\cdot L_E$ at energy i. Set $d=(3/4,-1,0)$ and $\alpha=-12/5$. For a number c satisfying
$$
 c\ge v|d-\alpha(q-H_i s)|+\alpha H_i,\qquad i=-1,0,
$$
the contrast cap implies on both central blocks
$$
 d\cdot X-c\le \alpha(1+s\cdot X)(Y-H_i).
$$
The right side in the condition for c decreases with $H_i$, since $v|s|<1$ and $\alpha<0$. It suffices to insert any common lower bound on those two scores.

On the other blocks, the integral of $d\cdot X-c$ over the event is bounded above by
$$
 T_c=\frac{w_T}{2}\left(u+\sqrt{u^2+|d|^2(v^2-|p_T|^2)}\right),
 \qquad u=d\cdot p_T-c .
$$
Indeed integrate the positive part and bound its absolute-value term by the root second moment, using the mean $p_T$ and the length cap. Thus if $b_D\cdot d-cw_D-T_c>0$, the central blocks have to supply at least this amount.

Under the state-s successful measure per $d\lambda$, let $p_D=w_D+s\cdot b_D$ and $p_S=t(1+s\cdot m)$. The integral of $Y-H_i$ on each entire energy block vanishes. In the central integral against this difference replace the event indicator by its difference from $p_D/p_S$. Its squared integral norm on the central blocks is bounded by the full successful value $p_D(1-p_D/p_S)$. Cauchy–Schwarz now proves
$$
 q^\top\Delta q\ \ge\
 \int_0^1 \frac{[d\cdot b_D-cw_D-T_c]_+^2}
 {\alpha^2 p_D(1-p_D/p_S)}\,d\lambda . \tag{5}
$$
Here c may vary measurably with weight. We use only strips with both probabilities strictly separated from the degenerate cases and put the bound zero elsewhere. This argument uses the two operator marginals and no regularity of the unknown joint measure. It rules out keeping the projected score fixed when the right side is positive.

## MY4 · PROVED · Charging the energy construction to the same receiver

For this paragraph use the projected allocation forms $h,z$ of [SA1](../phase-015-spatial-scores/ALLOCATION.md), distinct from the chord direction. Put $H=E_\nu[h]_+$, $Z=E_\nu[z]_+$ evaluated on $(1,X_x,X_z)$ at successful labels. The MY2 law is reflected in y. With $\bar M,r_c,u,\ell,\delta_A,\delta_B$ as in [AT2](../phase-017-asymmetric-records/TEMPORAL.md), define
$$
 S=\bar M-(r_c+u)H+uZ .
$$
When $tS\ge1$, mix rules S and R of SA1 with weights $1/(tS)$ and $1-1/(tS)$. Both use 110 density $[z]_+$. Rule S takes mean B density $\min(M,[N]_+)$ and rule R takes zero. Use their individual reflected splits and multiply each resulting density by $t\,d\nu$ to obtain the word kernel. The two B loads are each one. AT2 checks all other capacities at the full mass using the common mean and reflection. Unused probability goes to the single null and 000 always fails. The resulting price is
$$
 t\ell(1,m_x,m_z)+\delta_B+\delta_A tZ . \tag{6}
$$

For the planar chord component AT2 gives $H_{\rm pl}<1.15$. Its mean is m. For $z=z_0+d_z\cdot X$ the same second-moment estimate as in MY3 gives
$$
 Z_{\rm pl}\le
 \tfrac12\left(\bar z+\sqrt{\bar z^2+|d_z|^2(v^2-|m|^2)}\right).
$$
For the y chord, X has exactly the planar projection of P since $s_y=0$. Apply the forms homogeneously to $V_i$, writing $h_i,z_i$ here for the resulting weighted values. The signs are $h_0>0>h_1$ and $z_0,z_1<0$. Over the central pair the integral of the positive part of the interpolated h is $h_0^2/(h_0-h_1)$ by integrating the two linear triangles. The z contribution vanishes. In the remaining energies use convexity to bound each interpolated positive part by the interpolation of the positive parts. The remaining copy of $V_1$ contributes zero to both. With $w_i$ the mass of $V_i$ and $R_2=t-w_0-2w_1$ this gives
$$
 tH_y\le h_0^2/(h_0-h_1)+R_2\max[h]_+,\qquad
 tZ_y\le R_2\max[z]_+ ,
$$
where maxima are on the v ball. Combine the planar and y bounds with weights $\omega,1-\omega$ from MY2. This prices a rule on the actual output coordinates with only the energy–weight marginal fixed. Its freely assigned angles cannot be used as extra labels in the two-marginal problem.

## MY5 · NUMERICAL · Certified separation and controls

At either off ceiling **0.370 or 0.42**, the [interval output](experiments/conditional.txt) gives
$$
 1861.84829650<C_E<1861.84830084,\qquad
 C_{E\theta}>1861.91503897,\qquad C_{E\theta}-C_E>0.06673 .
$$
The last two bounds are one-sided. The optimum under both constraints could be larger. These are asymptotic squared Bloch error coefficients for the stated logical calibration. No physical control on an unobserved label or inference of the source status is used.

**Inputs and selected tests.** The scalar test of MY1 gives $j>0.00858519$, $\psi(j)<0.00244068$ and a coefficient above 1755.37402. The matrix test uses
$$
 s=(2a,1-a^2,0)/(1+a^2),\quad a=-392536/10^6,\qquad
 q=(19464045,986670911,0)/10^9 .
$$
Here $A\simeq0.01098762856$, $q^\top J_E q\simeq0.00856083392$, $\operatorname{tr}\sqrt D\simeq2.1256348387$. Since D has y eigenvalue one, the planar block contributes $\sqrt{\operatorname{tr}D_{\rm pl}+2\sqrt{\det D_{\rm pl}}}$. The energy upper bound uses $\omega$ between 0.20158645 and 0.20158646. In (3) the remaining gradient error is below 0.002874 in norm, separately from interval uncertainty in $g_q$. The estimator can use RR2 at the displayed reference s with the tangent bound on its squared error. For the implementation (6), $H<0.911$, $tZ<0.09827$, $tS>1.0688$ and the off probability is below **0.369924**. The hardware inputs use the [projected forms](../phase-015-spatial-scores/experiments/spatial.txt), $\bar M>4.55$, $r_c+u<2.375$ from AT2 and those forms, and the [common price floor](../phase-019-optimal-reconstruction/experiments/precision.txt) below 0.369458. Thus the optimum with only energy and weight fixed is bracketed on BR2 itself.

For (5) use $[i/1000,(i+1)/1000]$ for $420\le i<500$ and their reflections about $1/2$. On a strip with left endpoint l, take c at the score of $l V_0+(1-l)V_1$. This is the smaller endpoint score because $V_0$ has strictly higher score than $V_1$, the ratio of linear functions is monotone and reflection swaps the blocks. The same c works on the reflected strip. Enclose $\sqrt{\lambda(1-\lambda)}$ by its endpoint bounds on each strip. Use only positive lower endpoints for the excess in (5). This gives $\Gamma>8.699\cdot10^{-8}$, excluding the equality condition of MY1 even after allowing arbitrary angle–energy correlations. The reported difference subtracts the **upper** bound for energy alone from the joint lower bound.

**Integration and tail error.** The [standalone program](checks/conditional.py) uses the interval arithmetic, JT4 Gram enclosures and independently evaluated sine and cosine integrals of [RC3](../phase-019-optimal-reconstruction/ROTOR.md). It was read before execution. Reproduce from this directory with the Python standard library.

    python3 -I -S -B -W error checks/conditional.py

For $0\le i<10$ let $(w,b)=(1-\lambda)V_i+\lambda V_{i+1}$ and $w+s\cdot b=a_0-\delta\lambda$ with $a_1=a_0-\delta$. The program checks $a_0>a_1>0$ for each retained pair at the tested states. Integrate $bb^\top/(w+s\cdot b)$ and $b(q\cdot b)^2/(w+s\cdot b)^2$ over weight, doubling by reflection. These give the required report parts of $J_E$ and $g_q$. The moments of $\lambda^j$ against the first and second reciprocal powers of the denominator obey
$$
 I_0=\frac{2}{\delta}\operatorname{atanh}\frac{\delta}{a_0+a_1},
 \quad I_{j+1}=\frac{a_0 I_j-1/(j+1)}{\delta},\qquad
 K_0=\frac1{a_0 a_1},\quad K_{j+1}=\frac{a_0 K_j-I_j}{\delta}.
$$
Include the null separately. The unresolved mass W' and its mean P' follow by subtracting the retained pairs from $(t,tm)$. Here $W'<0.000007709$. Include its pooled information and pad every entry by
$$
 \frac{W'(v^2-|P'|^2)}{(1+s\cdot P')(1-v^2)}
$$
using (1) on that group alone. For $g_q$ each omitted component is bounded by $W'v^3|q|^2/(1-v)^2$. In (4) bound the remaining scalar coefficient by $W'/2$ and each vector component by $vW'/2$ by Cauchy–Schwarz and $2|r_i||r_{i+1}|\le|r_i|^2+|r_{i+1}|^2$. These estimates control the entire countable spectrum. The printed endpoints use outward rounding at eleven decimals. The thresholds above use the unrounded intervals.

**Choices after inspection.** The central-pair lower bound of RD5 and then the full longitudinal test lost information in the transverse plane. A preliminary floating search used the ten pairs without the tail for (2), parametrizing $s$ and the direction of q by the rational circle map above. From parameters $(-0.05,-0.05,0.97)$ for the two directions and the length of q, try all coordinate displacements with signs $-1,0,1$ and steps $(0.1,0.1,0.01)$. Keep a strict improvement among positive definite tests, otherwise halve all steps, for 250 rounds. Round to the displayed trial parameters. A search for an angular violation from the projected score range alone was inconclusive. At half weight, enforcing that score at the central energies while accounting for the nearly pure residual suggested a conflict near angle $\pi$. The planar witness, arc width and weight strips in MY3–MY5 were chosen after this inspection. The proof uses the explicit inequalities at the retained constants and requires no search optimality. Neither the weaker constraint on energy index alone nor an off-code calibration is evaluated here.

## MY6 · NUMERICAL · Two simultaneous projections strengthen the bound

The [final calculation](experiments/conditional.txt) gives, at both budgets,
$$
 \boxed{ C_{E\theta}>1909.54567,\qquad C_{E\theta}-C_E>47.69737 . }
$$
Here is the certificate. Use the rational circle map in MY5 with $a=-247234/10^6$, and set
$$
 q=(282891,875732,0)/10^6,\qquad
 p=(-536396,454196,0)/10^6 .
$$
Let T retain angle and weight, with failure separate as before. Use $J_T$ for its information, $Y=q\cdot L$, $Z=p\cdot L$, $H=E_s[Y\mid E]$, $K=E_s[Z\mid T]$. Replace D in (2) by $D=W-qq^\top-pp^\top\succ0$. The same trace argument gives
$$
 C_{E\theta}\ge
 \frac{(\operatorname{tr}\sqrt D)^2}{A-q^\top J_Eq-p^\top J_Tp-\Gamma},
 \qquad
 \Gamma\le E_s[(Y-H)^2+(Z-K)^2]
 \tag{7}
$$
for any uniform lower bound on the two squared residuals. Each subtracted projection uses its own conditional expectation. No assumption of independence or orthogonality between the two statistics is involved. The new tests replace the earlier ones, so their variance corrections are not added to (5).

**Angular information.** Let $R=\sum_{i\ge0}B(r_i,r_{i+1})$. By the expansion used for (4), the time marginal per $d\lambda\,d\theta/(2\pi)$ is
$$
 (w,b)=(t,tm)+2uR,\qquad u=2\sqrt{\lambda(1-\lambda)}\cos\theta .
$$
The reference product measure makes u uniform on $[-1,1]$ by the sphere parametrization of RC1. Write $w+s\cdot b=a_0+a_1u$ and $p\cdot b=c_0+c_1u$. Subtract $(c_0/a_0)(a_0+a_1u)$ from the numerator before squaring. Integration yields
$$
 p^\top J_T p=
 \frac{(1-t)(p\cdot f)^2}{1+s\cdot f}+
 \frac{c_0^2}{a_0}+
 \frac{(c_1-c_0a_1/a_0)^2}{a_0}
 \sum_{j\ge0}\frac{(a_1/a_0)^{2j}}{2j+3}.
$$
Use 40 terms and bound the remainder by the next term divided by $1-(a_1/a_0)^2$. This positive series reduces the interval cancellation in a direct logarithmic formula. With $\Gamma=0$ the lower bound already exceeds **1908.65646**.

**Which energy projections can occur?** At fixed $0\le\lambda<1/2$ let $h_0$ be the q score of $(1-\lambda)V_0+\lambda V_1$, and let $h_1$ be the maximum of zero and the q score of $\lambda V_0+(1-\lambda)V_1$. Here the q score of an effect $(w,b)$ means $q\cdot b/(w+s\cdot b)$. The first score exceeds the second on the strips used below, as checked directly. All noncentral energy scores are nonpositive. Indeed in JT2 the ratio of the second to first component of $r_i$ for $i\ge1$ is the mean of $2\cos(\pi x)-1$ with weight $W_0(x)x^2/(i^2-x^2)$ on $(0,1)$, where $W_0(x)=2\cos(\pi x/2)\operatorname{sinc}(x)$. Even before multiplying by the increasing factor $1/(i^2-x^2)$ that mean is below $-1$, since
$$
 \int_0^1 W_0(x)x^2\,2\cos(\pi x)\,dx
 =\frac{(2/5)^2-(2/3)^2}{\pi^3}<0 .
$$
The decreasing integrand in the mean makes its covariance with the increasing factor nonpositive. The two planar vector coefficients of $V_i$ are therefore negative and both components of q positive. Consequently H equals $h_0$ or lies below or at $h_1$. At the reflected weight the central indices exchange roles.

**Residual obstruction.** Condition on T at a successful label under $P_s$, and put $r^2=E_s[(Y-H)^2+(Z-K)^2\mid T]$ with $r\ge0$. Write $\bar Y=E_s[Y\mid T]$, known from the angle effect. Solve $\alpha q+\beta p=e_z+v s$ for the two planar coefficients, obtaining $\alpha\simeq0.95510$, $\beta\simeq0.61926$. The cap $X_z\le v$ implies $\alpha Y+\beta Z\le v$ at every report. On $\{H=h_0\}$ the squared residual is thus at least $[\alpha h_0+\beta K-v]_+^2/(\alpha^2+\beta^2)$. In addition
$$
 \bar Y-r\le E_s[H\mid T]\le h_1+(h_0-h_1)P_s(H=h_0\mid T).
$$
The first inequality is Cauchy–Schwarz. When $g=\bar Y-h_1>0$ and $\kappa=[\alpha h_0+\beta K-v]_+^2/[(\alpha^2+\beta^2)(h_0-h_1)]>0$, it follows that $r^2\ge\kappa(g-r)$ and
$$
 r\ge\frac{2g}{1+\sqrt{1+4g/\kappa}} .
$$
Use zero elsewhere. This estimate depends on the gap between two possible energy scores and on the contrast cap at the same angle. It survives arbitrary singular correlations.

**Integration and search record.** The [program](checks/conditional.py) encloses this last squared bound times $w+s\cdot b$ on rectangles of weight width $1/500$ from 0 to 0.32 and angle width $\pi/64$ from 0 to $\pi/2$. The limits on $h_0,h_1$ use monotonicity of the linear ratios, verified by the ordering of the scores of $V_0,V_1$. Cosines are enclosed by repeated half-angle bisection on the first quadrant. Use the same bounds for the reflected weights and negated angles because both prescribed measures have these symmetries up to relabeling, irrespective of the unknown joint law. Each rectangle thus has combined reference mass $2/(500\cdot64)$. Ignore all cells lacking strict positivity checks. The integrated residual floor exceeds $8.8675\cdot10^{-7}$. The final comparison subtracts the MY5 upper bound on $C_E$ from (7).

These tests were chosen after the one-projection calculation. For the preliminary floating search on (7) with $\Gamma=0$, use the MY5 circle parametrization for s and the directions of q and p. Start the five parameters (state, q direction, q length, p direction, p length) at $(-0.4,0.02,0.97,-0.35,0.1)$ with steps $(0.1,0.03,0.01,0.06,0.02)$ and the same displacement search for 600 rounds. A diagnostic allowing the split of $qq^\top+pp^\top$ to depend on weight gave little change. The contrast violation for simultaneous conditional scores near the positive z pole motivated the last correction. The interval proof requires only the displayed fixed trials. The bound does not establish equality for the two-marginal optimum.
