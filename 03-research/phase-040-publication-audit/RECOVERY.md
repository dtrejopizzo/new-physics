# One binary test as a certificate for recovery

## Record check

The [archive screen](bibliography/), route register, context and project search for recovery, deficiency, all priors and spectator coupling point to [M1](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [B25](../../00-references/fermionic-readout/) and the [phase 004 review, item 4](../phase-004-global-modes/bibliography/ARXIV-REVIEW.md). The latter covers Jenčová on all priors and Swingle and Wang on Gaussian recovery. A targeted search for fermionic Gaussian recoverability and single-prior trace distance also returned the spatial-buffer problem in 2610.01860. This post-screen consequence is DERIVED. Its priority is unresolved.

## Proposition PA1 — PROVED

Use exactly M1's hypotheses and notation. In particular the two states are gauge-invariant quasifree, the covariance difference before common vacuum loss is traceless of rank two with positive eigenvalue $d$, and $0<\eta\le1$. Write $D$ for half the state norm, $B=(I-P)CP$, and $g$ for the best TV gain over $V_S$ using two orthogonal occupation counters with one individually optimal counter retained (supremum). Write $G=D(\omega_+,\omega_-)-V_S$ for the full gain after loss. Define
$$
\epsilon=\inf_R\max_{j=\pm}D(\omega_j,R(\omega_j|_S))
$$
over common state channels from the two-mode algebra to the full CAR system, dual to unital completely positive maps. Then
$$
\frac{\eta^3 d}{4}\|B\|_{HS}^2\le g\le G\le 2\epsilon,
\qquad \epsilon\le 2\eta\|B\|_1\le \sqrt{32g/(\eta d)} .
$$
Here the last trace norm is on the one-particle space. In particular zero gain in the restricted counter test implies exact recovery by one channel and preservation of all priors for this pair.

### Proof

Let $\beta=a-b_0\ge0$. Put $r_y=\|By\|$ for $y=e,v$. For either nonzero residual choose $w=By/r_y$ and $c=\langle w,Cw\rangle$. By the two rotation formulas in M1 a lower bound for the improvement divided by $\eta d$ is the largest eigenvalue $\lambda$ of
$$
\begin{pmatrix}\eta\beta&\eta r_y\\ \eta r_y&-u\end{pmatrix}
$$
minus $\eta\beta$, with $u=\eta c$ for $y=v$ and $u=1-\eta c$ for $y=e$. The maximizing vector can be taken nonnegative. The corresponding quadratic forms are respectively $\eta(ak-b)$ and $(1-\eta b_0)k-(1-\eta b)$ with $k$ the squared overlap with the rotated-out mode and $b$ the new second-mode midpoint occupation before loss. Both are bounded above by one since $0\le k,b,a,b_0\le1$. Hence
$\lambda-\eta\beta=\eta^2r_y^2/(\lambda+u)\ge\eta^2r_y^2/2$.
Taking the larger squared residual gives at least half their sum. Zero residuals need no rotation. This proves the first bound, including $\beta=0$. The full measurement set contains the counter class. The triangle inequality through the two recovered states and channel contractivity give $G\le 2\epsilon$ after taking the infimum.

For a common channel append the even spectator marginal with covariance $\eta(I-P)C(I-P)$ on the complement. On each finite extension use the ordered occupation tensor product with signal first. Slicing against the fixed spectator state is unital completely positive and consistent on nested extensions, hence extends by continuity. On our two inputs the output is quasifree by determinant factorization. Compared with the target, its covariance lacks only the two off-diagonal blocks $\eta B$ and $\eta B^*$. On a finite extension with spectator projection $Q$, the complex covariance change has trace norm $2\eta\|QB\|_1$ by singular value decomposition. The Majorana change has four times this norm by doubling and scaling as in [M20](../phase-003-fermionic-readout/bibliography/PRIORITY.md). B25 Theorem 1, mixed-state bound (9), gives density-matrix trace norm at most half the Majorana norm. Dividing by two gives $D\le 2\eta\|QB\|_1$ with this estimate alone.

Take the supremum over finite extensions along a basis. Density of the finite CAR algebras gives the full state norm. Since $B$ has rank at most two, $\|B\|_1\le\sqrt2\|B\|_{HS}$. Substitution gives the final constant. At zero gain the explicit extension is exact. Restriction and recovery then simulate each other's tests by pulling effects back through the channels, for arbitrary priors.

## Limits and failed estimate

The first draft tried a prefactor one instead of two in the append-channel bound. The Majorana doubling and scaling give two. The smaller constant is unsupported by this argument. No optimality of constants is asserted. The certificate uses the optimized gain or an upper bound on it. A failed search through finitely many rotations does not certify recovery. A single positive observed gain does lower-bound the worst-case recovery error by half that gain. The recovery concerns the two quantum modes before counting, with resources to prepare a known spectator state. It does not reconstruct arbitrary inputs or infer both sharp observables.

## Independent challenge, 2026-12-25

A separate internal mathematical reviewer checked the two rotation branches, the Majorana factor and the final constant. This computational review is distinct from external peer review. It supplied both the following refinement and the finite counterexample. The limiting family extends the example.

### Corollary PA2 — PROVED

With known midpoint and signal modes, replace $g$ in PA1 by the gain $g_*$ of one designed pair relative to the same benchmark. Choose $y$ with larger $r_y$ (either on a tie), retain the other mode, and rotate $y$ toward the normalized residual with the sign prescribed by M1 (minus for $v$, plus for $e$). If $r_y=0$ keep the original pair. Otherwise take
$$
2\theta=\operatorname{atan2}(2\eta r_y,\eta\beta+u).
$$
Indeed the Rayleigh quotient in PA1 equals
$(\eta\beta-u)/2+(\eta\beta+u)\cos(2\theta)/2+\eta r_y\sin(2\theta)$.
This angle maximizes it, including when the second argument vanishes. Thus the very first lower bound of PA1 holds for $g_*$ itself, and $g_*\le g$. The remaining argument is unchanged. This is one prescribed setting plus a known or separately estimated benchmark, not a single observation. A non-detection at arbitrary angles cannot substitute for that setting. Finite sample errors and mode misalignment require separate uncertainty bounds.

### Counterexample PA3 — PROVED

The append-channel estimate cannot have a universal coefficient below $3/2$. In the ordered basis $e,v,w$ take $\eta=1$, $C=I/2+r(|e\rangle\langle w|+|w\rangle\langle e|)$ and $\Delta=d(P_e-P_v)$, with $0<d<1$ and $0<r\le\sqrt{1-d}/2$. Both covariance contractions are admissible because the smaller determinant of the $e,w$ block across $K_\pm$ and their complements is $(1-d)/4-r^2$, and all diagonal entries lie in the unit interval. Mode $v$ factors out of each comparison with its pinched product. In the other two modes Wick's rule gives changes $-r^2$ for the empty and full sectors and $r^2 I+r\sigma_x$ for the one-particle block. Half the trace norm is $r+r^2$ while $\|B\|_1=r$. For $d=1/2,r=1/4$ this gives $5/16$ versus $1/4$. Taking $r=\sqrt{1-d}/2$ as $d$ decreases to zero gives ratio $1+r$ tending to $3/2$. Each member still has rank-two difference. This challenges only the specified extension, leaving open the best channel and the best universal coefficient for that extension.
