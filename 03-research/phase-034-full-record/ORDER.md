# Exact normalized simulation from a finite record

## Record check

13 December 2026. Follow the [design](DESIGN.md) and the [route register](../../05-meta-and-planning/ROUTES-INDEX.md) through 033-27, especially 033-1, 033-3, 033-9 and 033-23. The redundant parent triggers 033-26. Searches through the project and [context](../../01-context/) included normalized effects, convex order, Strassen, barycentric subdivision, continuous postprocessing, row budgets, common zeros and finite approximants. [CO1 and CO3](../phase-013-charged-record/ORDER.md) give a charged qubit allocation and an approximation using strict slack. [SD1–3](../phase-033-single-shot/DUAL.md) use a unique inverse. [SF3](../phase-033-single-shot/FREE.md) can add positive joint effects to repair missing mass. Here every coefficient must use the same fixed parent and every conditional law must have mass one. We bound the extra reciprocal visibility needed to lift a finite allocation, including the costs of imperfect feasibility and tail oscillation.

**CITED.** See [QA34a–c](bibliography/PRIORITY.md) and the [earlier review](../phase-013-charged-record/bibliography/ORDER-REVIEW.md). Supplementary web queries on the same date covered “POVM continuous postprocessing martingale coupling convex order informationally complete measurement finite approximation”, “Strassen Leskela Vihola convex order”, “Cartier Fell Meyer comparaison mesures 1964” and “Bertschinger Rauh Example 18”. [Cartier, Fell and Meyer (1964)](../../00-references/full-record/cartier-fell-meyer-1964.pdf), printed p. 437, Theorem 1(a)–(c), and p. 442, Theorem 2, (20), give the convex comparison and barycentric framework. Compare [Leskelä and Vihola, v3, p. 2, Theorem 1.1(i)](../../00-references/charged-order/1404.0999v3.pdf) on vector probabilities. Read ROA1 as a specialization. ROA2–3 give the quantitative rule used here. No priority claim or change to the physical pulse.

## ROA1 · PROVED · Exact threshold and decoder

On the three-dimensional span use an orthonormal basis, identity I and real vector space of Hermitian matrices. The fixed calibrated effects $E_j\ge0$, $1\le j\le n$, sum to I. In the [design](DESIGN.md) $n=8626$, including the aggregate rejection. For each target A separately write
$$
 \mu=\operatorname{tr}(A)/3,\quad A(dy)=3P(y)\,\mu(dy),\quad
 X(y)=3P(y)-I,\quad P_\lambda(y)=(I+\lambda X(y))/3 .
$$
Thus $\mu$ is a probability measure, $P$ is a density matrix almost everywhere and $\int X\,d\mu=0$. For [QM1](../phase-032-three-packets/MARGINALS.md), use either pair of targets, whose P are rank-one projections. Define $p_j=\operatorname{tr}(E_j)/3$ and $V_j=E_j/(3p_j)$ at positive mass. The full answer for a given calibrated law is the **largest** $\lambda\in[0,1]$ satisfying, for each target,
$$
 \boxed{\quad\int F(P_\lambda(y))\,d\mu(y)\ \le\
 \sum_{j:p_j>0}p_j F(V_j)
 \quad\text{for every continuous convex F on the density matrices.}\quad}
$$
In particular take the minimum of the two single-target thresholds. Unitary conjugation of the experiment, invertible measurable relabeling with measurable inverse, and splitting a report into fixed proportional effects preserve the test. The trace weights matter.

**Proof.** A conditional marginal law $K_j$ on a positive report must be absolutely continuous with respect to $\mu$, since taking traces gives $\sum p_j K_j=\mu$. At zero effects set $K_j=\mu$. For the other reports exact operator equality is equivalent to
$$
 \sum_j q_j(y)=1,\quad q_j(y)\ge0,\quad
 \sum_j q_j(y)V_j=P_\lambda(y),\quad
 \int q_j\,d\mu=p_j,\qquad K_j=(q_j/p_j)\,\mu .
