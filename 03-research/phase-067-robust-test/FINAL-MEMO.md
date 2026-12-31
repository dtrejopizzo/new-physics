# CLOSED · A phase-blind test with three fermionic modes

## Record check

[Design](DESIGN.md), [sources](bibliography/), [RPC1](../phase-060-robust-planes/FINAL-MEMO.md), [graph identities](../phase-004-global-modes/GLOBAL-THEOREM.md). This instantiates the established comparison with a new control. The oracle comparison and precision rule were added after the first enumeration.

## RDT1 — PROVED · Fixed resources

Use the design in the ordered basis e,v,w. The two hypotheses have covariances
$$
 K_\pm=\begin{pmatrix}
 1/2\pm3/10&0&\bar z\\
 0&1/2\mp3/10&z\\
 z&\bar z&1/2
 \end{pmatrix}.
$$
Write η=4/5, d=3/5. The modulus of z is 1/4. The matrix minus half the identity is traceless, has zero determinant and squared trace moment twice 43/200. Thus the three eigenvalues are 1/2 and 1/2±√(43/200), all strictly inside (0,1). Independent Bernoulli occupations in its eigenbasis define a faithful gauge-invariant quasifree preparation. This is a three-orbital ensemble of mean number 3/2, not a deterministic single electron. The midpoint covariance is invariant under conjugation exchanging e and v. Both phases have identical covariance spectra. The quasifree background defined by the midpoint covariance has the same modular eigenvalues across phases by diagonal rephasing, even though the oriented columns differ. The actual density midpoint need not be quasifree.

Use one preparation, two orthogonal counters and a binary report. In the signal plane the success is 1/2+ηd/2=0.74. For the two-phase family, the retained-mode worst-case optimum is attained by taking the less costly branch of FRC3. More explicitly, for the common fixed-reader problem the worst score cannot exceed the average signed score at the two phases. The latter is exactly the score obtained with z replaced by 1/5 since every fixed signed score is affine in the midpoint at fixed contrast. For real coupling r the two normalized branch improvements maximize
$$
 (2ηr x-λx^2)/(1+x^2),\quad λ\in\{η/2,1-η/2\}
$$
over real x≥0 by aligning phases and the two formulas of [FRC2–3](../phase-059-fixed-reader/FINAL-MEMO.md). The maximum is the larger eigenvalue of the symmetric matrix with diagonal 0,−λ and off-diagonal ηr. The smaller λ wins by pointwise dominance. The real optimizer gives identical scores on both phases, attaining the average bound. If told the phase one aligns with its complex column and uses r=1/4. Hence the exact retained-mode success ceiling is
$$
 p(r)=1/2+\frac6{25}\left[1+\frac{\sqrt{(2/5)^2+4(4r/5)^2}-2/5}{2}\right].
$$
The first comparison uses r=1/5, the oracle r=1/4. The oracle bounds any switching among retained settings independent of the unknown sign.

## RDT2 — PROVED · Released pair

Take the graph basis e+w/5, v−3w/10. Its Gram matrix has entries 1.04, 1.09 on the diagonal and −0.06 off diagonal, determinant 1.13. Diagonalize the compression of the signal difference divided by d in this plane. Its positive eigenvalue is
$$
 t=(0.05+\sqrt{0.05^2+4(1.13)})/(2(1.13))
$$
by the generalized characteristic polynomial. Count in this eigenbasis with positive direction first and guess plus exactly on 10. The raw midpoint diagonal difference in the order second minus first is (0.09−0.04)/2−2(0.3+0.2)/5=−0.175. Thus by G1 the success for either phase is
$$
 p_{trial}=1/2+(6/25)(t+0.8(0.175)/1.13).
$$
Direct squaring of positive radical bounds gives
$$
 0.75346<p(1/5)<0.75348,\quad
 0.75988<p(1/4)<0.75989,\quad
 0.76087<p_{trial}<0.76089 .
$$
This fixed setting beats even the informed retained benchmark. It is a lower bound on the free optimum. For the matched antipodal control use z and −z instead. The average fixed score equals its scalar-background value at every setting, so 0.74 is the exact optimal worst-case success by RPC1. This control changes the uncertainty set, not the one-particle eigenvalues or the per-trial resources. The same graph need not reach 0.74 on both control phases.

## RDT3 — CONDITIONAL · Rejection and validation

For each of the two test phases, sample independent trials with a randomized balanced prior and record correct decisions. The phase is known to the validation protocol and unavailable to the reader. By [M17](../phase-003-fermionic-readout/CAPTURE.md) and the union bound both empirical means have error at most √(log(4/α)/(2n)) with probability at least 1−α for n trials per phase. For example at α=0.05 and 250000 trials per phase this is below 0.003. Add separately established systematic allowances for preparation, transmission, drift, gate error and violations of the determinant law. Exclusion of the trial prediction in either cell rejects the joint model. A lower endpoint above the upper retained ceiling in both cells certifies the comparison conditional on calibration. The stated sample size resolves the nominal fixed-reader gap at the predicted means with negligible systematics, not the smaller oracle gap. No finite sample promises a particular observed outcome. This prescription does not solve the separate calibration problem of 039.

## Decision

067-1 provides a falsifiable finite realization of the robust mechanism. The covariance family is not asserted to be a stationary ordered interval compression. The [independent calculation](checks/) verifies the word probability in a second representation. Next finish the cross-phase audit.
