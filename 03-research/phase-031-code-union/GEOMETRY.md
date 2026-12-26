# Two qubit state spaces meeting at one pure state

## Record check

13 December 2026. The [design](DESIGN.md) reopens 030-27 by varying the number of reports and separating injectivity from conditioning. Checked the [rules](../../GUIDELINES.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [goal](../../05-meta-and-planning/05-GOAL.md), [brief](../../01-context/RESEARCH-BRIEF.md), [claims](../../05-meta-and-planning/CLAIMS.md), [routes through 030-27](../../05-meta-and-planning/ROUTES-INDEX.md), [LF4](../phase-030-local-readout/FILTER.md), [LR1–5](../phase-030-local-readout/REPORTS.md), [its receipt](../phase-030-local-readout/experiments/filter.txt) and [QA30g](../phase-030-local-readout/bibliography/PRIORITY.md). Project and context terms included union of subspaces, prior information, dark port, stability, normalized differences, tangent cone and code label. LR5 excludes a well-conditioned four-report solution under specific hypotheses. It leaves open a singular inverse.

Web, arXiv and journal searches included “tomography union prior information stability subspaces qubit states overlapping measurement outcomes”, “linear embedding lower lipschitz inverse closure set normalized secants semialgebraic”, “Kech Wolf mixed states”, “overlapping quantum tomography injective secants Hölder” and the embedding paper title with journal and DOI. Read these preprint passages directly.

- [Heinosaari, Mazzarella and Wolf v3, pp. 3–5, Propositions 1–3](../../00-references/local-readout/1109.5478v3.pdf) give the operator-system construction, difference test and dimension accounting for arbitrary priors.
- [Blumensath v2, pp. 3–4, Definition 1](../../00-references/local-readout/0911.3514v2.pdf) gives a uniform test on unions of linear subspaces. Replacing each state space by its whole affine hull here would incorrectly rule out six.
- [Birbrair, Fernandes and Jelonek v1, pp. 7–8, Lemma 4.2](../../00-references/union-geometry/2001.00753v1.pdf) give the closed-secant criterion for linear projection. Finite-dimensional changes of norms preserve finiteness of the inverse bound. The constants below use the physical norms throughout.
- [Kech, Vrana and Wolf v2, pp. 6–7, Theorem III.3 and Corollary III.4](../../00-references/code-union/1503.00506v2.pdf) compare smooth embeddings and robustness of tomography for closed submanifolds. Our shared boundary point is singular. UG7 uses positive measurements on the same alphabet and the all-input variation metric.

The journal abstract of [Cotler and Wilczek](https://doi.org/10.1103/PhysRevLett.124.100401) concerns simultaneous reduced states. The overlap here is between possible supports of the entire state. Screened the embedding references and journal metadata, without a complete forward-citation search or verification of all journal versions. A web query restricted to Google Patents for “quantum tomography subspaces prior information” gave no direct result. These arguments specify no new hardware, dynamics, or phase-space observable. See the [phase comparison](bibliography/) for the broader survey. The following specializations and bounds are derivations with priority unassigned.

## UG1 · PROVED · Actual and limiting directions

Let $f,u,v$ be unit vectors with $u,v\perp f$ and $r=|\langle u,v\rangle|<1$. The inner product is linear on the right. Write $F,U,V$ for their pure states, $E=\mathrm{span}\{u,v\}$ and $S=\mathbb C f\oplus E$. Use all orbital density operators supported on either $(f,u)$ or $(f,v)$, counting $F$ once. Measurements are fixed one-copy POVMs with finitely many reports and act as the identity on any spectator. Only the orbital state is sought. Every operator below can be compressed to $S$ for the difference test.

Write $X=U-F,\ Y=V-F,\ Z(w)=|w\rangle\langle f|+|f\rangle\langle w|$. The real span of differences consists of
$$
 H=aX+bY+Z(w),\qquad w=cu+dv,\qquad a,b\in\mathbb R,\quad c,d\in\mathbb C .
$$
The two population terms are independent by compression to $E$, and the off-diagonal block uniquely determines $c,d$. Each code contains a full relative ball around its own maximally mixed state. Thus these are six real dimensions. Write $L_1=\{b=d=0\}$, $L_2=\{a=c=0\}$ and $T_0=\{a=b=0\}$.

Let $D(H)=\|H\|_1/2$, $M(H)_j=\mathrm{tr}(M_j H)$, $V_{\rm out}(x)=\sum_j |x_j|/2$ and $N=\ker M$ **in this six-space**. Normalize directions by $D(H)=1$. Then

| Directions | Exact test on $H$ |
|---|---|
| Differences of distinct allowed states, up to scaling | $ab<0$ or $H\in L_1\cup L_2$ |
| Closure of these directions | $ab\le 0$ |

Indeed the first code has states $F+aX+Z(cu)$ with $0\le a\le1$ and $|c|^2\le a(1-a)$. The second has the analogous constraint. All same-code directions occur near a relative interior point. A cross difference has opposite population signs unless one state is $F$. Conversely for $a>0>b$, choose the two populations $ta,-tb$ and coherences $tc,-td$. Both constraints hold for all sufficiently small $t>0$. Reverse the difference for the other signs. Taking limits fills the axes with arbitrary coherences, including the whole four-dimensional tangent space $T_0$.

Consequently injectivity is equivalent to $N$ missing the first row. The least Lipschitz inverse coefficient $K$ satisfies
$$
 \frac1K=\min_{D(H)=1,\ ab\le0} V_{\rm out}(M(H)),
$$
with zero denoting failure of uniform stability. The minimum exists by compactness. A finite $K$ is equivalent to $N=0$ or a **single line with $ab>0$** away from the origin. Indeed any subspace of dimension at least two meets $a=0$ nontrivially. Since $m$ reports have rank at most $m-1$, stability requires at least six. On the convex hull any nonzero kernel fails even injectivity by the relative interior argument. This would require at least seven, which suffice by measuring six independent forms. Arbitrary states on $S$ have eight real parameters, requiring at least nine reports.

## UG2 · PROVED · Every injective unstable inverse has sharp exponent one half

If injective, $M$ has rank three on each $L_i$. In particular at least four reports are necessary. The projection of $N$ onto $(a,b)$ is zero or a line with nonnegative product. Otherwise $N$ would contain a direction of negative product. Thus for some $0\le\theta\le1$ the form
$$
                    \theta a-(1-\theta)b
$$
vanishes on $N$ and belongs to the row span of $M$. Its modulus is bounded by $C V_{\rm out}(M(H))$ for a finite $C$. For a cross difference with $a\ge0\ge b$ this bounds $\min(a,-b)$ from above. One state is within $\sqrt{C t}$ of $F$ in trace distance, where $t$ is the report variation, since $D(aX+Z(cu))^2=a^2+|c|^2\le a$. By contraction the other law is within $t+\sqrt{Ct}$ of the law of $F$. On each code separately the injective linear map has a finite inverse bound. Calling the larger of these bounds $B$, the full distance is at most $\sqrt{Ct}+B(t+\sqrt{Ct})$. This gives a uniform Hölder bound since $t\le1$.

If stability fails, choose a nonzero $H\in N$ with $ab=0$ and orient it with $a\ge0\ge b$. Use the UG1 construction with small scale $s$. Wherever a population is zero, replace it by $2s^2$ times the squared modulus of the corresponding unscaled coherence. This makes the positivity constraints hold and changes the difference to $sH+O(s^2)$. The two states approach $F$, their distance is of order $s$ and their report variation is $O(s^2)$. No exponent greater than $1/2$ works. This is a statement about deterministic inversion of probabilities. Sampling rates require a statistical model.

## UG3 · PROVED · Minimum counts with one prescribed rejection

For an effect $Q$ set $q_h=\langle h,Qh\rangle$, $\delta_1=q_u-q_f$, $\delta_2=q_v-q_f$. Assume both contrasts are strictly positive. Let
$$
 q(H)=\mathrm{tr}(QH)=\delta_1 a+\delta_2 b+\ell_1(c)+\ell_2(d),\qquad
 \ell_1(c)=2\Re(c\langle f,Qu\rangle),\quad
 \ell_2(d)=2\Re(d\langle f,Qv\rangle).
$$
All lower bounds require only $q|_{L_1+L_2}$ in the report row span. This is equivalent to recovery of the rejection probability by an affine functional of the law on the union, including a known offset at $F$. In particular a subset of reports, or a fixed stochastic marking of reports, suffices. For the upper bounds here assume the compression of $A=I-Q$ to $S$ is strictly positive. Keep $Q$ as one actual report.

| Active forms among $\ell_1,\ell_2$ | Least reports for injectivity | Least reports for stability |
|---|---:|---:|
| Both | 4 | 6 |
| Exactly one | 5 | 6 |
| Neither, including exact darkness $q_f=0$ | 5 | 7 |

**Necessity.** With four reports $\dim N\ge3$. For injectivity $\dim (N\cap T_0)\le2$, since projections onto either coherence coordinate must be injective there by UG1. By UG2 the projected population space then has dimension one and $\dim(N\cap T_0)=2$. Both coherence projections are onto. Exactly one active form cannot vanish on that graph. With neither active, the population line must satisfy $\delta_1 a+\delta_2 b=0$, contradicting the nonnegative product. For stability with six, the necessary same-sign line is likewise excluded with neither active. Positivity implies $Qf=0$ if $q_f=0$.

**Sufficiency of the following choices of rows.**

- For five use $q,a-b,\Re(c+d),\Im(c+d)$. The last three already exclude every actual difference in UG1. Without any prescribed rejection these three alone give four reports.
- For four with both forms active use $q,a-b,h_1(c)+h_2(d)$, choosing real forms $h_i$ independent of $\ell_i$ on each complex coordinate. A kernel vector has $a=b$. On either $L_i$ both populations then vanish and the two independent forms kill its remaining coherence.
- For six put $z=P_EQf$ with $P_E$ the orthogonal projection, $\gamma=\|z\|>0$. Choose the kernel line generated by
$$
                   X+Y+Z\left(-\frac{\delta_1+\delta_2}{2\gamma^2}z\right).
$$
  It annihilates $q$. Complete $q$ to a basis of the five forms vanishing on that line. Without a prescribed rejection the line generated by $X+Y$ suffices.
- For seven complete $q$ to a full basis of six forms.

**Positivity with the prescribed effect.** To add $n-1$ chosen forms, represent each on $S$ by a Hermitian $B_i$ under the trace pairing. With $A_S$ the compression of $A$, the operators $A_S/n+\epsilon B_i$ and $A_S/n-\epsilon\sum_i B_i$ are positive for sufficiently small $\epsilon>0$ and sum to $A_S$. Their response rows together with $q$ give exactly the desired span since the row of $A_S$ is $-q$. To keep the full effect $Q$ even outside $S$, let $J=A^{1/2}\iota A_S^{-1/2}$ for the inclusion $\iota:S\to\mathcal H$. It is an isometry. Lift each of the $n$ compressed pieces $C_i$ to
$$
 A^{1/2}\left[J A_S^{-1/2} C_i A_S^{-1/2}J^*
                    +(I-JJ^*)/n\right]A^{1/2}.
$$
The sum is $A$ and compression returns $C_i$. For unrestricted measurements apply the construction with $A=I$, omitting $Q$.

All three rows of the table occur even with the ideal monitoring inequalities. For example take $Q=(I-F)/2+\eta^2 F+(\eta/4) Z(e)$ for a unit $e\in E$, $0\le\eta\le.005$. On $(f,e)$ the Schur tests give $Q\ge(I-F)/4$ and $I-Q>0$, with $q_f=\eta^2$. Take $\eta=0$ for darkness. For $\eta>0$ choose $e$ orthogonal to exactly one or to neither of $u,v$. These are abstract POVMs. Their small signed perturbations of a positive split need not be easy to calibrate.

## UG4 · PROVED · Processing a fixed law and splitting the flag

**A fixed fine record.** Suppose a finite POVM already gives one report $Q$ and finitely many acceptance reports. Every row of the whole map on the six-space is in the span of the acceptance rows since they sum to $-q$. Any $n-1$ forms from this span can be retained together with $Q$ in $n+1$ reports. Express each selected form as a real combination of acceptance rows. For accepted cell $j$ use probabilities $1/n+\epsilon b_{ij}$ on the first $n-1$ labels, where $b_{ij}$ are those coefficients. Use the remainder on label $n$. Finiteness makes them nonnegative for sufficiently small positive $\epsilon$. This costs one input-independent classical draw conditional on the accepted cell, with $n$ possible outputs and a table of $n-1$ real probabilities per such cell. It preserves all rejection events. No bound on required precision follows from this argument.

For an injective fine record with the positive contrasts of UG3, the **injectivity column of UG3 is attainable with one possible exception**. Select the separating population form of UG2. Whether it can have $0<\theta<1$ depends on the projection of $N$ onto $(a,b)$.

- For zero projection or strictly positive product, choose $0<\theta<1$. On each two-real-dimensional coherence plane the row space restricts onto the full dual by injectivity. Two generic rows therefore span both restricted duals. Indeed the two nonzero determinant polynomials in the chosen row coefficients have a nonzero product. If both $\ell_i$ are active take $q$ as one of the two and choose the other outside two proper subspaces. Together with the population form these rows exclude negative product and both same-code kernels. Keep $q$ in addition if necessary.
- For an axis, say the projection is $a=0$, the separator is $a$. On $L_2$ one needs **three** independent rows in addition to $a$. The row $q$ is nonzero there since $\delta_2>0$. Complete it with two generic rows which also span the two coherence coordinates on $L_1$ by the same polynomial argument. This gives five reports. Four are impossible in this case even with both forms active. In fact any injective coarsening has a kernel containing $N$, so its projected line is again $a=0$. One of at most three independent rows would be $a$, leaving rank at most two on $L_2$. The other axis is symmetric.

Thus the four-report conclusion for a given injective record requires the **non-axis** condition in addition to both forms being active. Every stable fine record satisfies it. A stable record also attains the stability column. For full rank all of UG3 is available. At rank five the same-sign kernel already fixes the desired five-dimensional row span, so complete $q$ to a basis of it. These conclusions are for exact probabilities and classical randomization. They do not assert a well-conditioned deterministic four-report table. With a singular $A_S$ the available span for arbitrary subdivisions of $A$ is the set of forms represented on $\mathrm{ran}(A_S)$, extended by zero on its kernel. Necessity follows by domination by $A_S$, and sufficiency follows by the positive split on its range using the same lift with the inverse restricted to the range.

**An exactly dark aggregate.** Suppose $q_f=0$ and $Q$ is obtained by marking $s\ge1$ reports with strictly positive probabilities, all others with zero. Every marked effect annihilates $f$ by positivity. On $T_0$ all their rows vanish and the remaining rows sum to zero. Stability requires rank four on $T_0$ and injectivity requires rank two on each single-code coherence plane. Together with UG3 this gives
$$
     m_{\rm stable}\ge\max(7,s+5),\qquad
     m_{\rm injective}\ge\max(5,s+3).
$$
These counts are sharp for freely chosen **deterministic** subdivisions when $Q$ is positive definite on $E$ after compression and $A_S>0$. For $s=1$ use UG3. For $s\ge2$ divide $Q$ on $E$ to add the form $a-b$ by a small positive split, possible because $U,V$ are linearly independent. Lift on the range as above. Subdivide one of the pieces proportionally if more marked labels are required. The aggregate already gives the independent form $\delta_1 a+\delta_2 b$. Divide $A$ into five pieces to add all four coherence coordinates for stability, or three to add the two components of $c+d$ for injectivity. This accounts for every report.

**A merged flag.** UG3 lower bounds survive any merger that retains the rejection row in the span. The extra marked-label bounds use positivity of the marking, so signed affine calibration alone does not imply them. If rejection is hidden and has no required affine readout, the unrestricted four and six counts apply when the original record permits all six forms. Use the same randomized table on *all* cells, including rejections, for the chosen three or five forms. A separately accessible flag would be additional data. Computing a rejection probability by first inverting the state is a nonlinear task in general and does not supply a rejection event on each incident.

## UG5 · PROVED · Price of a nearly dark report with six labels

Assume six reports are stable, $q$ lies in the row span and $\delta_i>0$. Write $q_{\min}=\min(q_u,q_v)$ and $\delta_{\min}=q_{\min}-q_f$. Then $\gamma=\|P_EQf\|>0$ and
$$
 K\ \ge\ \frac{\delta_1+\delta_2}{2\gamma}.
 \tag{1}
$$
When $Q$ is one report there is a second bound
$$
 K\ \ge\ \frac{\delta_{\min}}{(1-q_{\min})\gamma}.
 \tag{2}
$$

**Proof.** Orient the kernel generator $H=aX+bY+Z(w)$ with $a,b>0$. Then
$$
             2\gamma\|w\|\ge a\delta_1+b\delta_2
$$
by $q(H)=0$. Any matrix in our space having this off-diagonal block has $D$ at least $\|w\|$. Indeed subtract its conjugate by $I-2F$ and divide by two to isolate $Z(w)$ without increasing the trace norm. Both $H-aX$ and $H-bY$ belong to the closed cone of secants by UG1. Their report variations are at most $a,b$ by contraction, giving (1).

For (2) order $\delta_1\ge\delta_2$ and put $R=Y/\delta_2-X/\delta_1$. Now $q(R)=0$ and
$$
       R=V/\delta_2-U/\delta_1-(1/\delta_2-1/\delta_1)F.
$$
Use $H+a\delta_1 R$ and $H-b\delta_2 R$ as the two closed-cone tests. Their smaller response is $\min(a\delta_1,b\delta_2)V_{\rm out}(M(R))$, and their $D$ norms are at least $\|w\|$. Thus $K\ge 1/(\gamma V_{\rm out}(M(R)))$. **For a single rejection report** the rejected coordinate is zero on $R$. The sum of positive increments on accepted coordinates is bounded by the accepted mass of $V/\delta_2$, namely $(1-q_v)/\delta_2$. This proves (2). A split or stochastic flag may carry variation within rejection even when its aggregate increment is zero. Merging that variation first would bound the inverse of the merged measurement only.

**Bounds from monitoring alone.** Since $Q^2\le Q$, $\gamma^2\le q_f(1-q_f)$. There is a stronger use of the operator promise. Suppose on $S$
$$
 Q\ge\lambda(I-F)-\epsilon I,\quad q_f\le\alpha,\qquad
 \lambda>\alpha+\epsilon,\qquad \epsilon\ge0 .
$$
The case $q_f+\epsilon=0$ precludes six stable reports. Otherwise positivity of the shifted operator gives
$$
 \delta_1+\delta_2
 \ge 2(\lambda-\alpha-\epsilon)+
           \frac{(1-r)\gamma^2}{\alpha+\epsilon}.
$$
Indeed its Schur complement on $E$ supplies the two squared overlaps of $z$ with $u,v$ divided by $q_f+\epsilon$. On $E$ the least eigenvalue of $U+V$ is $1-r$. Minimizing the resulting bound in (1) over $\gamma>0$ gives
$$
             K\ge\sqrt{\frac{2(\lambda-\alpha-\epsilon)(1-r)}{\alpha+\epsilon}}.
 \tag{3}
$$
The singular order at small false rejection for fixed $r<1,\ 0<\lambda<1$ is attainable up to constants in abstract POVMs. Generalize the UG3 example with a fixed unit $e\in E$ to
$$
              Q=\kappa(I-F)+\eta^2 F+\tau\eta Z(e),\qquad
              \lambda<\kappa<1,\qquad 0<\tau^2<\kappa-\lambda .
$$
The Schur test gives $Q\ge\lambda(I-F)$ and $I-Q$ stays uniformly positive for sufficiently small $\eta>0$. Write $w=t e+w'$ where $t=\Re\langle e,w\rangle$ and take three real orthonormal coordinates of $w'$ in the real orthogonal complement of $e$ in $E$. Split acceptance to measure these three coordinates and $a-b$ in addition to $q$. The split size can be fixed uniformly for small $\eta$ by the uniform strict positivity of $A_S$. On the closed cone $|a|+|b|=|a-b|$. The four forms and $q$ are bounded by a constant times report variation, uniformly in $\eta$, by subtracting the known share of $-q$ before dividing by the split size. Since
$$
           q(H)=(\kappa-\eta^2)(a+b)+2\tau\eta t ,
$$
one also controls $|t|$ by a constant times variation divided by $\eta$. Use $D(H)\le|a|+|b|+\|w\|$. This gives $K=O(1/\sqrt{q_f})$, matching (3) at $\epsilon=0,\ \alpha=q_f$.

## UG6 · CONDITIONAL · Consequences for the orbital experiment

Use [LR1–4](../phase-030-local-readout/REPORTS.md), [LF4](../phase-030-local-readout/FILTER.md) and the overlap bound $r<.001$ in [US1](SEVEN.md). All constants below are before optional whole-report replacement. For six stable reports the following are strict **lower bounds** on $K$.

| Available information | Nominal | With .0005 slack |
|---|---:|---:|
| Operator promises alone, rejection row in the span | 131 | 21 |
| Rejection effect of LF4, rejection row in the span | 6400 | 990 |
| Rejection effect of LF4 as a single report | 14000 | 2170 |

The first row uses (3) with $\lambda=1/4$, $\epsilon=0$ or $.0005$ and $\alpha=.000029+\epsilon$. In the last two rows slack means $\|Q'-Q\|\le.0005$ against the nominal effect. This follows from an all-input TV budget of that size with a fixed subset or stochastic marking of the reports. With arbitrary signed affine calibration the effect error would need its own bound.

To see the additional information, for $g=g_T,g_X$ put $m=\langle f,g\rangle$, $h=(g-mf)/\sqrt{1-|m|^2}$ and $z_g=\langle f,Qg\rangle$. Then
$$
 \langle f,Qh\rangle=\frac{z_g-m q_f}{\sqrt{1-|m|^2}},\qquad
 q_h=\frac{q_g-2\Re(\bar m z_g)+|m|^2 q_f}{1-|m|^2}.
$$
Take $u=h_T,v=h_X$. From the [phase 030 receipt](../phase-030-local-readout/experiments/filter.txt) use

| $g$ | $q_g$ | $\Re z_g$ | $\Im z_g$ |
|---|---:|---:|---:|
| Delay | .6187995591 | .0000129158 | .0000051798 |
| Translation | .5636257258 | −.0000063426 | .0000882839 |

Charge $10^{-6}$ in absolute value per displayed scalar or complex element. This covers three accepted elements each below $2\cdot10^{-7}$ error by LR4, $10^{-9}$ overlap error for the complement and decimal rounding. With $|m|<.004$, $q_f<.000029$, both orthogonalized moduli are positive and bounded above respectively by $x=.0000151$, $y=.000090$. The contrasts exceed $.618$ and $.5635$ respectively, even using $|z_g|\le.000090+.004\cdot.000029$. Inverting the two-vector Gram matrix gives
$$
        \gamma^2\le\frac{x^2+y^2+2rxy}{1-r^2}<(.000092)^2.
$$
An effect error $\epsilon$ increases the upper bound on $\gamma$ by at most $\epsilon$ and reduces each contrast bound by at most $2\epsilon$. Thus (1) gives the middle row by using the conservative numerator $1.18-4\epsilon$. For (2) use $\delta_{\min}>.5635-2\epsilon$ and $1-q_{\min}\le.437$. These estimates use no details of the assignment of bright cells. The [rational check](checks/geometry.py) verifies the two modulus bounds, the common contrast bound and the first and last rows from the displayed inputs. See [its output](experiments/geometry.txt). It uses Python 3 standard-library fractions, no files or random inputs. Replay from this directory with

    python3 -I -S -B -W error checks/geometry.py

A common replacement independent of input with probability $1/5$ multiplies all finite $K$ by $5/4$ exactly. This channel is separate from monitoring. For these templates both coherence forms are active nominally, so any stable fine record with the single rejection also admits an exactly injective four-report randomization by UG4. Its inverse is unstable by UG1, with exponent given by UG2. This explains why such an existence result does not give the well-conditioned four-report receiver excluded by LR5.

## UG7 · PROVED · Distance to failure under unrestricted measurement errors

For a fixed report alphabet consider all POVMs with the same spectator independence. Set
$$
 d(M,M')=\sup_{\rho}V_{\rm out}((M-M')(\rho)),
$$
over **all** incident density operators. Let $R_*$ be the infimum of this distance from $M$ to measurements failing injectivity on the promised union. Then
$$
              \frac{1}{2K}\ \le\ R_*\ \le\ \frac{1}{K+1}
$$
with both endpoints zero when $K=\infty$. This argument also works for any set of at least two density operators with $1/K$ defined as the infimum over its actual normalized differences.

Indeed a traceless $H$ with $D(H)=1$ is a difference of two density operators given by its positive and negative parts. Thus the response margin decreases by at most $2d(M,M')$, proving the lower bound and uniform stability below it. For the other direction take an actual normalized difference $H$ and write $v=M(H)$, $s=V_{\rm out}(v)$. If $s=0$ the claim already holds. Otherwise the positive and negative parts $v^+,v^-$ each have mass $s$. Construct another POVM $B$ by testing the support of the positive part of $H$. On success output $v^-/s$, otherwise $v^+/s$. This yields $B(H)=-v/s$ exactly. The fixed mixture
$$
                        M'=(M+s B)/(1+s)
$$
has zero response there and distance at most $s/(1+s)$ on every input. Take normalized actual differences approaching the infimum. Attainment at the infimum is unnecessary. In particular every injective unstable law is arbitrarily close to a noninjective law.

For the nominal single rejection in UG6, any six-report map can therefore lose even injectivity within TV $1/14001$ under the aggregate error model. If stable, use the strict UG6 inequality to choose an actual secant with $s<1/14000$. If unstable the infimum is zero. The rejection effect may change within the same budget. This mixture uses an arbitrary extra measurement in the error class. It gives no implementation using small perturbations of the individual circuit layers, and it does not preserve an exactly fixed rejection operator.