$$
Pointwise assertions are almost everywhere. Jensen's inequality gives the displayed test. Conversely, the two probability laws on the compact set of density matrices have equal barycenter $I/3$. Apply the cited martingale coupling theorem in real Hermitian coordinates to the law of $P_\lambda$ followed by $\sum p_j\delta_{V_j}$. Conditional on the first matrix, the mean of the second is that first matrix. The second variable is finite. Take Radon–Nikodym derivatives of its individual joint slices against the first law and evaluate them at $P_\lambda(y)$. Split identical atoms proportionally to $p_j$. These are the required measurable $q_j$. This returns the original outcome labels even when many labels have the same direction.

The test defines a closed set in $\lambda$ by bounded convergence. Zero is feasible and mixing with $\mu$ fills the interval to zero. Couple the two normalized conditional laws independently given each report. This uses the one recorded symbol, including rejection, and fresh classical randomness. It specifies only the two requested marginals. In particular one need not find a common allocation across different targets beyond use of the same parent.

If the effects fail to span Hermitian matrices, either QM1 pair has threshold zero. A nonzero Hermitian matrix annihilated by every effect is traceless and its small opposite perturbations of $I/3$ give distinct states with identical records. A positive visibility would make both ideal laws identical for them, contrary to QM2. The converse follows from the finite section below.

## ROA2 · PROVED · A finite linear program with an additive error in cost

Assume a spanning parent. Choose fixed Hermitian $D_j$ satisfying
$$
 Y=\sum_j E_j\operatorname{tr}(D_jY)\qquad(Y=Y^\dagger).
$$
For instance invert nine independent effects and set the other coefficients to zero. Alternatively, if a nine-group coarsening is independent, take its dual repeated on each group. In the latter case the calculation below needs only nine distinct tests per bin. These operators repair errors. They do not prescribe the optimal decoder.

Put $T_j=\operatorname{tr}(D_j X)$ and $C_{ji}=\operatorname{tr}(D_j E_i)$. Write $t_*=1/\lambda_*$ for the pair. It is finite since $K_j=(1+T_j/t)\mu$ works for $t\ge\max(1,\sup_{A,j}\|T_j\|_\infty)$, by the section identity and zero mean. Norms of functions here are essential.

Choose a finite partition for each target, discarding null sets. In a cell B let $m_B=\mu(B)>0$ and $M_{jB}=\int_B T_j\,d\mu$. Use separate real variables $z_{iB}$ for each target and one common t. Minimize t subject to
$$
 t\ge1,\qquad
 \sum_B z_{iB}=0,\qquad z_{iB}\ge-tm_B,\qquad
 \sum_i C_{ji} z_{iB}=M_{jB}.
 \tag{1}
$$
Take all reports and all cells. Define $\delta$ to bound the largest essential oscillation of any $T_j$ on any cell of either target. For optimum $t_{\mathcal B}$,
$$
 \boxed{\quad t_{\mathcal B}\le t_*\le t_{\mathcal B}+\delta.\quad}
 \tag{2}
$$
The visibility bracket is obtained by reversing endpoints and taking reciprocals. For example a cost gap of .01 at finite cost at least 10 gives visibility width below .0001. The estimate is independent of the smallest report probability.

**Proof.** Restrict a continuous decoder at $1/t$ to bins and put $z_{iB}=t(K_i(B)-m_B)$. This gives (1). Conversely the last constraints imply $\sum_i E_i z_{iB}=\int_B X\,d\mu$ by the section identity. Thus (1) is exact on bins, with stochastic rows $m_B+z_{iB}/t$. Attainment follows by bounding t above by any feasible cost and using closedness and $|z_{iB}|\le t$.

Here is a lift that also handles numerical relaxations. Suppose row sums vanish exactly, $z_{jB}\ge-(t+\alpha)m_B$ and the last equalities have absolute errors at most $\beta m_B$. For $y\in B$ set
$$
 h_j(y)=\frac{z_{jB}}{m_B}+T_j(y)-\sum_i C_{ji}\frac{z_{iB}}{m_B}.
 \tag{3}
$$
Then $\sum E_j h_j=X$ by the section identity, and $\int h_j\,d\mu=0$ by both zero sums. In the exact case (3) adds $T_j$ minus its conditional mean. With errors it still gives $h_j\ge-(t+\alpha+\beta+\delta)$. Consequently
$$
 K_j(dy)=\left(1+\frac{h_j(y)}{t+\alpha+\beta+\delta}\right)\mu(dy)
