# When the source-off budget limits centered reconstruction

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 018-14](../../05-meta-and-planning/ROUTES-INDEX.md), [previous decision](../phase-018-receiver-dependence/FINAL-MEMO.md) and [design](DESIGN.md). Searched the project and [brief D1–D2](../../01-context/RESEARCH-BRIEF.md) for minimax reconstruction, Fisher information, yield, background constraints, support cuts, marginal effects and kinetic energy. [SA1–SA4](../phase-015-spatial-scores/ALLOCATION.md) give the allocation inequalities, [SE2](../phase-015-spatial-scores/ELECTRON.md) prices the repetitions for a fixed uniform law, and [AZ1–AZ4](../phase-017-asymmetric-records/ZAK.md) distinguish two spatial preparation requirements. Optimizing the law under an off budget changes 015-14 and 018-9. See the [phase bibliography](bibliography/) for comparisons. No priority claim.

**Scope and choices after inspection.** Keep [BR2](../phase-014-background-floor/RECEIVER.md), the ideal sea and the [design](DESIGN.md) conventions. This is an additional yield range below the full temporal center mass. Take a centered successful law $t(1,v n)\,d\nu$, $E n=0$, $\|n\|\le1$, $v=0.133$, in x,z,y order. Failure has probability $1-t$ on every input. B is the unconditional probability ceiling on reports on a separate source-off trial. The choice $t=0.36$ reuses the earlier $q=0.45$ check. The two tighter budgets below were selected to test a worst pure state and a worst interior state. No sample data enter the selection.

## RA1 · PROVED · Sharp reduction to one projected moment

Use SA1 notation with $r_c=a_f/b_f$ in place of r. Write
$$
 h(1,v n_x,v n_z)=R(X-d),\qquad
 e=\frac{(h_x,h_z,0)}{\sqrt{h_x^2+h_z^2}},\quad X=e\cdot n,\quad
 R=v\sqrt{h_x^2+h_z^2},\quad d=-h_0/R.
$$
Here $0.3022<d<0.3023$. Define
$$
 H=R E[(X-d)_+],\qquad
 B_0=t(\ell_0+\delta_B M_0),\qquad
 k=\tfrac12 tR(\delta_A-r_c\delta_B)>0 .
$$
Every decoder satisfies
$$
 P_{\rm off}\ \ge\ B_0+2kH/R . \tag{1}
$$
Indeed at a label the 110 density a is at least zero and the mean b of the 101,011 densities satisfies $b\le \min(M-r_c a,N+u a)$. Minimize $\delta_A a+\delta_B b$ by taking b at its upper bound. On the increasing branch the slope in a is $\delta_A+u\delta_B<0$ and on the decreasing branch it is $\delta_A-r_c\delta_B>0$. The minimizer is $a=[h]_+$, $b=M-r_c[h]_+$. Integrating gives (1) without imposing any reflection on the competing law or its decoder.

For a y-reflected law use rule T of SA1 with these densities. Fill the remaining means $p_F,p_C,p_G$ by the projected equations there. Split B and C by the factors $1\pm v n_y/(b_y b+c_y p_C)$, plus on 101 and 100. SA1 verifies pointwise positivity and the effect identity on the entire ball. Reflection removes the odd terms from the loads. The probabilities to report at all, in order F, A, each B, each C, G, are
$$
 t\left(0,\ H,\ M_0-r_cH,\quad
 c_0-b_c M_0+(b_c r_c-a_c)H,\quad
 g_0-b_g M_0+(b_g r_c-a_g)H\right). \tag{2}
$$
For the label kernel multiply each individual density by $t\,d\nu$, assign all unused probability to failure and always fail on 000. There is no source indicator and no randomization flag in the output.

By the chord bound on $[-1,1]$ and centering, $H\le R(1-d)/2<0.906$. From the [BR2 coordinates](../phase-014-background-floor/experiments/certificate.txt) and [SA bounds](../phase-015-spatial-scores/experiments/spatial.txt), the last entry before scaling is less than $2.567-0.564(2.682)+(0.565(1.564)+0.458)0.906<2.28$. For C the SA2 ceiling is below 0.761 for $t\le(1+b_g)/g_0$. Thus for $0<t\le1/M_0$ every such reflected law attains (1) with all seven budgets respected. Beyond this range the same argument works up to $t=0.382$ whenever $t(M_0-r_cH)\le1$.

## RA2 · PROVED · The active budget curve

Fix $0<t\le1/M_0$. Below $B_0$ the problem is infeasible. Otherwise set
$$
 B_{\rm iso}=B_0+k(1/3-d),\qquad
 D=\min\{1/3,d+(B-B_0)/k\}.
$$
For $-v\le b\le v$ put
$$
 g_D(b)=\frac{(1-b^2)(1+db)}{D+db}+\frac{4(1+db)}{1-D}.
