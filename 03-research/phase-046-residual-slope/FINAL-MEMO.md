# CLOSED · Order bounds and a singular change of slope

## Record check

[Design](DESIGN.md), [source screen](bibliography/), [PW1](../phase-045-positive-witness/FINAL-MEMO.md), [CS1–4](../phase-043-counter-slope/FINAL-MEMO.md). The incident rotation and finite control below are post-design consequences. No priority claim.

## RS1 — PROVED · An order formula on any fixed unital C*-algebra

Let A and B be two linear scores with bounded hermitian payoff lists over the same finite decisions. Use joint decision strings for delayed requests. Suppose a POVM E maximizes A and among such maximizers maximizes B. For any F put $R=A(E)-A(F)$ and $W=B(F)-B(E)$. For each score form the [PW1 residuals](../phase-045-positive-witness/FINAL-MEMO.md) at E, denoted P and Q respectively. Then
$$
 \lim_{r\downarrow0}\frac{\sup_{F:R\le r} W}{r}
 =\inf\{k\ge0: kP_j+Q_j\ge0\text{ for every }j\}.
$$
The empty infimum is infinite. Indeed the right side tests whether E maximizes $kA+B$ by linearity of PW1. This is equivalent to $W\le kR$ for every F. No positive gain at zero loss is possible. Any positive ratio at nonzero loss is preserved down to arbitrarily small losses by probabilistically mixing that F with E. This proves both directions even for unbounded ratios. In particular each finite Gram list gives a lower bound on the slope by testing the corresponding matrix pencil. All lists together give equality. If a finite price exists, its residuals are positive and their normalized Gram matrices obey the preparation constraints. This uses the actual competing scores rather than embedding an unrelated state. A null diagonal with nonzero cross entry on any list forbids that price.

## RS2 — PROVED · Biased sector

Use the charge refinement of CS1, with one-particle differences
$A_0=bI+LZ$ and $B_0=mI+HX+tZ$, $0\le b<L$, $0\le t\le m<H$, $m>0$. Scores are advantages, with payoff matrices $s A_0/2$ and $u B_0/2$ for sign strings $(s,u)$. Empty and double outcomes can attain their individual best values together, so they may be removed as constants. The primary maximum L forces the two sign marginals to be the Z projections since both primary eigenvalues are nonzero with opposite signs. Every refinement is therefore diagonal. Always guessing plus for the secondary task attains its best value m on this face, including at the tie.

In the Z basis the two primary residuals are
$P_+=\mathrm{diag}(0,L-b)$ and $P_-=\mathrm{diag}(L+b,0)$.
The secondary residuals are zero for plus and $B_0$ for minus. Thus the exact slope for $t<m$ is
$$
 K(t)=\max\left\{
 \frac{H^2+t^2-m^2}{(L-b)(m+t)},
 \frac{H^2+t^2-m^2}{(L+b)(m-t)}
 \right\}.
$$
These are the two determinant tests for positive residuals. At zero tilt they recover CS1. At $t=m$ the second pencil has zero lower diagonal and nonzero off-diagonal H at every finite price. This is the same zero-row obstruction used for the two physical transfers in PW3. It rules out every linear bound even though the secondary bias is nonzero.

## RS3 — PROVED · Sharp singular coefficient

At $t=m$ write $F_{su}$ for the sector effects. Let $a$ be the total upper diagonal in primary minus outcomes and $d$ the total lower diagonal in primary plus outcomes. Then $R=(L+b)a+(L-b)d$. Write x and y for the absolute values of the off-diagonals of $F_{--}$ and $F_{-+}$. Positivity of each effect and Cauchy–Schwarz give $(x+y)^2\le a(1-d)\le a$. The off-diagonals sum to zero, so $(x-y)^2\le(1-a)d\le d$. Hence
$$
 R\ge (L+b)(x+y)^2+(L-b)(x-y)^2\ge2Lx^2.
$$
The secondary gain is $-\mathrm{tr}[B_0(F_{--}+F_{+-})]$. The first term contributes at most $2Hx$. If the upper diagonal of $F_{+-}$ is v, its contribution is at most $2H\sqrt{vd}-2mv\le H^2d/(2m)$. Thus for any $0<r<L$,
$$
 H\sqrt{2r/L-(r/L)^2}-mr/L
 \le\sup_{R\le r}W
 \le H\sqrt{2r/L}+\frac{H^2r}{2m(L-b)} .
$$
For the lower bound measure a single projective basis along $(\sin\theta,0,\cos\theta)$ with $\cos\theta=1-r/L$ and use the same sign twice. These fixed decoders attain the displayed lower score. Optimizing them can only help. Consequently the leading coefficient is exactly $H\sqrt{2/L}$ even against arbitrary POVMs. The two limits of vanishing loss and closing diagonal margin are not interchangeable for $W/\sqrt r$. For fixed positive margin the limit is zero.

## RS4 — CONDITIONAL · A source test at unchanged capture

Keep the [CS3 receiver](../phase-043-counter-slope/FINAL-MEMO.md) and orient labels to give positive b and initial secondary bias $m_0$. Let $H_0$ be the initial transverse coefficient. Tilt only the second incident Bloch axis toward the first by angle $\alpha$. The initial axes are orthogonal. A uniformly signed antipodal pair retains the same average. The signal density difference rotates linearly because the incident one-electron rail is a qubit and the channel is fixed. Hence
$$
 H=H_0\cos\alpha,\quad m=m_0\cos\alpha+b\sin\alpha,\quad t=L\sin\alpha.
$$
The tie occurs at $\tan\alpha=m_0/(L-b)$. The scalar sector offsets must be recalibrated for each task. The test compares gains over each task's own primary-optimal baseline. This rotation changes the question encoded in the source. It is not a device gain on identical signals.

**NUMERICAL · RS5.** Substituting the [two numerical rows](../phase-043-counter-slope/experiments/) gives a source Bloch angle near 2.47455 degrees and a leading coefficient near 0.76199 in advantage units. Reproduce with radians using atan of the stated ratio, multiply by 180 divided by pi for degrees, and evaluate $H_0\cos\alpha\sqrt{2/L}$. These are binary64 illustrations.

**CONDITIONAL · RS6.** A finite comparison avoids taking a derivative. Assume
$0.291<L<0.292$, $0.013<b<0.015$, $0.290<H_0<0.292$ and $0.011<m_0<0.013$. At zero tilt RS2 gives $K(0)<29$ by substitution of the worst endpoints. At a near tie assume $0\le m-t\le0.0001$, $H>0.289$ and $m<0.015$. Take $r=10^{-5}$. The fixed basis above gives gain
$$
 H\sqrt{2r/L-(r/L)^2}-tr/L-(m-t)>0.00228
$$
since the square root exceeds 0.00827 and $tr/L<0.00000052$. The untilted optimum at the same loss is below 0.00029. Both gains are in advantage units, so the difference in success increments exceeds 0.000995. The near-tie basis is implementable by rotating the two captured modes before charge counting. No extra rail is needed for this comparison. These bounds require verified sector geometry and actual loss budget, not merely nominal settings. They do not include shot noise or unspecified detector errors. At fixed nonzero mistuning the square-root law need not persist to arbitrarily small losses.

## Decision

Routes 046-1 and 046-2 establish the coupled price test and a finite model comparison. Independent checking and comparison against earlier qubit optimality formulas remain necessary. The singularity is in a constrained decision frontier, not in the preparation itself.