$$
is an exact continuous decoder at that reciprocal cost. In particular (2) holds. Simply distributing a bin probability according to the conditional mixed law would replace X by its bin average and could miss the desired density.

**Independent finite converse.** For any list of Hermitian payoffs $H_B$ per target, feasibility requires
$$
 \sum_B\operatorname{tr}\!\left[H_B\left(m_B I+\lambda\int_B X\,d\mu\right)\right]
 \le\sum_j\max_B\operatorname{tr}(H_BE_j).
$$
Indeed each stochastic row can do no better than its best action. This family is sufficient on that partition by finite-dimensional separation from the compact convex image of the product of row simplexes. Binary payoffs need only test individual events. More actions can detect incompatible demands on the same report.

## ROA3 · PROVED · Effective brackets on the full lines

Assume the calibrated effects and packet data are computable to arbitrary certified precision. First take a spanning parent. Equations (1)–(3) give finite rational programs with certified endpoints converging to the exact threshold. The following details specify how to implement the limiting test without deciding exact feasibility at a rounded input.

**Precision.** Take $B_D\ge\max_j\|D_j\|_1$. A certified invertible minor can be found by increasing precision, and a rational upper bound $t_0\ge\max(1,2B_D)$ suffices since $\|X\|_{\rm op}\le2$. Restrict $1\le t\le t_0$, $|z_{iB}|\le t_0$. For a positive rational $\rho$ choose certified rational $0<l_B\le m_B$. In (1) keep row sums exact. Approximate the remaining inequality residual $z_{iB}+tm_B$ and equality residual $\sum_i C_{ji}z_{iB}-M_{jB}$ by rational linear forms with uniform errors at most $\rho l_B/2$ on this box. This is possible by summing coefficient errors times the variable bounds. Relax each rounded constraint by $\rho l_B/2$ in each required direction. The rational program contains every exact optimum on bins. Its optimum $t_-$, available for example by rational vertex enumeration, satisfies
$$
 t_-\le t_*\le t_-+\delta+2\rho .
$$
Use its optimizer in (3) with $\alpha=\beta=\rho$. The exact section and exact integral data in this decoder refer to the known physical model. The finite rational tables alone specify certified bounds, without an assertion that arbitrary real-valued output labels are finite digital data.

**Direction control.** In the QM1 conventions of [ST1–3](../phase-033-single-shot/TAILS.md), P is the orthogonal projector onto the line spanned by $(wG^{-1/2})^\dagger$. On the spectral band cancel the common envelope before forming P. It then extends continuously to the endpoints. On either compact Fourier interval ST1–2 give nonvanishing. Interval subdivision gives upper bounds on derivatives and a positive lower bound on the norm, so sufficiently small subintervals give any prescribed positive bound on $\operatorname{diam}_{\rm op} P$. For instance the derivative norm of a line projector for a differentiable nonzero ket v is at most $2\|v'\|/\|v\|$. The resulting bound on cell oscillation is
$$
 \operatorname{osc}_B T_j\le 3B_D\,\operatorname{diam}_{\rm op}P(B).
$$

For a Fourier tail use ST3 with $C_{\rm tail}$ its remainder constant, $m$ its positive endpoint norm bound and $\kappa_G=\sqrt{\|G\|_{\rm op}\|G^{-1}\|_{\rm op}}$. At $|s|\ge L$ the line projector differs from that of the limiting row $W(e^{i\epsilon s(h-l)})G^{-1/2}$ by at most $4\kappa_G C_{\rm tail}/(mL)$. This follows by normalizing the two kets and bounding the difference of the two outer products. Divide the phase circle into equal half-open arcs. A tail cell contains **every** exterior argument whose phase falls in its arc. For arc width b in radians the operator diameter is at most
$$
 \frac{8\kappa_G C_{\rm tail}}{mL}
 +\frac{4\kappa_G\sqrt3\,d_h}{m} b ,