$$
Here b denotes a state coordinate, separate from the allocation density of RA1. The sharp asymptotic coefficient of the squared Euclidean Bloch error per incident copy is
$$
 \boxed{\displaystyle \lim_{N\to\infty}N R_N^*(t,B)
       =\frac{g_D(b_*)}{t v^2},\qquad
 b_*=\arg\max_{-v\le b\le0}g_D(b).} \tag{3}
$$
The infimum defining $R_N^*$ allows the law and estimator to depend on N as in the design. At and above $B_{\rm iso}$ the value is $9/(t v^2)$. In the active band it is strictly larger. RA3 gives the attaining rule and a finite-sample upper bound.

**Information converse.** In parameters $c=v r$, where r is the input Bloch vector, the Fisher matrix per incident copy is $tJ(c)$ with
$$
 J(c)=E\left[\frac{nn^\top}{1+c\cdot n}\right].
$$
The null score is zero. First suppose $B\le B_{\rm iso}$. At $c=b e$, $-v\le b\le0$, let $A=e^\top J(c)e$. The transverse trace is at most
$$
 E\frac{1-X^2}{1+b X}=1-(1-b^2)A ,
$$
using $E X=0$. There is a sharp bound
$$
 A\le A_D(b)=\frac{D+d b}{(1-b^2)(1+d b)} . \tag{4}
$$
To see it, replace each X by a lottery on its two adjacent knots in $-1,d,1$ preserving its expectation. This preserves H and increases or leaves unchanged the expectation of $X^2/(1+bX)$, whose second derivative is $2/(1+bX)^3$. The resulting law has mass $H/[R(1-d)]$ at $+1$. By centering, it is a mixture with fraction $\tau=2H/[R(1-d)]$ of equally weighted poles and remaining fraction on $-1,d$ with respective weights $d/(1+d),1/(1+d)$. Substitution gives (4) with $d+(1-d)\tau$ replacing D. This value is at most D by (1).

For nonsingular information, Cauchy–Schwarz on the transverse pair bounds the sum of the three reciprocal diagonal entries from below by the left side of
$$
 \frac1A+\frac4{1-(1-b^2)A}\ \ge\ g_D(b).
$$
The left side decreases up to $A_D(b)$ since
$$
 2(D+d b)\le(1-D)\sqrt{1-b^2}.
$$
Indeed after division by $1-D$ the left side is at most $1-2d|b|\le1-b^2$. Equality in the reciprocal bound is obtained at $A_D$ and equal transverse entries with full trace available. For $B>B_{\rm iso}$ just take $c=0$ and use $\operatorname{tr}J(0)\le1$ to get nine.

**Uniform limit, including biased estimators.** For a positive definite matrix, the diagonal of the inverse dominates the reciprocals of the diagonal by Cauchy–Schwarz. Thus the calculation bounds the trace of the inverse information at $c=b e$ from below. A singular design already has infinite asymptotic coefficient by [RR1](RISK.md). At $v=0.133$ the experiment is strict in the sense of RR1. The information per incident copy in Bloch coordinates is $tv^2J(v r)$, so [RR3](RISK.md) gives the required lower bound in (3), allowing the attaining state on the boundary by continuity. Its information inequality is uniform over designs even when selected afresh for each N.

## RA3 · PROVED · Attainment and recovery

Use the knot mixture above with $\tau=(D-d)/(1-d)$. At latitude $X=d$ split the mass equally over the four directions
$$
 d e\ \pm\sqrt{1-d^2}\,f,\qquad
 d e\ \pm\sqrt{1-d^2}\,y,
$$
where y is the transverse y axis and f is a unit vector in the x,z plane perpendicular to e. At the poles use $\pm e$. This centered reflected law has $H=R(D-d)/2$. Use (2) at its actual H. The off probability is exactly $\min(B,B_{\rm iso})$.

At $c=b e$ the information per report has eigenvalue $A_D(b)$ on e and two equal eigenvalues $(1-D)/(2(1+db))$ transversely. Hence $\operatorname{tr}J(b e)^{-1}=g_D(b)$. Direct differentiation gives
$$
 g_D'(0)=d\left[\frac4{1-D}-\frac{1-D}{D^2}\right]\le0,\qquad
 g_D''(b)=-2-\frac{2(1-D)(D^2-d^2)}{(D+d b)^3}\le-2 .
$$
The maximizer on the full interval is unique. It is $-v$ if $g_D'(-v)\le0$, and otherwise the root of $g_D'=0$ between $-v$ and zero, including zero when $D=1/3$.

**Estimator.** Put $c_*=b_* e$, $J_*=J(c_*)$. First form the [RR2](RISK.md) sample average
$$
 \tilde r=\frac1v\left(c_*+\frac1{Nt}\sum_{\text{reports }i}
                 \frac{J_*^{-1} n_i}{1+c_*\cdot n_i}\right).
