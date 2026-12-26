# A sharp qubit bound for decision, inversion and survival

## Record check

Read [the design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [effect equivalence](EQUIVALENCE.md), [direct electronic test](INDEPENDENT.md), [disturbance review](bibliography/DISTURBANCE-REVIEW.md) and [further screening](bibliography/MOMENTS-REVIEW.md). The scalar fidelity envelope, Fisher trace bound, qubit joint measurements and symmetric tetrahedral designs have direct precedents. The extra problem is to impose a **matrix lower bound** and a specified binary contrast together, count the outcomes and exhibit the attaining instruments. This is an unrestricted qubit comparison. Only the separate [C-plane test](COINCIDENCES.md) includes the physical capture budget.

## ID10 · PROVED · The fixed-effect ceiling and a failure of prediction

Fix a finite record and a qubit returned in the preparation basis, with any specified conditional recovery already included. Use $E_i=w_i(I+v_i\cdot\sigma)$ with $w_i>0$, $\sum w_i=1$, $\sum w_i v_i=0$, $|v_i|\le1$. The logical channel has Kraus operators $K_{ij}$ with $\sum_j K_{ij}^*K_{ij}=E_i$. Its entanglement fidelity at the centre is overlap with a maximally entangled state after applying the unselective channel to one half. Consequently
$$
 F_e=\tfrac14\sum_{ij}|\operatorname{tr}K_{ij}|^2
 \le\tfrac14\sum_i(\operatorname{tr}\sqrt{E_i})^2
 =\tfrac12(1+W),\qquad W=\sum_i w_i\sqrt{1-|v_i|^2}.
$$
In an eigenbasis of each $E_i$, the two vectors of diagonal entries over j have norms bounded by the square roots of the two eigenvalues. The triangle inequality gives the bound. Equality requires all nonzero columns to have no off-diagonal entries in this basis and the two diagonal vectors, when both nonzero, to be positively proportional. Equivalently each $K_{ij}$ is a scalar multiple of $\sqrt{E_i}$ with the squared moduli summing to one for each i. The square-root instrument attains it. For the average input-output overlap on the six Pauli eigenstates, expand $K=aI+b\cdot\sigma$ with complex coefficients. Its contribution is $|a|^2+|b|^2/3$ by the second moment of the six directions. Trace preservation gives total $\sum(|a|^2+|b|^2)=1$ and $\sum|a|^2=F_e$. Hence $F_6=(1+2F_e)/3$.

**CITED ID10a.** The ceiling is explicitly [Barnum, preprint v1, Appendix A, Theorem 12](https://arxiv.org/pdf/quant-ph/0205155v1#page=23). The six-state average is in [Bowdrey et al., preprint v1, (11)](https://arxiv.org/pdf/quant-ph/0103090v1#page=2). See [review](bibliography/DISTURBANCE-REVIEW.md) for the Banaszek radial bound and Sagawa–Ueda central metric.

**NO-GO ID10b.** The actual $F_e$ cannot be inferred from the entire classical experiment. Even at fixed control cost, apply after each square-root operation a qubit pulse $-i\,n_i\cdot\sigma$, with equal duration and the same constant Hamiltonian norm $\pi\hbar/(2t)$, assuming free axis choice for the same cost. If the axis is perpendicular to $v_i$, every trace is zero. Parallel axes give $F_e=(1-W)/2$ by taking the difference of the two square-root eigenvalues. For zero vectors use any axis. These fidelities differ for any informative measurement. Both implementations have exactly the original effects and use one pulse per word. Partial rotations about perpendicular axes realize the interval from zero to the ceiling when pulse angle is free. A device that never returns a logical qubit requires a separate output convention.

## ID11 · PROVED · Full matrix target with one binary decision

Choose a unit direction y, a required contrast $0\le d\le1$ (success at least $(1+d)/2$ on its antipodes) and a positive semidefinite real $3\times3$ target J for the entire central Fisher matrix. All refer to a single fixed one-copy POVM. The inverse problem concerns the same setting on independent copies. Define
$$
 A=J+(d^2-y^TJy)_+ yy^T,\qquad r^2=\operatorname{tr}A .
$$
There exists a qubit instrument satisfying both requirements exactly in the sense of lower bounds if and only if $r^2\le1$. Its best entanglement fidelity is
$$
 \boxed{F_e^\star=\frac{1+\sqrt{1-r^2}}2.} \tag{4}
$$
**At most four outcomes suffice**, even when y is oblique to all principal axes of J. Four are necessary at full rank.

**Necessity.** Regard v as a random vector with weights w. Its mean is zero. From ID9, $F=\mathbb E vv^T\succeq J$ and $d\le\mathbb E|y^Tv|$. Cauchy–Schwarz gives $y^TFy\ge d^2$. Since $F-J$ is positive, its trace is at least its expectation along y and at least zero. Thus
$$
 1\ge\operatorname{tr}F\ge r^2,\quad
 W\le\sqrt{1-\operatorname{tr}F}\le\sqrt{1-r^2}
$$
by Jensen. The rank of F with k positive weights is at most $k-1$ by the mean condition.

**Construction.** Seek $\mathbb E vv^T=A$ with constant $|v|=r$ and $|y^Tv|=b=\sqrt{y^TAy}$. Use coordinates $(y,y^\perp)$ and write
$$
 A=\begin{pmatrix}b^2&c^T\\c&D\end{pmatrix}.
$$
Set $m=c/b$ for positive b. At zero b positivity forces $c=0$, so use $m=0$. The Schur complement $C=D-mm^T$ is positive by minimizing the block quadratic form over the first coordinate when $b>0$. Put $q=\operatorname{tr}C$ and $R^2=\operatorname{tr}D$. If $q=0$, take the two antipodes $\pm(b,m)$ with equal weights, merging duplicates. Otherwise $\|m\|<R$. Diagonalize $C=\lambda_1 e_1e_1^T+\lambda_2 e_2e_2^T$ in the transverse plane and form the unit directions
$$
 h_\pm=(\sqrt{\lambda_1}e_1\pm\sqrt{\lambda_2}e_2)/\sqrt q.
$$
For either h the chord $m+th$ of the radius R circle has roots
$t_\pm=-m^Th\pm\sqrt{(m^Th)^2+q}$ of opposite signs. Give its positive endpoint probability $-t_-/(t_+-t_-)$ and its negative endpoint the complement. The resulting z has mean m and covariance $qhh^T$ since $\mathbb E t^2=-t_-t_+=q$. With probability one half take $v=(b,z)$ on the first chord. With the remaining half take $v=-(b,z)$ on the second. The mean vanishes, the axial cross moment is $bm=c$, and the transverse second moment is
$$
 mm^T+\tfrac q2(h_+h_+^T+h_-h_-^T)=D.
$$
Each vector has squared length $b^2+R^2=r^2\le1$ and absolute axial projection b. Thus these weights define a POVM and its square-root instrument realizes (4). A binary decision groups by the sign of the projection. The internal chord choice is encoded by the effects themselves. One can implement the instrument abstractly by the isometry $\psi\mapsto\sum_i |i\rangle\sqrt{E_i}\psi$, extended to a unitary on the input and a four-level blank register by completing orthonormal bases.

**Equality conditions.** At the ceiling ID10 must saturate, the radius is constant by strict concavity, and $\operatorname{tr}F=r^2$. If the positive part vanishes this forces $F=J$. Otherwise $F-J$ has zero trace on $y^\perp$, so positivity forces $F=A$ and the absolute axial projection must be constant by equality in Cauchy–Schwarz. At $d^2=y^TJy$ it is constant as well. With slack in the binary requirement the absolute projection need only meet its stated mean floor. These conditions are also sufficient. The result does not require the achieved contrast to equal an inactive floor.

## ID12 · PROVED · Isotropy, loss and strict controls

For $J=\lambda I$ the criterion becomes
$$
 2\lambda+\max(\lambda,d^2)\le1 .
$$
Equivalently the largest least eigenvalue at contrast floor d is $\min(1/3,(1-d^2)/2)$. A direct design in coordinates with the second axis y uses the four equally weighted vectors $(s\sqrt\lambda,t\max(d,\sqrt\lambda),st\sqrt\lambda)$, $s,t=\pm1$. Their mean vanishes, cross terms cancel and the constraints and fidelity bound coincide. At $d=0,\lambda=1/3$ this is the pure tetrahedral measurement. At $\lambda=0$ a binary observation suffices, and $d=1$ forbids positive weakest information. The bound is invariant under jointly rotating the test, target and detector.

For a state-independent coin of success probability $\eta>0$ **before** measurement, recording failure and returning the unchanged qubit on that branch, apply (4) to $J/\eta,d/\eta$. Reject $d>\eta$. Then the best overall fidelity is $1-\eta+\eta F_e^\star(J/\eta,d/\eta)$. This follows by scaling probability differences and central Fisher terms by $\eta$ and using affinity of entanglement fidelity in the channel. A fifth flag is allowed. If the failed qubit is destroyed and replaced by a fixed normalized state, its entanglement fidelity is $1/4$ by direct overlap with the product of that state and $I/2$. At $\eta=0$ no positive information is achievable. The empty-capture word of the electronic experiment has a nonconstant probability and cannot be treated as this coin.

## ID13 · PROVED · Oblique example and an independent test

Take axis y, coordinates x,y,z and the following four responses. These are normalized Bloch vectors of effects, not expected output states.

| Weight | x | y | z |
|---:|---:|---:|---:|
| 2/5 | 1/2 | 1/2 | 0 |
| 1/10 | -1/2 | 1/2 | 0 |
| 1/4 | -3/10 | -1/2 | 2/5 |
| 1/4 | -3/10 | -1/2 | -2/5 |

Let $J_{xx}=17/100,\ J_{yy}=16/100,\ J_{zz}=8/100,\ J_{xy}=J_{yx}=15/100$, with other entries zero. The leading two-dimensional determinant is $47/10000>0$. For $d=1/2$, direct summation gives $F=J+(9/100)yy^T$ and all squared lengths equal $1/2$. Thus the optimum is $(1+1/\sqrt2)/2$ at sign success $3/4$, with $F_6=(2+1/\sqrt2)/3$. The [exact arithmetic check](checks/moments.py) also tests the ID7 obstruction. This example tests the case where y is not a principal axis of J.

**CONDITIONAL ID13a.** To test this larger instrument class on a logical electron qubit, provide a separate coherent four-label path register, a calibrated unitary on the eight single-particle modes of rail times path and a way to retain the rail qubit through label readout. Verify the four central weights and signed gradients with the six input antipodes, then measure the unconditional same-axis survival probabilities on a fresh blinded set. For destructive final readout of both coordinates the latter statistics can instead be obtained by measuring path and the chosen rail basis at the end. That version tests the channel **before** path detection, without demonstrating a reusable output. Unobserved flags, charge leakage, inadequate phase references and label backaction change the channel. A measured lower confidence bound above (4), given certified lower bounds on F and contrast in the same preparation frame, would force a check of preparation, resources, postselection and the channel model. Failure to reach the ceiling could indicate a nonideal update. Neither this isometry nor the detector of phase 005 supplies an experimentally verified reusable electron qubit.