$$
by the same normalization estimate and $\|W'\|_2\le\sqrt3\,d_h$ in the angular parameter. Increase L and refine the arcs. A single overflow bin need not have vanishing oscillation. These periodic sets are internal to the probability calculation. No physical change of clock or of the temporal target is involved.

Each positive-length interior interval and every nonempty arc of positive length used this way has strictly positive trace mass. The tail cell is a countable union of explicit intervals. To integrate, one may take $L$ and larger cutoffs at integer multiples of $2\pi/(h-l)$ to avoid ambiguous endpoint comparisons. Compute compact integrals by certified quadrature as in ST3. For the remaining absolute error use that the omitted trace mass is one minus the enclosed central mass, and $|T_j|\le2B_D$. This tends to zero by normalization. Equivalently integrate $X\,d\mu=A-I\,d\mu$ without dividing by a Fourier intensity. Thus all $l_B$ and linear coefficients are obtainable to the required accuracy. Taking $\rho,\delta$ to zero gives the claimed approximation. Running intersections preserve valid brackets. Tiny cell masses can require very high precision. No practical runtime bound is implied.

**Rank uncertainty.** For a computable law of unknown rank run the invertible-minor search in parallel with an upper search. Enumerate nonzero traceless rational Hermitian differences H in orthonormal coordinates and rational interval events J of the target marginals. For nonzero denominator use
$$
 \lambda_*\le\frac{\tfrac12\sum_i|\operatorname{tr}(E_i H)|}{|\operatorname{tr}(A(J)H)|}
$$
by variation contraction and $\operatorname{tr}H=0$. Test denominators and ratios by converging intervals. In a deficient law choose a nonzero traceless kernel element. QM2 gives a nonzero target signed measure for it, hence a rational interval with nonzero mass. Approximate the kernel element by the enumerated differences. The resulting upper bounds tend to zero, matching the trivial lower endpoint. Thus equality testing of a real determinant is unnecessary.

**CONDITIONAL ROA3a · Electronic constant.** Under the known uniform .0005 raw TV perturbation of the design, grouping still contracts that error. Use the repeated grouped dual as section. By [SVC3](../phase-033-single-shot/CERTIFICATE.md) the nominal grouped dual has trace norm below 23.01 and a calibration residual of TV at most $.0005\cdot23.01$. By [QN3](../phase-032-three-packets/NINE.md) each corrected inverse impulse changes by at most $11.63\cdot.0005\cdot23.01$ in half trace norm. Thus $B_D=24$ works for every such known parent. A direction diameter $\xi$ on every cell therefore permits $\delta=72\xi$. This bound uses no inverse powers of the individual bright probabilities. A fixed uncertainty interval on the raw effects alone need not determine the exact threshold to arbitrary precision.

## ROA4 · NO-GO · Pointwise hull containment is insufficient

Keep the QM1 targets. As a control, append an independent erasure symbol to the nominal nine-report detector, retaining the original report with probability $r>0$ and displaying only the erasure otherwise. This modifies the classical experiment. The normalized effects of the surviving symbols are unchanged and that of the flag is $I/3$, already their barycenter. Thus the same convex hull passes containment at visibility .041 for every r by [SVC1](../phase-033-single-shot/CERTIFICATE.md). The target average is always $I/3$ as well.

Take $r=.001$. The spectral event $\cos(2\pi u)\ge0$ distinguishes $(f\pm g_T)/\sqrt2$ with ideal probability gap $2/\pi$ by [SEV2](../phase-033-single-shot/TRIAL.md). Its blurred gap would be $2\lambda/\pi$. Every output gap after the erasure is bounded by r since the common flag cancels. Hence $\lambda_*\le\pi/2000<.00158$ for either pair. Even matching the mean and checking every target direction against the hull misses the row budgets. The counterexample concerns the flagged control. It leaves the tightness of hull containment for the 8626 effects undecided.

A stronger distinction for finite classical experiments appears in [Bertschinger and Rauh, v1, Proposition 9 and Example 18, p. 8 matrix argument](../../00-references/measurement-equivalence/1401.3146v1.pdf), discussed in [QA34b](bibliography/PRIORITY.md). In their example even containment of attainable binary decisions fails to guarantee a common stochastic table. The QM1 control here already fails a binary decision.