$$
Every incident copy contributes to N. The sum term divided by $Nt$ has expectation $c-c_*$ by centering, so this estimator is unbiased. Its squared error obeys
$$
 Nt v^2 E_r\|\tilde r-r\|^2
 =g_D(b_*)+g_D'(b_*)(b-b_*)-t\|c-c_*\|^2,\qquad b=e\cdot c .
$$
Indeed the uncentered second moment term is $E[(1+c\cdot n)\|J_*^{-1}n\|^2/(1+c_*\cdot n)^2]$. This is affine in c and invariant under quarter turns about e. At $c_*$ it equals $\operatorname{tr}J_*^{-1}$ and its axial slope follows by differentiating $\operatorname{tr}J(b e)^{-1}$. The slope term in the risk is nonpositive by the location of $b_*$. Hence the vector
$$
 \frac{\sqrt N\,\tilde r+c_*/v}{\sqrt N+1}
$$
has squared bias at most the saving in variance from the negative squared displacement. Project this vector onto the closed unit Bloch ball. As in RR3, the resulting risk is at most $g_D(b_*)/[t v^2(\sqrt N+1)^2]$. One can use the zero estimate if this exceeds one. Together with the converse this proves (3).

**Binding and isotropy.** For $D<1/3$ the function $g_D(b)$ is strictly decreasing in D at every $b\in[-v,0]$ by the strict inequality following (4). Thus a smaller allowed off probability strictly increases the optimal coefficient throughout the active band. Any fixed law attaining that coefficient must have $H=R(D-d)/2$, unit length and $X\in\{-1,d,1\}$ almost surely. Otherwise the axial bound at $b_*$ is strict by (1), the transverse trace bound or strict convexity in the lottery step. This does not require a unique azimuthal distribution. At the center the largest possible weakest Fisher eigenvalue per incident copy in Bloch coordinates is $tv^2 D$. Inequality (4) at zero bounds it by the e entry and the constructed design attains it. For loose caps the trace bound gives the same conclusion at $D=1/3$.

In fact $B_{\rm iso}$ is the smallest price of full-visibility second-moment isotropy up to
$$
 t\le\frac1{W_{\rm iso}},\qquad
 W_{\rm iso}=M_0-r_cR(1/3-d)/2 .
$$
For necessity use the knot bound at zero before imposing a budget, giving $1/3\le d+2H/R$. For sufficiency RA1 applies at $H=R(1/3-d)/2$ as long as $tW_{\rm iso}\le1$. The same price is necessary for the coefficient nine in units $1/(tv^2)$ since the central information must then have trace one and three equal eigenvalues. The smaller interval $t\le1/M_0$ in (3) ensures feasibility all the way down to $B_0$. No continuation of that active formula past its stated range is assumed.

## RA4 · NUMERICAL · Two active settings

Use $t=0.36$, with $1/M_0\simeq0.37279644$ and $1/W_{\rm iso}\simeq0.38177601$. Here $R\simeq2.59550538$, $d\simeq0.30222893$, $k\simeq0.0163483704$, $B_0\simeq0.3300998846$ and $B_{\rm iso}\simeq0.3306083910$. The rows marked by these two thresholds refer to their exact definitions. For interior maxima solve
$$
 -\frac{2b(1+d b)}{D+d b}+\frac{d(D-1)(1-b^2)}{(D+d b)^2}+\frac{4d}{1-D}=0.
$$
The following figures use the [BR2 intervals](../phase-014-background-floor/experiments/certificate.txt) and [spatial coefficients](../phase-015-spatial-scores/experiments/spatial.txt). See also the [interval check](checks/precision.py) and [receipt](experiments/precision.txt). Values are rounded for display. The center column gives $\operatorname{tr}J(0)^{-1}/(tv^2)$ for the chosen law.

| Off ceiling | D | Worst axial coordinate $b_*$ | Center | Optimal coefficient |
|---|---:|---:|---:|---:|
| $B_0$ | 0.302229 | −0.133 | 1419.79 | 1429.05 |
| 0.3302 | 0.308353 | −0.133 | 1417.44 | 1423.79 |
| 0.3304 | 0.320586 | −0.08619 | 1414.36 | 1415.85 |
| $B_{\rm iso}$ | 1/3 | 0 | 1413.31 | 1413.31 |

At 0.3302 the derivative at $-v$ is below $-0.15$. At 0.3304 the derivative is positive at $-0.08620$ and negative at $-0.08618$. Thus the worst state moves from a pure pole to the interior before reaching the center. Both chosen budgets bind with strict capacity slack on every charged word. The largest loads are about 0.96120 and 0.95227 on each of 101 and 011 respectively. At this same yield the fixed uniform JR17 law requires off probability [above 0.33407](../phase-015-spatial-scores/experiments/spatial.txt). It would be infeasible even at the least off cost of an optimal isotropic design. This gap separates the costs of two laws that agree in central information. The active examples do not assert a price penalty at the different common yield in the design.

