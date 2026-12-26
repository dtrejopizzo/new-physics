# Can the same seven words supply the undiluted calibration?

## Record check

12 December 2026. Reviewed the [rules](../../GUIDELINES.md), [routes through 020-16](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [JT1–JT2](../phase-012-joint-register/JOINT-TARGET.md), [JR1–JR3](../phase-012-joint-register/DECODER.md), [BR2](../phase-014-background-floor/RECEIVER.md), [MA1–MA4](../phase-020-fixed-marginals/APERTURE.md) and [FO1–FO4](OBSTRUCTION.md). Searches in the project and inherited record covered finite parents, rank-one effects, stochastic postprocessing, concentration and visibility. This is a stronger implementation requirement than the design adopts. The extra weight bins below were chosen after inspection to avoid assuming a smooth angular density.

**CITED.** The [simulation review](../phase-012-joint-register/bibliography/SIMULATION-REVIEW.md) distinguishes a fixed parent from a randomized choice of apparatus. Supplementary arXiv search on finite qubit simulation and rank-one postprocessing, with [Guerini et al., v2, §5, pp. 5–6](../../00-references/decision-count/1705.06343v2.pdf) checked for the single-measurement convention. Here one word is followed by a common state-independent randomization, which may issue continuous labels. No priority claim or new hardware proposal.

## FW1 · NO-GO · Even the undiluted energy and weight marginal escapes every finite parent

Require this marginal on the entire incident JT1 qubit before applying the visibility channel. Every nonzero event effect obtained by processing a finite parent, divided by its trace, lies in the closed convex hull of the parent's nonzero effects divided by their respective traces. This follows by reweighting each reporting probability by that trace. It allows discards and arbitrary extra randomness after readout.

For a fixed positive m take the event with this m and $0\le\lambda\le h$. Writing $r_m=J^*u_m$, the required effect is
$$
 \eta h\left[(1-h/2)r_m r_m^*+(h/2)r_{m+1}r_{m+1}^*\right].
$$
As $h\downarrow0$ its trace normalization tends to the projector onto $r_m$. JT2 gives strictly increasing second-to-first ratios for $m\ge1$. These infinitely many distinct pure states would all belong to the hull. Positivity forces every term of a convex decomposition of a pure state to have that same ray. Finitely many words cannot suffice. The argument uses positive-probability events and never conditions on the endpoint itself. It already applies if one requires this undiluted marginal only, without any other aperture probes.

## FW2 · PROVED · A finite test for concentration in the central row

For the approximate inputs use the [preparations](PREPARATION.md) $P_j$ with $j=-1,0,1$, $\|P_j\|^2\le562$ and $\|KP_j-u_j\|\le\delta=2\cdot10^{-15}$. Only the adjacent pair 0,1 and its two coherent sums are needed here. A statistic zero on failure is evaluated on incident $P/\|P\|$, then its expectation is multiplied by $\|P\|^2/\eta$, $\eta=4/5$. All bounds below refer to these quadratic forms unless stated otherwise. A coherent sum uses its own norm.

Write $B_m$ for the positive two by two measure of reported successes on the **actual** inputs $P_0,P_1$, divided by $\eta$ in this unnormalized basis. Thus an aperture implementation gives entries $\langle KP_i,M_m KP_j\rangle$. The following test also applies directly to any positive parent on the incident span. Set $\alpha=\sqrt{1-\lambda}$, $\beta=\sqrt\lambda$, $y=(\alpha,e^{i\theta}\beta)^T$ and define
$$
 D_B=\int \operatorname{tr}[(I-yy^*)B_0(d\lambda\,d\theta)].
$$
This nonnegative defect is bounded using only marginal tests. For clarity, here is the [FT1](TRANSFER.md) estimate applied directly in the source basis. Require the two diagonal statistics $\lambda{\bf1}_{m=0}$ on $P_0$ and $(1-\lambda){\bf1}_{m=0}$ on $P_1$, and the two angular statistics $2\alpha\beta\cos\theta,2\alpha\beta\sin\theta$ summed over all m on $P_0,P_1,P_0+P_1,P_0+iP_1$, each within e of its ideal **mode** value. Also require diagonal mass outside rows $j-1,j$ at most $\ell$ on $P_j$ for $j=0,1$, and total successful diagonal mass at most 1.01 for each. The latter holds automatically for the aperture extension by contraction and the restriction error. It can also be tested directly.

The two diagonal terms of $D_B$ have ideal sum $1/3$. The subtracted cross term is the real part of the integral of $2\alpha\beta e^{i\theta}(B_0)_{01}$. Over all rows its ideal value is $1/3$ by JT1. The cosine polarization uses the real sum, and the sine polarization uses the sum with i, which extracts minus the imaginary part. Subtracting the two diagonals and dividing by two in each gives total error at most $3e$. Outside row zero split the rows into $\{-1\}$ and its complement excluding zero. On each part one diagonal has mass at most $\ell$. Positivity and Cauchy–Schwarz bound each omitted cross term by $\sqrt{1.01\ell}$. Hence
$$
 D_B\le 5e+2\sqrt{1.01\ell}.
$$
One may use $e=5\cdot10^{-11}$ and $\ell=10^{-20}$, giving $D_B<5\cdot10^{-10}$. Even $e=2\cdot10^{-7}$ and $\ell=10^{-12}$ give $D_B<4\cdot10^{-6}$. Imperfect preparation is included in these tolerances. For the reference rotor a bounded real statistic of absolute value at most one changes by at most $(2\|f\|+\|d\|)\|d\|$ when an ideal mode or sum f is replaced by $f+d$, with $\|d\|\le2\delta$. For forbidden rows on a single mode the reference leakage is at most $\delta^2$ by positivity. Thus the reference passes in expectation. No assumption of exact preparation, angular absolute continuity or knowledge of the word behind a report enters this test.

## FW3 · NO-GO · Eight additional counts exclude seven reporting words

On the same $P_0$ runs additionally test the eight energy–weight events
$$
 E_j=\{m=0,\ 3j/32\le\lambda<(3j+1)/32\},\qquad j=0,\ldots,7.
$$
Require each quadratic form to differ from $\int_{3j/32}^{(3j+1)/32}(1-\lambda)d\lambda$ by at most 0.002. Even the smallest ideal value is $21/2048$. The allowed error in **probability per incident trial** is $0.002\eta/\|P_0\|^2$. These counts add no input settings and use no joint angle–energy test.

If at most seven words can report, write $dB_0=\sum_i\tau_i\,d\nu_i$, where $\tau_i$ is the trace-one positive word matrix in the actual source basis and $\nu_i$ absorbs its trace before normalization and the reporting kernel restricted to row zero. Discard zero matrices. For $p_i=(\tau_i)_{11}$ with indices 0,1,
$$
 \operatorname{tr}[(I-yy^*)\tau_i]\ \ge\ (p_i-\lambda)^2 .
$$
Indeed, in Bloch coordinates this compares $(1-a_i\cdot n)/2$ to $(a_{iz}-n_z)^2/4$ for $|a_i|\le1$, $|n|=1$. Each $p_i$ can be at distance strictly below $1/32$ from at most one interval, since the gaps are $2/32$. At least one interval therefore has
$$
 (B_0)_{00}(E_j)\le\operatorname{tr}B_0(E_j)
 \le1024D_B<0.004096 <21/2048-0.002
$$
even at the relaxed FW2 tolerance. This contradicts the counts. Including $j=8$ as a ninth count also rules out eight reporting words, since $15/2048-0.002>0.004096$.

The bounds concern true expectations. Sample and systematic errors must fit within the stated budgets, including the rare leakage tests. FW3 needs the additional counts or equivalent control of mass in separated intervals. It does not follow here from the FW2 defect alone. BR2 has seven allowed reporting words because 000 must fail. The original task uses BR2 only for the **diluted** logical record at $v=0.133$. Neither obstruction limits that use, a separate calibration apparatus, or a procedure with a richer parent that records additional measurement settings.
