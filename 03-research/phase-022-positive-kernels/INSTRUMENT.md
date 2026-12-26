# What the outcome kernel predicts about a returned electron

## Record check

12 December 2026. Reviewed the [question](README.md), [design](DESIGN.md), [rules](../../GUIDELINES.md), [goal](../../05-meta-and-planning/05-GOAL.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 021-17](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [forms](../../02-foundations/FORMS-AND-MEASUREMENTS.md), [ID6–ID9](../phase-009-information-disturbance/EQUIVALENCE.md), [ID10–ID13](../phase-009-information-disturbance/FRONTIER.md), [BR2](../phase-014-background-floor/RECEIVER.md), [MX1–MX4](../phase-020-fixed-marginals/SPATIAL.md), [FS1](../phase-021-finite-probes/SPATIAL.md) and the [last decision](../phase-021-finite-probes/FINAL-MEMO.md). Record searches covered instruments, survival, channels, disturbance, fidelity, positive kernels, pulse controls and marginal calibration. ID10 treats the average over a fixed frame. Here the return must work before an adversary chooses the axis, and the word register that is subsequently erased may be compulsory. The paired loss, spatial rival, conditional pulses and numerical thresholds were selected after inspection.

**CITED.** Supplementary arXiv and journal searches covered positive kernels of instruments, compatible channels, Lüders operations, RMS disturbance, qubit worst-case fidelity, trace norms and rotation corrections. [Pellonpää, v1, pp. 13–15 and 29, Theorems 3 and 10](https://arxiv.org/pdf/1202.5905v1#page=13) treats compatible instruments and the completely positive map criterion. [Ozawa, v1, p. 2, (8)](https://arxiv.org/pdf/quant-ph/0207121v1#page=2) defines RMS disturbance. [Heinosaari et al., v1, pp. 2–3, Theorems 1–2](https://arxiv.org/pdf/1710.00878v1#page=2) compare observable and channel compatibility. [Barnum, v1, Appendix A](../../00-references/measurement-disturbance/quant-ph-0205155v1.pdf) gives the fixed-effect entanglement fidelity ceiling. See the [prior review](../phase-009-information-disturbance/bibliography/DISTURBANCE-REVIEW.md) for operation fidelity, information and binary coherence bounds. These are selected comparisons. No priority claim or new capture device is proposed.

## KI1 · PROVED · Adding exactly the output indices

Use a two-dimensional incident code and a returned qubit identified with that code in a fixed laboratory frame. Every trial must return a system, including on a null report. All recovery operations are included in the instrument. A destructive counter requires extra resources for this question. The output test is a bounded **orbital** sign, with no assumption about a simultaneous readout of canonical generators.

Let the calibrated coherent family $\psi_g$ span the code, and retain all phases and the complete record, with standard Borel events B. The kernel $K_B(g,h)=\langle\psi_g,M(B)\psi_h\rangle$ fixes the effects by linearity. Consider instead a countably additive positive kernel on the enlarged list $(g,a)$, with $a=0,1$ labeling a returned basis, subject to
$$
 \sum_a L_B((g,a),(h,a))=K_B(g,h).
$$
These conditions are necessary and sufficient for an instrument with
$$
 L_B((g,a),(h,b))
 =\langle\psi_g,\mathcal I_B^*(|a\rangle\langle b|)\psi_h\rangle .
$$
Indeed a positive matrix on each finite list follows by writing Kraus operators and taking the Gram of their output components. Conversely any vanishing linear combination of the input vectors gives zero squared norm summed over output indices by the partial trace. Each nonnegative summand vanishes. Kernel Cauchy–Schwarz then removes that relation in every entry. Thus the kernel descends to the code. In an orthonormal input basis its positive block matrix factors as a Gram matrix. Reshaping the Gram vectors into output components gives Kraus matrices for B, and additivity holds for the maps by the original entries. The total operation preserves trace. Unlike a choice of environment amplitudes, L is unique for a specified instrument. A change of input phases or output basis acts by the corresponding congruence. Joint rotations of input, return frame and tested axes leave the following scores unchanged.

Let the total channel act by $r\mapsto c+Tr$ on Bloch vectors. For the unit axis u write $A=u\cdot\sigma$. The squared RMS disturbance at input r in a measurement dilation is
$$
 d_u^2(r)=2-\langle\{A,\mathcal I_{\rm all}^*(A)\}\rangle_r
 =2-2u^\top T u-2(u\cdot c)(u\cdot r).
 \tag{1}
$$
This follows by squaring the output minus input observable, using both squares equal to I, then compressing the cross terms in the initialized apparatus. Thus just the total L determines (1). At either eigenstate it is four times the probability of a changed sign. On the equiprobable eigenstate pair the mean repeat probability is $(1+u^\top T u)/2$. The score below maximizes the **smallest** such probability. It also minimizes the largest squared disturbance at the mixed center. An axis is tested after the instrument is chosen. Conditional on the first record, the apparatus has no advance knowledge of that axis.

## KI2 · PROVED · A sharp three-dimensional reduction for arbitrary qubit outcomes

Write the full POVM as $E_z\,d\mu(z)$ with $\mu=\operatorname{tr}M/2$, $E_z=I+x_z\cdot\sigma$, $|x_z|\le1$. Include every null in this formula. For $x=x_z$ set
$$
 s_x=\sqrt{1-|x|^2},\qquad D_x=s_x I_3+(1-s_x)\widehat x\widehat x^\top,\qquad D_0=I_3 .
$$
Let $\|\cdot\|_*$ be the sum of singular values. Over all instruments with these effects and unrestricted return in the specified frame,
$$
 \boxed{\displaystyle
 q_*=\max_{\mathcal I}\min_{|u|=1}u^\top T u
 =\min_{W\succeq0,\ \operatorname{tr}W=1}\int\|D_x W\|_*\,d\mu .}
 \tag{2}
$$
Here W is real symmetric. The best paired repeat probability is $(1+q_*)/2$. For an antipodally symmetric law of x this is also the best worst pure-state overlap. In that case the minimum over instruments of $\max_{u,r} d_u^2(r)$ is $2(1-q_*)$.

**One weighted test.** In finite dimensions the positive block measure of KI1 has trace $2\mu$. Taking entrywise densities and testing countably many rational vectors gives positive blocks almost everywhere. At each outcome the operation density factors through $\rho\mapsto\sqrt{E_z}\rho\sqrt{E_z}$ followed by a channel. Indeed divide each Kraus matrix on the right by $\sqrt{E_z}$ on its support. For the resulting matrices $C_j$, $\sum_j C_j^* C_j$ is the support projector, and a fixed replacement state completes the channel on the complement. Matrix roots and support inverses are Borel, so the construction works for continuous and singular records.

For input difference $u\cdot\sigma$ the square-root operation gives
$$
 (x\cdot u)I+(D_x u)\cdot\sigma ,
$$
by diagonalizing along x. Its trace norm is $2|D_xu|$ since $|D_xu|^2=(x\cdot u)^2+s_x^2|u|^2$. Write $T_z u$ for the output Pauli vector of this difference after the channel. Trace-norm contraction on Hermitian differences follows by splitting positive and negative parts. Hence $|T_z u|\le|D_xu|$ for every u, including at rank one. This means $T_z=H_zD_x$ for a real contraction, defined first on the range and extended by zero. Also $T=\int T_z\,d\mu$. Consequently
$$
 \operatorname{tr}(WT_z)\le\|D_x W\|_* .
$$
A proper rotation $H_z$ attains equality. In a singular-value decomposition of $D_x W$, align the two orthonormal frames. The product has nonnegative determinant, and if singular one can choose the unused sign freely. The rotation is realized by a qubit unitary after the square root. Frames can be selected measurably by ordering eigenvalues and applying Gram–Schmidt to projected coordinate vectors in each eigenspace, with the same rule for completing null spaces. Thus the maximum of the integral is the integral of these maxima.

**One apparatus for every axis.** The feasible density blocks are a convex weak-star compact subset of matrix-valued $L^\infty(\mu)$. Trace two gives a uniform bound. Positivity and the fixed partial trace are closed by testing against integrable functions. Their integrated T matrices therefore form a compact convex set. Minimizing $\operatorname{tr}(WT)$ over W gives the smallest eigenvalue of the symmetric part of T. Finite-dimensional bilinear minimax now gives (2) with attainment. Equivalently one may restrict to random rotations after the square roots. The measurable fields in the compact convex hull of proper rotations are weak-star compact by the same argument using countably many supporting inequalities. They give the same maximum for every W. Each such matrix implements a unital channel by convexity, with that matrix as its Bloch action. These fields need no extra reported flag.

If the law of x is antipodal, average this last optimal field conditionally on x, then symmetrize it at $x,-x$. This preserves T since $D_{-x}=D_x$ and makes $c=\int H_x x\,d\mu=0$. Any worst individual overlap is bounded above by the worst paired overlap, and the symmetrized channel attains it. Equation (1) gives the disturbance claim. Without symmetry the paired assertion still holds. The choice $W=I_3/3$ alone returns the average-axis bound of ID10, since $\operatorname{tr}D_x=1+2s_x$. It need not minimize (2).

## KI3 · PROVED · An axis test and the cost of an erased measurement

For a single preassigned axis u take $W=uu^\top$ in the weighted calculation. With $P=I_3-uu^\top$ the attainable maximum correlation is
$$
 q_u=\int \sqrt{1-|Px|^2}\,d\mu .
 \tag{3}
$$
Equivalently, rotate $D_xu$ to the positive u axis when nonzero. A classical decoder giving a new report Z replaces x by $\bar x=E[x\mid Z]$ in its normalized effects under the center law. A device free to measure just that decoded POVM can therefore attain a larger value. More precisely
$$
 q_u^{\rm decoded}-q_u^{\rm raw}
 \ge\tfrac12 E|P(x-\bar x)|^2
 =\tfrac12\operatorname{tr}\left[P(J_{\rm raw}(0)-J_{\rm decoded}(0))\right].
 \tag{4}
$$
Indeed $\sqrt{1-|p|^2}+|p|^2/2$ is concave on the closed disk by its interior Hessian and continuity. Use conditional Jensen and $J(0)=E[xx^\top]$. The two maxima agree exactly when $Px$ is determined by Z almost surely. This compares two classes of instruments. If the raw word is actually measured, any return operations depending on it and on subsequent randomness still define an instrument for that raw observable. Erasing the word afterward cannot remove this restriction. Coherent recombination before any word is measured is a different resource.

**Temporal electron.** Take the [JT1](../phase-012-joint-register/JOINT-TARGET.md) sign axis y on the two incident rails, the 100 ps aperture, $v=0.133$ and the [BR2](../phase-014-background-floor/RECEIVER.md) gate and sea. The [full-yield rotor decoder](../phase-017-asymmetric-records/TEMPORAL.md) meets both off caps 0.370 and 0.42. For a direct implementation of its logical POVM, every effect including failure has $|x|\le v$ by dilution. Therefore (3) gives repeat probability at least $(1+\sqrt{1-v^2})/2>0.9955$ at the optimum. This assumes the entire logical operation can be chosen, even on failure. It assigns no sea or drive price to an alternative direct apparatus.

For mandatory raw readout write a word effect as $wI+d\cdot\sigma$ in the [certified table](../phase-014-background-floor/experiments/certificate.txt). The contribution to (3) is $\sqrt{w^2-d_x^2-d_z^2}$. Here is an integer check. The first three entries in each row below are floors of $10^6(w,|d_x|,|d_z|)$. With floors $a,b,c$, bound the squared contribution in millionth units between $a^2-(b+1)^2-(c+1)^2$ and $(a+1)^2-b^2-c^2$. Squaring the last two integers verifies the outward bounds.

| Word | a | b | c | Lower | Upper |
|---|---:|---:|---:|---:|---:|
| 111 | 52035 | 13875 | 49976 | 4171 | 4199 |
| 110 | 121259 | 6273 | 70484 | 98469 | 98472 |
| 101 or 011 | 84920 | 7407 | 11454 | 83817 | 83819 |
| 100 or 010 | 185897 | 27079 | 14761 | 183320 | 183322 |
| 001 | 93285 | 24034 | 24734 | 86675 | 86677 |
| 000 | 191783 | 7706 | 89112 | 169647 | 169649 |

Counting both reflected words gives $0.893236<q_y^{\rm raw}<0.893279$, hence best repeat probability between **0.946618 and 0.946640**. This is sharp for arbitrary qubit operations realizing the eight effects. For the gate as a specific physical system it is an upper bound if a returned qubit is required. The capture calculation alone supplies no such return. Logical phase rotations have not been identified with delays of the incident waveform.

## KI3a · PROVED · Exact interval from the central Fisher matrix alone at fixed radius ceiling

Fix u in advance. Suppose the only data are $J=J(0)$ and $|x|\le v$, where $0<v\le1$. Write $D=\sqrt{1-v^2}P+uu^\top$ for $P=I_3-uu^\top$. Feasibility requires $J\succeq0$ and $\operatorname{tr}J\le v^2$. For every such J, among all complete logical measurements, the possible **optima** (3) form precisely
$$
 \boxed{\displaystyle
 1-\frac{\operatorname{tr}J-\|DJ\|_*}{v^2}
 \ \le\ q_u\ \le\ \sqrt{1-\operatorname{tr}(PJ)} .}
$$
The endpoints optimize over measurements with the same J, and each measurement is then equipped with its own best return. These are free logical choices. Prescribing individual word probabilities, the action on a failure, or a physical parent can shrink the set.

Jensen gives the upper bound. The four-point chord construction of [ID11](../phase-009-information-disturbance/FRONTIER.md) with axis u, matrix J and zero contrast requirement has mean zero, covariance J, constant radius $\sqrt{\operatorname{tr}J}$ and constant absolute projection $\sqrt{u^\top J u}$. Thus it attains equality, including for singular J.

For the lower bound write $x=r n$ with unit n when $r>0$. The concave square root lies above the chord in $r^2$ between zero and $v^2$. Hence the integrand in (3) is at least
$$
 1-r^2/v^2+(r^2/v^2)|Dn| .
$$
The last term is $\|Dxx^\top\|_*/v^2$. Integrate and apply the triangle inequality. To see that the bound is sharp even for oblique u, let $S=|DJ|=\sqrt{JD^2J}$ and take an orthogonal Q with $QDJ=S$ by polar decomposition. Use support inverses. Diagonalize $J^{-1/2}SJ^{-1/2}$ on the range of J, with orthonormal eigenvectors $a_i$ and nonnegative eigenvalues $\lambda_i$. Set $b_i=J^{1/2}a_i$. Then
$$
 J=\sum_i b_i b_i^\top,\qquad QD b_i= S J^{-1/2}a_i=\lambda_i b_i .
$$
The last equality uses $\operatorname{ran}S\subseteq\operatorname{ran}J$. Give the pair $\pm v b_i/|b_i|$ total probability $|b_i|^2/v^2$, equally split, and put the remaining probability at zero. This uses at most seven labels, has mean zero and second moment J, and attains the chord pointwise. The triangle bound is also exact since $\sum_i|Db_i||b_i|=\sum_i b_i^\top QD b_i=\operatorname{tr}S$. For $J=0$ use only the origin. Mixing the two endpoint laws interpolates all intermediate values because both J and (3) integrate fixed functions of x. If v is zero the only values are $J=0,q_u=1$.

**CITED.** A follow-up search for minimum classical affinity and the Fuchs–Caves measurement found the same optimizing eigenbasis in [Barnum et al., v1, pp. 4–5, (5)–(11)](https://arxiv.org/pdf/quant-ph/9511010v1#page=4). Apply their affinity calculation to the real positive matrices $J$ and $J^{1/2}D^2J^{1/2}$ by homogeneity. Here that basis supplies directions of the incident measurement, subject also to the radius ceiling and zero mean.

## KI4 · PROVED · Matched spatial precision with different optimal disturbance

Keep the [FS1](../phase-021-finite-probes/SPATIAL.md) spatial code W at $\theta_0=\pi/6$ with the same line orbitals, kinetic and position bounds, independent retention $t\simeq0.447814485$ and visibility v. Here W denotes the encoding only. Use the orthonormal frame $e,d,y$ of [MX2](../phase-020-fixed-marginals/SPATIAL.md). The successful record has density $t(I+v n\cdot\sigma)d\nu$ on two slots and six columns with the continuous product measure of MX1. Use the following two assignments in slot zero, and the opposite sign in slot one.

* **Oblique.** Keep $e,-e,V_+,-V_+,V_-,-V_-$, where $V_\pm=(\sqrt3\,d\pm y)/2$.
* **Axial.** Keep $e,-e$ and two further opposite pairs. Within each remaining column use d on the first three quarters by the local angular cumulative probability and y on the last quarter, with the sign indicated by the pair.

Thus the center laws agree and both continuous marginals remain scalar. The columns cancel at each angle, and each pair cancels upon angle integration in either slot. Before dilution the new law on the code is a normalized POVM. It extends to the spatial line by direct sum with the compressed reference on the orthogonal complement. Only code marginal calibration is imposed here. The new measurement need not be the sharp modular measurement or pass the extra FS2 probes. The positive h mean used in FS1 is unchanged since only $+e$ contributes. Both laws have y reflection, so the same projected rule and reflected split give the same seven BR2 loads and price below 0.42. As in FS1 this concerns classical simulation on the temporal rails.

Both direction laws are antipodal with $E[nn^\top]=\operatorname{diag}(1/3,1/2,1/6)$. Thus their full central Fisher matrices, their worst inverse traces $11/(tv^2)$ by [RR2](../phase-019-optimal-reconstruction/RISK.md) and their ID10 ceilings agree. Yet putting $s=\sqrt{1-v^2}$, their optimal correlations (2) are
$$
 q_*^{\rm axial}=1-t+t\frac{1+5s}{6},\qquad
 q_*^{\rm oblique}=1-t+t\frac{s+\sqrt{1+3s^2}}{3}
 > q_*^{\rm axial}.
 \tag{5}
$$
For the axial law the square-root channel has successful linear part $sI+(1-s)E[nn^\top]$. Its smallest eigenvalue saturates (3) for y. For the oblique law average the test matrix in (2) over all coordinate sign flips. Convexity and reflection symmetry allow a diagonal minimizer. The e entry separates linearly because each direction lies on e or in its orthogonal plane. Unit weight on e costs $(1+2s)/3$ on success. Unit weight in the plane with fractions $p,1-p$ on d,y costs
$$
 \frac{s+2\sqrt{(1-v^2/4)p^2+(1-3v^2/4)(1-p)^2+2s p(1-p)}}3 .
$$
For each oblique direction this follows from the squared two-dimensional nuclear norm being the sum of squared entries plus twice the absolute determinant. The quadratic inside the root has coefficient $(1-s)^2$ and derivative $2(s-1+3v^2/4)\ge0$ at zero for $s\ge1/3$, valid here. The minimum at zero is at most the e cost because $\sqrt{1+3s^2}\le1+s$. Failure adds the same $1-t$ in both. Strict comparison in (5) follows from $4(1+3s^2)-(1+3s)^2=3(1-s)^2>0$. The separation is small at this v. It concerns optimal directional return given the logical record. Requiring the same prior raw measurement in both arms would instead fix the raw optimum.

## KI5 · NO-GO · Even center output tomography and mean fidelity can miss the disturbance

Return to the BR2 effects of KI3. Use the square roots and append a pulse only on
$$
 \mathcal P=\{111,110,001,000\}.
$$
These four word vectors lie in the x,z plane by exact reflection. Apply a Bloch half-turn, implemented by $-i a\cdot\sigma$, about $a=y$ in arm A and about an in-plane unit vector perpendicular to the word vector in arm B. The remaining four operations agree. These instruments have identical full outcome kernels on the code, including every coherent input and every common classical decoding. They even agree on each conditional output at the mixed center since both turns reverse the word vector. Their entanglement fidelities and six-state means agree by ID10 since each affected Kraus trace is zero in both arms. If an ambient domain of preparations is needed, use identical direct-sum extensions off the code with vanishing cross terms. Access to the outcome kernel on a larger orbit alone cannot impose a return rule.

On either y eigenstate record a hit when the word is in $\mathcal P$ **and** the return passes the test for the same input sign. With $w_{\mathcal P}$ the sum of those four weights and $b_{\mathcal P}$ the sum of their contributions in KI3, the two probabilities are
$$
 p_A=(w_{\mathcal P}+b_{\mathcal P})/2,\qquad
 p_B=(w_{\mathcal P}-b_{\mathcal P})/2 .
$$
The word probability is w on either sign, and the square-root operation carries the y difference to a vector along y that A preserves and B negates. The contrast is also the change of the unconditional repeat probability because the other branches coincide. The table gives $0.458362\le w_{\mathcal P}<0.458366$ and $b_{\mathcal P}>0.358962$. Thus $p_A>0.4086$ and $p_B<0.0498$. By (1) these are instruments with different actual disturbance. There is no need to infer the disturbed observable from a variance of classical outputs.

## KI6 · CONDITIONAL · A discrimination test on a single excess electron per trial

Assume, in addition to the calibrated effects, a coherent eight-path register with two returned rails per path, an initialized path, arbitrary single-particle mode unitaries on this space, a shared phase reference and final path and rail readout. The input is the JT1 qubit in two vacant modes of a one-extra-electron sector. The isometry $c\mapsto\sum_i|i\rangle\sqrt{M_i}\,c$ extends to a unitary by basis completion. Use the same isometry in both arms. The controlled rotations require one pulse per selected path with identical duration $\tau$ and Hamiltonian norm $\pi\hbar/(2\tau)$ assuming equal axis cost. No extra outcome is supplied to the original reconstruction task. Read path and the final y sign together for the disturbance test. A classical copy of the path may feed the unchanged decoder. In particular path 000 still fails in that decoder. Final destructive detection suffices to test the channel before readout. This construction emulates the incident **effects** of the 100 ps design on its promised inputs. It neither reproduces the filled-sea source-off process nor provides a return channel for the original three captures. The extra paths, coherent control time, phase calibration and any transfer from temporal modes must be supplied independently.

Blind the apparatus to the sign and use 50 of each in random order. Retain all 100 trials including all failures. Under independent trials and a separately validated systematic error at most 0.01 per hit probability, choose A for hit fraction at least 0.23 and B otherwise. Either false choice has probability at most $\exp[-200(0.168)^2]<0.004$ by the one-sided bounded-sum inequality. Missing events, axis drift, uncontrolled charge sectors and pulse errors must fit the same budget. The test distinguishes the two specified updates. It does not certify an arbitrary instrument, a reusable return after detection, or any disturbance law for unbounded position, momentum or time.