## RA5 · PROVED · Spatial interpretation and its limits

In vacuum take the [AZ1](../phase-017-asymmetric-records/ZAK.md) Zak transform of a fixed-spin electron with cell length L. Its variables are the normalized position within a cell $s\in(0,1)$ and $\phi=LP/\hbar\bmod 2\pi$. Use the six directions of RA3 with probabilities $w_j$ under their center law, allowing zero weights. Choose orbital spinors $2u_j u_j^*=I+n_j\cdot\sigma$. Use the first normalized sine $g(s)=\sqrt2\sin(\pi s)$ and divide the angular circle into six equal bins. On bin j let $\chi_j$ be its first Dirichlet sine normalized under $d\phi/(2\pi)$ and set the Zak row to
$$
 Z(s,\phi)=\sqrt{2w_j}\,g(s)\chi_j(\phi)u_j^* .
$$
Its integrated effect on the bin is $w_j(I+n_j\cdot\sigma)$, summing to I by centering. Vanishing traces at the s endpoints and angular bin seams give the required matching and square-integrable weak derivatives. As in AZ1 the kinetic form is $\pi^2 I$ in units $\hbar^2/(2m_e L^2)$. The second position form uses $s+i\partial_\phi$ and is at most $10 L^2 I$, since the angular frequency is three, $s\le1$ and the real cross term vanishes. The orbitals need not have finite cell support. Independent erasure to retention t and independent replacement of each retained label with a sample from the center law with probability $1-v$ produce the requested target.

This low kinetic cost permits the angular marginal to carry the whole signal. To realize the same **undiluted** directions with both marginals blind, one can instead take six equal s slots as well. In slot i and bin j use the two normalized first sines, with spinor indexed by $l=(i+j)\bmod6$ and prefactor $\sqrt{2w_l/6}$ as in AZ1. Summing over slots or bins gives a scalar marginal because each index occurs once. Pool by l before dilution. Now the kinetic form is $36\pi^2 I$ and the second position bound is still $10 L^2 I$. [AZ4](../phase-017-asymmetric-records/ZAK.md) precludes a scalar angular marginal at kinetic ceiling $4\pi^2 I$ for this nonantipodal finite ideal direction law if it is the entire fine direction support.

**One fixed spatial code for all the reported laws.** A lower energy construction with both marginals blind is possible when only the delivered record is prescribed. Take two equal s slots with normalized first sines and six angular bins as above. In the first slot assign the six unit vectors $\pm e,\pm f,\pm y$ once each. In the second assign the opposite vector in each bin. For the corresponding spinor use the product of the two normalized sines times its adjoint divided by $\sqrt6$. Each rectangle gives center mass $1/12$. Both marginals are scalar by the row and column sums. The kinetic form is $4\pi^2 I$ and the position second moment at most $10L^2 I$ by the preceding calculation. Pool rectangles sharing a direction. The resulting ideal direction U has uniform center law on the six axes, with $E U=0$ and $E UU^\top=I/3$.

Keep an independent reference efficiency $\eta=4/5$. For a target on labels l with center law $\nu$ and normalized effect vector $p(l)$ in the ball of radius v, use the following successful kernel after a reference report U, leaving all remaining mass on the single null.
$$
 K_U(dl)=\frac t\eta\big(1+3 U\cdot p(l)\big)\,\nu(dl).
$$
Its density is nonnegative because $3v<1$. Its total mass is $t(1+3U\cdot m)/\eta$ for $m=E_\nu p$. This is at most one for every centered law with $t\le\eta$. Moreover
$$
 \eta E\big[(I+U\cdot\sigma)K_U(dl)\big]
   =t(I+p(l)\cdot\sigma)\nu(dl).
$$
The same formula applies at nonzero mean whenever $t(1+3\|m\|)\le\eta$, in particular at the full temporal center mass even for $\|m\|=v$. This is a spatial realization of the logical law. It does not implement the time aperture on a spatial electron. The two moment identities also hold for the ideal uniform [JR17](../phase-012-joint-register/TRANSFER.md) reference, so it can be used with this new kernel under its own preparation and marginal assumptions.

Only the final labels and the null reach the estimator. The kernel starts from the ideal directions and produces the specified visibility in one operation. Applying the kernel after a separate visibility dilution would change the effects. This construction can change the law delivered by JR17 even though the input wavefunctions stay fixed. The spatial preparation and electronic simulation are alternative realizations. In the electronic experiment BR2 uses (2) and the label densities of RA1 to deliver the final law directly. It pays the off cost of that law alone and has no access to U, the source status or the spatial randomization.
