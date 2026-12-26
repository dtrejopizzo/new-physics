# CLOSED · Two rotations, one decision

## Record check

The [design](DESIGN.md) changes the resource from [TVB2](../phase-049-transfer-bound/FINAL-MEMO.md) by granting charge-dependent processing. An independent internal mathematical review verified TVB1–3 and the 043–044 numerical examples and supplied the fixed corner argument and four-mode challenge. The common-spectator sum rule is derived below.

## CT1 — PROVED · An operator identity

Use three orthogonal fermion modes e,v,w. Let $E=n_e(1-n_v)$, $E_e=n_{e'}(1-n_v)$, $E_v=n_e(1-n_{v'})$ where $e'$ is unit in the e,w plane and $v'$ unit in the v,w plane. They need not be orthogonal to each other. On the three-mode algebra let $P_k$ be total-number projections. Then
$$
 F=E_e+E_v-E=P_1 E_e+P_2 E_v
$$
is a projection. Indeed all three tests vanish on zero and three particles. On one particle $E_v=E$ since the e line is fixed. On two particles $E_e=E$ since both e,w modes must be filled when v is empty. The summands on the right are orthogonal projections. This argument is independent of preparation and extends by inclusion to a larger CAR algebra.

For equal priors write $p(G)=(1+D(G))/2$ for the fixed test with G guessing plus. Hence
$$
 p(F)-p(E)=[p(E_e)-p(E)]+[p(E_v)-p(E)] .
$$
The equality uses identical input states and common loss before the readout. It can be tested on four randomized arms with fresh copies and no postselection. A charge-controlled rotation followed by number readout realizes F ideally. A single passive three-mode basis followed by a word decision cannot in general do this. The selected one-particle line must be a basis vector, and the selected two-particle plane must have its hole line along a basis vector. These lines are $e'$ and $v'$, so they must coincide or be orthogonal. Both alternatives are sufficient by completing a basis. Generic nontrivial rotations with both spectator components nonzero and both signal components nonzero violate the requirement. This does not exclude a different basis attaining the same score on a particular state pair.

## CT2 — PROVED · Sharp conditional family and exact corner

Use the [M1 conventions](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md) with $\beta=a-b_0\ge0$, $c=\langle w,Cw\rangle$, $r_y=|\langle w,Cy\rangle|$, $u_v=\eta c$, $u_e=1-\eta c$. The best fixed-decoder TV score in the CT1 family is
$$
 V_S+\frac{\eta d}{2}\sum_{y=e,v}
 \left[\sqrt{(\eta\beta+u_y)^2+4\eta^2r_y^2}-(\eta\beta+u_y)\right].
$$
Indeed for each single rotation choose the phase of w separately in its charge sector. Subtracting the 11 determinant from the first count as in M1 gives the signed score change divided by $\eta d$ equal to
$2\eta r_y\sin t\cos t-(\eta\beta+u_y)\sin^2t$ at the best phase. Its largest value is the top eigenvalue with diagonal zero and $-(\eta\beta+u_y)$ and cross entry $\eta r_y$. CT1 allows both maxima simultaneously. For zero coupling retain the original line. No unrestricted optimum is asserted.

For the corner of E within these three modes, order occupations as e,v,w. Its rows 100 and 101 couple only to columns 010,001 and 011,110 respectively by charge. The e to v transfer conditioned on the w count has zero difference since the Wick minor uses only the unchanged entries joining e,v,w and the w diagonal. Its complement vanishes by the same unconditioned equality. Thus only 100 to 001 and 101 to 110 remain, in distinct rows and columns. Their absolute values sum to the trace norm, exactly $\eta^2 d(r_e+r_v)$ by PW3. This attains the corner supremum by independent phases. It need not saturate the variance disk.

## CT3 — PROVED · Counterexample in four modes

Take unit efficiency and midpoint $C=I/2+r(|e\rangle\langle w|+|v\rangle\langle z|+\mathrm{adjoints})$ on four orthogonal modes. Put $r=1/4,d=1/2$ and difference $d(P_e-P_v)$. The two covariance blocks and their complements have diagonal entries in the unit interval and determinants at least $1/16$. The states are even products across (e,w) and (v,z). In each pair the one-particle midpoint off-diagonal is r. Subtracting determinants shows the pair density difference is diagonal of magnitude $d/2$ on every word, with signs determined by signal occupation and the pair label.

Subtract the products as first difference times second midpoint plus first midpoint times second difference. On the E rows the e transfer is available when w is empty, the v transfer when z is occupied. Each has magnitude $dr/2$. Initial signal occupations distinguish the two transfers and the spectator occupations then fix the row, so different rows share no column. The singular values are the row lengths $dr/2$ times $0,1,1,\sqrt2$. Thus the full corner norm is $dr(1+1/\sqrt2)$, strictly larger than the best one-spectator value $\sqrt2 dr$ from TVB2. This refutes single-spectator exhaustion of the full corner, not the lower bound.

## CT4 — CONDITIONAL · Calibration target

For a three-mode test set $C_{jj}=1/2$, $C_{ew}=C_{vw}=1/8$ real with adjoints, other off-diagonals zero, $d=1/2$, $\eta=1$. Both hypotheses and complements are positive by strict diagonal dominance. These are ideal gauge-invariant quasifree preparations, obtainable mathematically by independently occupying eigenmodes with their covariance eigenvalues. They are not the continuum input of Paper 01. CT2 gives $p(E)=3/4$, $p(E_e)=p(E_v)=3/4+(\sqrt5-2)/32$ and $p(F)=3/4+(\sqrt5-2)/16$. The latter two expressions follow from $\sqrt{1/4+4/64}=\sqrt5/4$. All arms can use the same charge-control apparatus, with unused branches left idle. Calibrate loss, mode preparation, charge resolution and sign labels independently. The sum-rule residual $p(F)-p(E_e)-p(E_v)+p(E)$ must vanish. A discrepancy challenges the calibrated effects or common preparation, not quantum mechanics in general.

## Decision

Routes 050-1 and 050-2 establish the sum rule and delimit its coverage. The disk in TVB1 is an immediate consequence of anticommutation and the dual norm. The finite Clifford expectation ball in [Wehner and Winter](bibliography/) is a direct geometric precedent. No independent novelty claim for that disk. Priority for the operational synthesis is undecided.
