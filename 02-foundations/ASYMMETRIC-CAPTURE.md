# Changing the capture frame beats optimized balanced alignment

## Record check

13 December 2026. [Design and post-inspection choices](../03-research/phase-039-training-cost/DESIGN.md#five-slot-optimization-at-94), [pilot](../03-research/phase-039-training-cost/experiments/CAPTURE-PILOT.md), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-373](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-372 on the achievable side. Keep the [GNG](DISTRIBUTED.md) signal, initial transmission .8, independent additional survival q=.999, uniform partial dephasing, fair signs and delayed requests, one particle, one common blank and no advance record. Success is $1/2+qR/115$. The threshold for beating early readout is $T=32/q$. The pilot selected coordinates. The inequalities below use no optimizer output as evidence.

## GNN2 · PROVED · Exact reduction for an aligned family

Use the [GNE3](OFFSET-OPTIMUM.md) orthogonal inputs $u=|1,0\rangle,k=|1,1\rangle,t=|2,0\rangle,w=|3,0\rangle$. Keep both fourth-path modes. For $0\le r\le1$ and any phase define
$$
 f=r k+e^{i\phi}\sqrt{1-r^2}\,t,\qquad x,y=(u\pm f)/\sqrt2 .
$$
Allow **every** fourth-path ray a and use physical slots $(x+a)/\sqrt2,(x-a)/\sqrt2,a^\perp,y,w$. Relative phases in the balanced splitter are included in a. All final binary effects are allowed. This retains GNG's placement of the symmetric ray x. Independent rotations of x,y are outside the family.

Use the fourth-path coordinates $4\sigma Z+3X$ for H,J respectively ($\sigma=+1,-1$). Write $C=\langle Z\rangle_a,S=\langle X\rangle_a$ so $C^2+S^2\le1$ and $u_\sigma=4\sigma C+3S$. Let $c=\sqrt{45},K=c+1,r_*=2/K,U=25+c+4/K,e=(1-V)/4$ and
$$
 d_+=(7+c-Kr^2+4r)/2,\quad d_-=-4r,\quad
 b_\sigma=e(d_\sigma-u_\sigma),\quad
 m_\sigma=\sqrt{V^2(25-u_\sigma^2)+(u_\sigma+b_\sigma)^2}.
$$
Near the crossing the optimal score at fixed settings is
$$
 R=U-10-K(r-r_*)^2+\sum_{\sigma=\pm1}(m_\sigma-\sigma b_\sigma). \tag{1}
$$

**Scope and proof.** A strict win requires $.08<r<.44$ by the ideal GNE3 bound and data processing. Take $.94\le V\le .945$ and this r interval. Both compressed traces are positive (H trace $11+c-Kr^2$, J trace four) and unchanged by the channel. Thus the same positive conventions are optimal by the difference of positive and negative spectral sums.

In logical coordinates the fully dephased branch replaces the diagonals of x and a by their mean and erases the x,y and $a,a^\perp$ off-diagonals. No cross-block term survives because the initial x,a coherence vanishes. The mixed classical block has x diagonal $d_\sigma-2b_\sigma$, unchanged y diagonal and off-diagonal multiplied by V. The qubit has scalar $b_\sigma$, axial component $u_\sigma+b_\sigma$ and transverse part multiplied by V, giving positive trace $b_\sigma+m_\sigma$. Indeed $|b_\sigma|\le .225$ and $m_\sigma\ge5V-|b_\sigma|$. The classical H pair stays positive definite. Its initial smallest eigenvalue exceeds 1.6 by the GNE3 matrix row bounds in u,f. Shrinking the off-diagonal in x,y preserves that lower bound before the diagonal correction of at most .45. J is diagonal there with positive y entry and strictly negative corrected x entry since $4r>.32$ and $2|b_-|\le.03(1.76+5)$. Add the w contribution eight and simplify. The phase drops out by the absence of input cross-path coherence.

## GNN3 · PROVED · Family threshold to eight decimals

At $V=.94415987$ use $m\le(m^2+t^2)/(2t)$ with $t_+=4.96254688,t_-=4.84504335$. The resulting upper bound in (1) is $B(r)+l(r)^T z+z^T M z$ with $z=(C,S)^T$, obtained directly by expansion. M is constant because the quadratic contribution is
$$
 \sum_\sigma \frac{(1-e)^2-V^2}{2t_\sigma}(4\sigma C+3S)^2 .
$$
For $\mu=.36528531$ the matrix $D=\mu I-M$ is positive definite. Completing the square gives the disk upper bound
$$ B(r)+\mu+\tfrac14 l(r)^TD^{-1}l(r). $$
Its difference below T is a polynomial of degree at most four. The GNN block of [verify.py](../05-meta-and-planning/verify.py) verifies both positive minors and strict positivity of this difference on the full unit interval by rational enclosures and recursive Bernstein subdivision as in GNK. Extending the polynomial test outside the active r range does not extend the eigenvalue formula there.

At $V=.94415988$, $r=.25855113,S=.10526798,C=\sqrt{1-S^2}$, direct interval evaluation gives $R>T$. Higher visibility can simulate lower visibility in the decoder. Thus the aligned family's critical visibility lies in **[.94415987,.94415988)**. In particular no member can win at .94, including every complex tilt and optimal delayed reader in this family.

## GNN4 · PROVED · A strict separation by changing the frame

Keep the same slot construction but set x to the normalized first vector below and y to the normalized orthogonal residual of the second against x. Coordinates are in u,k,t order:
$$
 (48731931,13115721,49529554),\qquad
 (72459105,-18008971,-66523342).
$$
Use normalized $(70616047,3657033)$ for a in the fourth-path Z basis. These integer seeds define exact real orthonormal modes. The unequal u amplitudes are incompatible with the aligned prescription. All resource counts are unchanged.

For each contrast A use $d=\langle x,Ax\rangle$, $y_0=\langle y,Ay\rangle$ and replace the scalar $d_\sigma$ above by d. The classical pair is now
$$
 \begin{pmatrix}d-2b_\sigma&V\langle x,Ay\rangle\\
 V\langle y,Ax\rangle&y_0\end{pmatrix}.
$$
The verifier sums its positive trace, the qubit positive trace and the w contribution, checking the classical H minors and negative J determinant. The reader is the positive spectral projection for the disclosed question with negative blank reply. At **V=.944115** this yields
$$
 32.03203500<R<32.03203502,\qquad T=32.032032032\ldots .
$$
This is a strict win where GNN3 excludes the entire aligned family. The success margin over early readout is only about $2.6\times10^{-8}$ in probability. The same fixed frame falls short at .94. The broader real search [GNN1](../03-research/phase-039-training-cost/experiments/CAPTURE-PILOT.md) also missed .94. Neither observation excludes a different passive encoder.

## GNN5 · CONDITIONAL · Scope of the improvement

Together with [GNM3](SHARED-CAPTURE.md) the unrestricted critical visibility is in **[.9303,.944115)**. At calibrated exponential visibility and constant .999 survival, a wait of $.05750 T_2$ suffices and $.07225T_2$ or more fails. With hypothetical 1 ns coherence this means 57.50 ps and 72.25 ps respectively. A 70 ps hold remains undecided. These statements concern expectation after capture. The tiny separation is unvalidated and could be erased by encoder loss or calibration error. No independent priority claim.
