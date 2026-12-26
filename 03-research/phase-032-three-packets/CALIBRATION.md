# What two families of calibration states can certify

## Record check

13 December 2026. The [design](DESIGN.md) reopens 031-23 by allowing coherent combinations of all three packets. Checked the [rules](../../GUIDELINES.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [goal](../../05-meta-and-planning/05-GOAL.md), [routes through 031-23](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [earlier decision](../phase-031-code-union/FINAL-MEMO.md), [UG3–4](../phase-031-code-union/GEOMETRY.md), [US1–3](../phase-031-code-union/SEVEN.md), [UW3–4](../phase-031-code-union/SIX.md), [LF4](../phase-030-local-readout/FILTER.md) and [QA31f](../phase-031-code-union/bibliography/PRIORITY.md). Local and inherited terms included missing coherence, matrix completion, qutrit, detector tomography and positive completion. The previous geometry treats the six old traceless directions, leaving a complex matrix element per effect unspecified.

Web, arXiv, journal and review searches included “positive semidefinite completion chordal Hermitian overlap Schur”, “matrix completion missing element disk”, “detector tomography incomplete positivity probes”, “phase-sensitive quantum detector tomography superposition probes”, “rank compressive probes informationally complete detector” and “detector tomography positive semidefinite postprocessing rank one” restricted to Google Patents. Read selectively in the indicated preprints.

- [Dreyer v1, p. 10, Theorems 5.1–5.2, (60)–(61)](../../00-references/packet-calibration/2112.03758v1.pdf) reviews positive block completion by the generalized Schur complement. See the [Grone et al. abstract](https://doi.org/10.1016/0024-3795%2884%2990207-6) for the earlier chordal positive definite result. Only its journal abstract was verified.
- [Baldwin, Deutsch and Kalev v1, p. 5, discussion of (8)](../../00-references/code-union/1605.02109v1.pdf) use a nonzero first diagonal entry and the Schur complement in rank-one state reconstruction. [Gianani et al. v2, p. 3](../../00-references/oriented-calibration/2007.14713v2.pdf) test uniqueness in a convex set of compatible detectors by varying a linear objective. The question here also concerns whether **all** compatible detectors identify arbitrary signals even when the detector is not unique.
- [Wang et al. v2, pp. 5–6 and p. 12, Assumption 1](../../00-references/finite-probes/1905.05323v2.pdf) use detector regression with known probe states. Here the templates are nonorthogonal and the bounds below use variation. See also the operator-system criterion of [Heinosaari, Mazzarella and Wolf v3, pp. 3–4](../../00-references/local-readout/1109.5478v3.pdf).

The chapter [Quantum Detector Tomography](https://doi.org/10.1016/B978-0-12-387695-9.00009-3) was screened at abstract level. Patent search results included hybrid computing mentioning detector tomography. No additional hardware is proposed. No complete patent, thesis or forward-citation review. See [phase comparison](bibliography/). The numerical tests and counterexamples below were chosen **after inspection** of the target assignment and are derivations with priority unassigned.

## QC1 · PROVED · Exact family of positive completions

Use the [US1](../phase-031-code-union/SEVEN.md) linearly independent templates $S=(f,T,X)$, abbreviating $g_T,g_X$ by $T,X$. Let $\mathcal S=\mathrm{ran}(S)$, $G=S^*S$, $m_i=\langle f,i\rangle$, $\rho=\langle T,X\rangle$. The inner product is linear on the right. Each outcome has effect $E_j$ with matrix of forms
$$
  S^*E_j S=\begin{pmatrix}
     p_j & x_j & y_j\\
     \bar x_j&t_j&z_j\\
     \bar y_j&\bar z_j&u_j
  \end{pmatrix}.
$$
Calibration on every state of the two earlier codes determines exactly the two principal blocks containing $p_j$. Check their positivity and sums against the corresponding blocks of $G$. Omit the report index below. For $p>0$ the complete set of choices is
$$
 |z-c|\le R,\qquad c=\bar x y/p,\qquad
 R^2=(t-|x|^2/p)(u-|y|^2/p).
$$
For $p=0$, positivity forces $x=y=0$ and the disk has $c=0,\ R=\sqrt{tu}$. This follows by eliminating the first row and column and testing the remaining Hermitian pair. It includes all singular cases. Impose also
$$
                    \sum_j z_j=\rho .
$$
These tests suffice since congruence by the inverse of $S$ onto $\mathcal S$ converts the completed forms into positive effects with sum $I_{\mathcal S}$. A prescribed rejection $Q$ fixes its own $z_Q$, so replace its disk by that point after checking membership. The resulting accepted effects can be lifted while keeping $Q$ on the **entire incident space** by [UG3–4](../phase-031-code-union/GEOMETRY.md), with the inverse on the support of the compression of $I-Q$. All effects tensor with spectator identity.

The sum of disks is a disk. Thus the remaining consistency test is $|\rho-\sum c_j|\le\sum R_j$. Equality fixes every choice by equality in the triangle inequality. With strict inequality and $s$ positive radii there are exactly $2(s-1)$ free real dimensions. Indeed distributing the discrepancy proportionally to those radii places every free point strictly inside its disk, leaving just the complex sum constraint. This also gives uniqueness when $s=1$.

**Identifiability criterion.** Write a state as $S D S^*$ with $D\ge0,\ \mathrm{tr}(GD)=1$. Eliminate $D_{ff}$ by trace and use the six coordinates of US2 in their stated order. The additional coordinates are $(\Re D_{XT},\Im D_{XT})$. Write the report matrix as $[L\ W]$, with old columns
$$
 L_j=(p,t-p,2\Re(x-m_Tp),-2\Im(x-m_Tp),
             u-p,2\Re(y-m_Xp),-2\Im(y-m_Xp))
$$
and new pair $W_j=(2\Re(z-\rho p),-2\Im(z-\rho p))$. The first column multiplies the trace. All other columns sum to zero. Full identification requires rank seven of $L$ and rank two of $P W$ where $P$ projects onto the orthogonal complement of the column space of $L$. This is necessary and sufficient by elimination. A failed rank test gives a nonzero traceless Hermitian kernel element. Normalizing its positive and negative parts gives **orthogonally supported states** at trace distance one with identical laws.

For old data of rank seven, all completions are identifying precisely when no unit real vector $d\in\mathbb R^2$ permits a solution of the disk and sum constraints with $P Wd=0$. At fixed $d$ this is a convex feasibility test. The least singular value over the compact family is then positive. For a quantitative check one can cover the circle by a finite Euclidean mesh of radius $h$ and minimize $\|PWd\|_2$ at each node. Subtract $h$ times the uniform upper bound $2(\sum_j (|c_j-\rho p_j|+R_j)^2)^{1/2}$ on $\|PW\|_{\rm op}$. This certifies strict separation whenever the mesh is sufficiently fine and the true minimum is positive.

## QC2 · PROVED · Two more preparations and an error bound

Assume an ordinary known orbital preparation on $\mathcal S$ and one fixed detector producing one classical law per preparation. For unit templates $a,b$ let $N_\xi=\|a+\xi b\|^2=2+2\Re(\xi\langle a,b\rangle)$, $|\xi|=1$. If $p_\xi$ is the vector of probabilities on the normalized superposition then
$$
 N_\xi p_\xi-p(a)-p(b)
   =2\Re\left(\xi(\langle a,E_j b\rangle)_j\right).
$$
The three isolated states and the two phases $1,i$ on each old pair give seven preparations. The two corresponding phases on $(T,X)$ suffice to recover the whole compression. The optional opposite signs allow subtraction as $(N_\xi p_\xi-N_{-\xi}p_{-\xi})/4$, giving the real part for $\xi=1$ and the negative imaginary part for $\xi=i$. Distinct probes measure independent directions only if their two real coefficient vectors span the plane. A label-dependent mixture retaining its labels is counted by the separate laws it supplies. These are trusted source controls, with no extra quantum setting in the detector.

If all nine probe laws differ between two detectors by at most $\epsilon$ each in TV, then for any traceless difference $H=S D S^*$,
$$
  V_{\rm out}((M-M')H)\le12.5\,\epsilon\,\|H\|_1/2 .
$$
Indeed expand $H$ in the nine normalized projectors. Each real or imaginary off-diagonal coefficient costs at most $2+N_\xi\le4.008$ in the sum of absolute expansion weights, by US1. Its two unit diagonal corrections are included. The diagonal and off-diagonal weights before this factor are separately bounded by $\sqrt3\|D\|_F$ by Cauchy–Schwarz, counting each complex entry only once in the latter sum. Since $G>.995 I$ and $\|H\|_F\le\sqrt2\,\|H\|_1/2$, the factor is below 12.5. For arbitrary states the probe test also gives a finite bound by the same expansion, using $\|H\|_F\le1$. Neither conclusion controls inputs outside $\mathcal S$.

## QC3 · CONDITIONAL · Any one additional law can still miss an orthogonal pair

Consider the [nine-report table](NINE.md) with the **exact** old responses of that assignment and fixed full rejection $Q$. This section allows all positive completions. A realization by grouping the original bright records is a further constraint considered below.

Use the nominal two-vector $W_j$ in QC1. Denote by $b_j=t_j-p_j$ the old delay-population slope. Since $b_Q>.61$, put
$$
                    B_j=\frac{b_j}{b_Q}W_Q,\qquad
                    W'_j=B_j+\Pi(W_j-B_j).
$$
Here $\Pi$ is the same orthogonal projection on $\mathbb R^2$ for every row. This preserves $W_Q$, the sum of the columns and all old laws. For **any given additional probe** take $\Pi$ onto its coefficient direction in the missing plane, or zero if it has none. Its law is also unchanged. Yet the two columns of $B$ belong to the old span. The new contribution to rank is at most one, so QC1 gives the collision. With no new probe take $\Pi=0$ to lose both directions. The rival for one probe may depend on the probe chosen. No adaptive choice of a single extra law based only on the common old data suffices for this guarantee.

**Positivity certificate.** Let $C_j=(2\Re(c_j-\rho p_j),-2\Im(c_j-\rho p_j))$. The disk for $W_j$ has radius $2R_j$. The projected points lie on the circle of diameter $B_j W_j$ since the projection and its residual are orthogonal. Thus it suffices on each accepted report to verify
$$
       \|C_j-(B_j+W_j)/2\|_2+\|B_j-W_j\|_2/2<.89(2R_j).
$$
The [certificate](checks/calibration.py) and [receipt](experiments/calibration.txt) give ratios strictly below .886, using the [printed rows](experiments/nine.txt) and the $10^{-9}$ coordinate allowances in [the nine-report analysis](NINE.md). All eight bright radii are strictly positive. With $Q$ fixed the exact old data therefore leave **fourteen real dimensions** by QC1. Even the nominal completion is interior relative to the sum constraint.

For the rounding check multiply the three vectors and radius by $p>0$. The squared scaled radius is $4(pt-|x|^2)(pu-|y|^2)$. In the displayed bright data $p<.18$, $|b_j|+|u-p|<.3$, each component of $x,y$ has modulus below .1 and each missing slope below .07 in modulus. With errors at most $10^{-9}$ in the input coefficients and overlaps, each component of $x,y$ changes by less than $10^{-9}$ since $m_T=0$ and $|m_X|<.004$. Each scaled radius factor changes by less than $2\cdot10^{-9}$ by the product rule, using $t,u<.49$. Each component of $p C$, $p B$ and $p W$ changes by less than the same amount, using $p c=\bar x y$, $b_Q>.61$ and $\|W_Q\|_\infty<.006$. For example the product $\bar x y$ changes by less than $.41\cdot10^{-9}$ per component. Allow five such error units on the sum of the two Euclidean norms and round the norms upwards at $10^{-12}$. An initial blanket $10^{-8}$ allowance per radius factor was too loose for the small seventh bright cell. The component estimates above resolve that check.

## QC4 · CONDITIONAL · Resolving the original cells changes the answer

In the nominal [LF4](../phase-030-local-readout/FILTER.md) experiment keep both matching choices, the sampled length and the bright block distinct. The response of each such cell is the squared modulus of one linear functional of the signal, times the setting weight and the probability of collecting the independent reference. Its orbital effect therefore has rank at most one. No unresolved spin or other multiplicity is used to distinguish signals.

Every bright cell has positive aligned probability. Indeed the stored design packet is invariant under the intermediate reflections. Its bright amplitude has modulus the square root of the sum of the design rung masses in the block. The minimum single rung mass exceeds $7\cdot10^{-9}$ by [QN2](NINE.md) and [the independent replay](checks/calibration.py). Even the earlier $3\cdot10^{-8}$ Euclidean allowance in [LF4](../phase-030-local-readout/FILTER.md) cannot cancel such an amplitude after contractions. The setting weights and reference collection probability are positive.

It follows that on every raw bright cell $pt=|x|^2$, $pu=|y|^2$ and hence $R=0$ in QC1. The seven **exact raw** probe laws determine all 8625 bright compressions among arbitrary POVMs, even without a rank promise on the competitors. The rejection is determined on $\mathcal S$ by complement. This inference uses saturation of the measured equalities. A perturbed receiver can lose saturation. Numerical inversion by division by a tiny $p$ is also sensitive to calibration error. The statement gives no small-sample claim for those rare cells.

A trusted deterministic or stochastic table can now be applied to the recovered cells. A permutation of the final labels keeps every rank and variation, and a known permutation of indexed cells can be included in the table. If the assignment is unknown and only the grouped laws are measured, a different feasibility problem arises.

## QC5 · CONDITIONAL · A second assignment of the very same bright cells

**Claim.** There is a stochastic assignment of the 8625 nominal bright cells to eight reports with the exact old grouped responses of [the deterministic nine-report table](NINE.md), which fails to identify the full state. It keeps the rejection on every input, including inputs outside $\mathcal S$. This is a separate construction from the projection in QC3. Only the old grouped laws are imposed in this class.

Let $R$ now denote the raw bright matrix with nine columns in QC1 order, and write $A$ for a nonnegative $8\times8625$ table whose columns sum to one. Let $L_{\rm b}$ be the first seven columns on the eight nominal bright rows and $L_{\rm b}^{\circ}$ the same array without the first column. Write $R_{\rm old}$ for the first seven columns of $R$. For a given real unit direction $d$ of the missing pair, the linear feasibility conditions for a lost direction are
$$
 A R_{\rm old}=L_{\rm b},\qquad A R_{\rm new}d=L_{\rm b}^{\circ}\alpha,\qquad
 W_Q\cdot d=L_Q^{\circ}\alpha,\qquad \alpha\in\mathbb R^6 .
$$
The nonnegativity and column sums of $A$ are also required. These conditions express membership of one new column combination in the old span. Its coefficient of the first column must be zero because the new columns sum to zero. By QC1, with the old rank seven they are necessary and sufficient for a collision for some $d$. We exhibit a solution at $d=(1,0)$.

**A finite candidate.** The [program](checks/calibration.py) fixes eight integer score rows and an approximate $\alpha_0$, in units of $10^{-11}$. For each computed bright cell let $r$ be its first eight entries, indexed from zero, and take
$$
           m=r_0+(r_1+r_4)/3>0,\qquad
           \text{score}_j=10^{-11}\mathrm{SCORE}_j\cdot r/m .
$$
A common positive scaling of the eight entries cancels. Project the scores onto the probability simplex with lower bound $\lceil 2^{40}/50000\rceil/2^{40}$ by subtracting a common threshold and clipping below. The threshold sets the sum to one. Round down at $2^{-40}$ and assign the remainder to the last label. This defines $A_0$ on the actual cell indices without consulting the unknown incident state. Its entries are at least $.000020$. The response computed by the program uses these fixed probabilities. Accuracy of the scores as estimates of the true ratios is unnecessary once the assignment has been frozen.

**Search record.** The disk test alone does not impose accessibility by $A$. An exploratory search for separating linear functionals on the raw assignment constraints failed to certify identification. To obtain a feasible table, first fit the seven old columns on the first seven bright rows and enforce two independent left-null constraints on the new real column, including rejection. The left-null vectors were the last two rows of the inverse of an approximate nominal nine-by-nine matrix. Select a solution by minimizing the sum of $m\|A_{\cdot i}\|_2^2/2$ over cells $i$. The corresponding unconstrained dual search uses Euclidean simplex projections of linear scores per cell. A binary64 quasi-Newton search from zero multipliers with a floor of .001 failed. In fact that floor forces the seventh bright label to receive at least .001 of all accepted delay probability, exceeding its nominal delay probability. Several smaller floors also failed to converge. A floor of .000020 produced the rounded scores above. This search supplies a witness, with no optimization claim. The certificate requires neither convergence of that search nor any floating-point optimizer.

**Exact correction.** Write $B=[L_{\rm b},W_{{\rm b},1}]$ for the true square block of the *nominal* assignment through the real missing column. Let $R_8$ be the same eight columns on raw bright cells. Use hats for printed or computed quantities. The [receipt](experiments/calibration.txt) certifies

1. $\|\widehat B^{-1}\|_1<246$ in maximum absolute column sum. The coordinate allowance $10^{-9}$ gives $\|B^{-1}\|_1<250$ by the geometric series with ratio $246\cdot8\cdot10^{-9}$.
2. Against the printed nominal table, the old-column residual of the computed $A_0\widehat R_8$ is below $333\cdot10^{-12}$ per entry. Its last column differs from $\widehat L_{\rm b}^{\circ}\alpha_0$ by less than $51\cdot10^{-12}$ per entry, including the corresponding comparison on the unchanged rejection. Both bounds are below $2\cdot10^{-9}$. Also $\|\alpha_0\|_1<.25$.

Here the [QN2 arithmetic allowance](NINE.md) applies separately to the computed nominal and alternative rows. In the latter calculation each fixed probability is a multiplier in $[0,1]$ on a cell. For each setting the weighted diagonal of those multipliers is a contraction, so the same input-vector and matrix-element bounds hold without any factor 8625. Integer projection and rational averaging introduce no additional numerical error in these probabilities.

Set just the first component of $\alpha$ differently from $\alpha_0$ by adding $(W_{Q,1}-L_Q^\circ\alpha_0)/b_Q$. Its change is less than $(2+1.25)10^{-9}/.61<6\cdot10^{-9}$. Define
$$
 D_*=[L_{\rm b},L_{\rm b}^{\circ}\alpha],\qquad
 E=D_*-A_0R_8,\qquad C=E B^{-1}.
$$
Then $|E_{ij}|<10^{-8}$ throughout. The old comparison costs at most $2\cdot10^{-9}$ beyond the computed residual. The last column costs at most $1.25\cdot10^{-9}+.31(6\cdot10^{-9})$ beyond its residual, since $|b_j|<.31$. Every column sum of $E$ is exactly zero, the last one by the corrected equality at rejection. Thus $C$ also has zero column sums and every $|C_{ij}|<.0000025$.

Let $A_{\rm nom}$ be the deterministic nominal table. The assignment
$$
                        A=A_0+C A_{\rm nom}
$$
adds the same correction to all cells in each nominal label. Its columns are probability vectors because the correction is smaller than the floor, and $A R_8=D_*$ since $A_{\rm nom}R_8=B$. This proves the claim, including a pair at trace distance one by QC1. The two preparations can be obtained from the positive and negative parts of the traceless direction with six old coordinates $-\alpha$ and missing coordinates $(1,0)$. Rejection never enters the recoding.

**Precision and scope.** The exact existence proof permits real probabilities and calibration-dependent design constants. To implement a finite approximation round down the first seven probabilities per cell on a $2^{-b}$ grid, assigning the remainder to the last. This needs one independent $b$-bit draw per accepted shot and $7b$ stored bits per cell for a direct table. At $b=40$ the thresholds fit in this width by the strict floor. On every input the TV change is at most $7\cdot2^{-b}$, so all old laws agree to this tolerance and the collision pair separates by at most $14\cdot2^{-b}$. This gives $K\ge2^{40}/14$ for the rounded rival if it is injective. The finite table can be precomputed to any required tolerance, allowing one further grid unit per entry if a threshold is numerically ambiguous.

The directly reproducible **uncorrected** $A_0$ already uses only 40-bit probabilities, without access to the exact corrections. Its old entries agree to $4\cdot10^{-9}$ each including numerical allowances. On any old state, the seven coefficients including the constant 1 have one-norm at most $1+\sqrt6/.995<3.5$, by $\|D\|_F\le1/.995$. Thus the old TV discrepancy is below $6\cdot10^{-8}$ since rejection is unchanged. On the traceless direction $(-\alpha_0,1,0)$ its response has modulus below $5\cdot10^{-9}$ in each of nine coordinates, by the last-column residual above and $\|\alpha_0\|_1<.25$. Its input half trace norm is at least $.995$ since the coefficient matrix has an entry of modulus one and [US2](../phase-031-code-union/SEVEN.md) applies the same norm comparison to any traceless three-dimensional operator. Hence even this fixed finite rule has $K>4\cdot10^7$ if injective.

A verified fixed assignment rules out this change. A stochastic channel applied **after** the final nine reports that preserves the old laws must also fix every label when the old rows are pairwise nonproportional and $p_j>0$, as they are here. Indeed under the stationary full-support law $p$, each component of the vector of row ratios $L_j/p_j$ is its own conditional expectation from input label to output label. Equality of second moments forces equality of ratios on every transition of positive probability. The distinct ratios already follow from the printed delay-population slopes divided by $p_j$, well beyond rounding. This explains the importance of access to the unmerged cells.

Neither the exact rival nor an arbitrary singular completion in QC3 is a detector in the stipulated all-input .0005 neighborhood. If the nominal inverse has coefficient below 11.58, a collision of orthogonal states requires an all-input TV error above $1/(2\cdot11.58)$ by the triangle inequality. Agreement on the two earlier families alone cannot verify that neighborhood.

**A distinct worst-case question about stochastic tables.** Across unrestricted assignments of these same bright cells, even one arbitrary further law cannot always certify identification. The identifying assignment in the following proof differs from the commissioned one. Its contrast may be small.

First, the raw bright rows span all **nine** real coordinates, including the level at $f$. To check this strengthen the eight-row rank test above by adding the first bright row of the earlier seven-report rule, also a sum of raw bright rows. From the [two printed matrices](experiments/nine.txt), use the column
$$
    w=(1,1.586665,.163627,-.032701,.031874,-.057730,
                      -.142041,-.021105,-.062506)^{\mathsf T}.
$$
Direct dot products give modulus below $2\cdot10^{-7}$ on every nominal bright row and above $.083$ on the added row, including $10^{-9}\|w\|_1$ allowance. If the added row were in their span, its eight coefficients would be its first eight entries times $B^{-1}$. Each coefficient would have modulus below $.2\cdot250=50$, contradicting the dot products.

Start with uniform probabilities $1/8$ on each bright cell. By the nine-coordinate span, arbitrary linear functionals of the **full** state coordinates, including any prescribed value at $f$, can be represented by real combinations of the bright rows. In the first seven labels add a common small multiple of combinations representing the five old slope coordinates other than the delay population, followed by the two missing coordinates. Give label eight the compensating change in every cell. All seven added forms vanish at $f$. They are independent modulo the rejection slope because $b_Q>0$ supplies exactly the omitted old coordinate. The unperturbed share of acceptance has slope $-1/8$ times the rejection slope. Hence the new eight bright labels together with the rejection identify the state.

For the second assignment project the last two added coordinate functions onto the direction selected by any one specified extra probe, as in QC3. The added forms still vanish at $f$ and agree on the entire old affine span and on that probe **including its base level**. Now the span modulo the rejection has dimension at most six. A single strictly positive multiplier works for the identifying assignment and every projected rival, since the coefficients of the two fixed combinations after projection are uniformly bounded on the finite set of cells. The probability floor and last-label compensation are then valid throughout. Thus two extra laws are necessary in this worst case even within LF4 processing. Whether a single specific extra law eliminates all singular stochastic rivals for the **commissioned** grouped responses is a separate question.

## QC6 · CONDITIONAL · A finite calibration decision

Under exact independent source controls, a fixed detector and independent shots, one can test a weaker premise directly on $\mathcal S$. For example, prepare each of the nine states in QC2 at the same clock and fixed spin. Require each empirical law to lie within .0005 in TV of its predicted nominal law. At 25 million launches per probe, the chance that **any** empirical law differs from its own true law by over .00055 is at most
$$
             9\cdot510\exp(-2\cdot25000000\cdot.00055^2)<.0013 .
$$
Use one-sided Bernoulli concentration over every nonempty proper subset of nine reports as in [UR4](../phase-031-code-union/ROBUST.md). Outside this exceptional event, passing the test implies gain at least $1/11.58-12.5(.0005+.00055)>1/14$ by QC2. This bounds false certification, without guaranteeing high acceptance probability on a detector near the decision threshold. Add preparation or nominal-law uncertainty explicitly inside the parentheses. This test concerns the orbital compression and cannot certify a full continuum rejection inequality. After independent whole-report retention $4/5$ with common replacement, the gain is multiplied by $4/5$. The calibration decision here precedes that channel.

**Replay.** The standalone Python 3 [check](checks/calibration.py) reuses the reviewed launch, propagation and ratio update from [nine.py](checks/nine.py). It contains its own table constants and uses integer and rational arithmetic with no data reads or random inputs. From this directory run

    python3 -I -S -B -W error checks/calibration.py

The [retained stdout](experiments/calibration.txt) checks QC3 and QC5. The proof of QC4 also uses the minimum column mass test. No measured shot frequencies enter these comparisons.
