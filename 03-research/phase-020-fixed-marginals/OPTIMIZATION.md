# A sharp variational solution without hidden labels

## Record check

12 December 2026. Read the [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) including 019-3 and 019-12, [context](../../01-context/), [RR1–RR5](../phase-019-optimal-reconstruction/RISK.md), [JT1](../phase-012-joint-register/JOINT-TARGET.md), [fixed calibration](COUPLING.md) and [MF0](bibliography/PRIORITY.md). Searches included fixed marginals, optimal transport, conditional purification and extreme measures. The old support reduction preserves finitely many moments and cannot by itself retain these marginal measures. See [Pinelis, Theorem 1 and Corollary 11](../../00-references/fixed-marginals/1204.0249v1.pdf), [Jaśkiewicz and Nowak, Theorem 1](../../00-references/fixed-marginals/1712.07577v1.pdf) and [Askoura and Sbihi, Corollary 3](../../00-references/fixed-marginals/2201.13196v1.pdf) for comparison. The proof below reduces the countable part locally before perturbing a finite list of conditional moments. It does not assume that arbitrary countably many moments can be purified.

## ML1 · PROVED · The feasible conditional actions

Use the same seven allowed BR2 words as in RR1. Their effects are $w_i(I+p_i\cdot\sigma)$ with strictly positive $w_i$ and separate off probabilities $s_i$. Work in the four real coordinates of a Hermitian qubit effect. Write $P_i=(1,p_i)$, $Pu=\sum_i P_i u_i=(1,p(u))$ on the simplex. Define the compact set
$$
 U=\{u_i\ge0,\ \sum_i u_i=1,\ |p(u)|\le v\}.
$$
All coordinates of a per-word reporting rule are independent of the input. The success effect is fixed at $t(I+\bar p\cdot\sigma)$. Failure has mass $1-t$ and vector $p_f=-t\bar p/(1-t)$.

Let $a=(\lambda,\theta)$ and $\gamma(da)=d\lambda\,d\theta/(2\pi)$. Write $D(a)=(d(a),\mathbf d(a))$ for the exact diluted angle-weight density and $R_m(\lambda)$ for the energy-weight density, both in four coordinates. Compute them by summing or integrating the JT1 matrices with the fixed dilution. Then D is continuous, d is bounded below strictly by the central two compressed rows since A in MG1 is invertible, and
$$
 \sum_m R_m(\lambda)=\int D(\lambda,\theta)\,\frac{d\theta}{2\pi}=(t,t\bar p).
$$
Continuity and computability follow also from the Gram identity and uniform truncation in ML4 below. Set $\mu=d\,\gamma/t$ and $b(a)=\mathbf d(a)/d(a)$.

Conditional on a under the center state and a success, an action is a table of energy probabilities $\alpha_m$, and word shares $u_m\in U$ on positive rows, with
$$
 \sum_m\alpha_m=1,\qquad\sum_m\alpha_m p(u_m)=b(a).
 \tag{1}
$$
The word shares describe the conditional source of a given reported triple. There is a **single** vector $p(u_m)$ at that triple. For a measure $\Pi$ on columns and actions with column marginal $\mu$ impose
$$
 \begin{aligned}
 t\int \phi(\lambda)\alpha_m P u_m\,d\Pi
   &=\int_0^1\phi(\lambda)R_m(\lambda)\,d\lambda
      &&(m\in\mathbb Z,\ \phi\in C[0,1]),\\
 z_i&=t\int\sum_m\alpha_m u_{mi}\,d\Pi\ \le w_i,\qquad
 &\sum_i s_i z_i/w_i&\le B_{\rm off}.
 \end{aligned} \tag{2}
$$
For a graph, meaning a measurable single action at almost every a, these conditions are necessary and sufficient. Necessity follows by conditioning the words given the reported triple at the center. Conversely on word i report $(m,a)$ with measure
$$
 K_i(m,da)=\frac{t}{w_i}\alpha_m(a)u_{mi}(a)\,\mu(da).
 \tag{3}
$$
Send the remainder, vetoes and 000 to the same null. Summation gives (1)–(2) on every input. Positive center weights exclude invisible signal measures on any allowed word.

## ML2 · PROVED · Exact optimization and sparse columns

In the next optimization each action in (1) has **at most four distinct positive energy rows**. Allow arbitrary mixtures of these actions at a temporarily. For a trial state r put
$$
 L_r(p)=pp^\top/(1+p\cdot r),\qquad
 J_\Pi(r)=(1-t)L_r(p_f)+t\int\sum_m\alpha_m L_r(p(u_m))\,d\Pi .
$$
Then the answer for either declared budget is exactly
$$
 \boxed{C_{\rm joint}=\min_{\Pi\ \mathrm{satisfying}\ (1),(2),\ \Pi_a=\mu}
     \ \max_{|r|\le1}\operatorname{tr}J_\Pi(r)^{-1}.} \tag{4}
$$
A singular term has infinite loss. The matrix in (4) initially treats the action as visible. The equality to the actual experiment needs **both** steps below.

**Sparsification of any real reporting rule.** At each column keep the shares on each row fixed. First replace all indices outside $[-N,N]$ by one auxiliary row with their aggregate weight and mean shares. This retains (1). If there are more than four positive rows the vectors $P u_m$ are linearly dependent. Vary the weights in both directions to the first zero along a dependence. The original table is a convex combination of those endpoints. Iterate to obtain a lottery over actions of support at most four, with each retained row's expected weight unchanged. The finite algorithm is measurable by choosing the first independent columns and solving linear equations on each rank stratum. At finite N this preserves every retained row, all word totals and every retained Fisher contribution **in the lottery**. The omitted information is bounded in operator norm by twice the discarded center mass times $v^2/(1-v)$.

For compactness use the one-point compactification of the integers with added label $\infty$. Represent an action by four slots of weights, indices and shares, permitting zero slots and repeated $\infty$ only among positive duplicate indices. Equality of two finite indices is open there. Excluding positive duplicates at a finite index is a closed condition. The resulting incidence set with (1) is compact metric. The energy constraints for finite m are continuous, as are the loads, information and its first derivatives with respect to r, summed over slots. Weak limits of the lotteries have all of (2). Finite-row masses sum to t, so no positive mass remains at infinity. They realize the original information simultaneously for every r. The compactness argument uses ordinary weak convergence of probabilities on a compact metric space, equivalently diagonal convergence on a countable dense family of continuous functions followed by positive functional representation.

Thus a minimum in (4) exists by lower semicontinuity, is no larger than the actual optimum, and is finite by [MG1–MG4](COUPLING.md). A lottery has the RR2 concavity and risk identities because in the temporary experiment its slot and action can be regarded as observed. The known marginal and null normalize that experiment.

## ML3 · PROVED · Removing the lottery while keeping the worst risk

Fix an optimizer of (4) with unique maximizing state $r_*$ by RR2. Keep the exact loads and impose equality of the six entries of J and their first derivatives at $r_*$ in addition to (1)–(2). These are finitely many extra continuous moments. Denominators are uniformly positive. These constraints describe a compact convex set of measures. Every member has the same finite value in (4), since at $r_*$ the gradient of the inverse trace is preserved and its supporting inequality on the ball is sufficient. One can select an extreme member by successively maximizing a countable dense family of continuous functions on the preceding compact maximizing face. The nested intersection is nonempty and consists of a single measure because the functions separate measures. A convex decomposition of this measure would have both components in every face.

Disintegrate this member over a. If the conditional action law is not Dirac on a set of positive measure, there are two fixed disjoint measurable sets of actions, each with conditional probability above some $\epsilon>0$ on a common positive-measure set E of columns. Moreover on both sets **all positive slot indices have absolute value at most some fixed N**. To see this, take disjoint basic open sets about two support points, intersect each with these increasing finite-index restrictions and use countability of the basis, N and rational thresholds. Positive slots at infinity have measure zero. Column and action spaces are standard Borel, so conditional kernels and the indicated restrictions can be chosen measurably.

On E let $\Delta_a$ be the first normalized restriction minus the second. It has mass zero and absolute density at most $1/\epsilon$ relative to the original conditional. Let $f(a)$ be the finite vector of integrals against $\Delta_a$ of all the slot contributions to the extra moments, loads and the four row coordinates for each $|m|\le N$. Extend by zero outside E. If its dimension is L, split E in each positive $\lambda$ slice into $L+1$ sets of equal conditional mass using the angular cumulative distribution with density $d/t$. The cuts are measurable by inverse distribution functions and the measure has no atoms. The $L+1$ resulting integrals of f are L-vectors, so a nontrivial combination vanishes. Select a measurable null vector by minors as before, normalized to maximum absolute entry one. Let $h(a)$ equal the selected coefficient in each slice part and zero elsewhere.

Perturb the conditional law by $\pm(\epsilon/2)h(a)\Delta_a$. These are distinct probability kernels, remain within (1) and preserve all the indicated moments conditionally in $\lambda$, hence also globally. Rows outside the finite list are untouched. The two feasible measures average to the supposed extreme member, a contradiction. Thus it is a graph. Redundant slots can be ignored. Equation (3) now recovers an actual calibrated experiment without a hidden label and with at most four possible energies at almost every column. RR3 applies to this law and uniformly to competing rules varying with copy count. This proves (4).

**Scope.** The four-row conclusion is conditional on angle and weight. The overall spectrum still has infinitely many indices. It is an existence result in the ideal measurable reporting class. Resolution or regularity constraints on reporting may change the bound.

## ML4 · PROVED · Converging lower problems

Keep only rows $|m|\le n$, replacing all other slots by the symbol $\infty$ with possible multiplicity. Preserve (1) pointwise. Test the column law up to degree n in a nested enumeration of the monomials in $\lambda,\cos\theta,\sin\theta$, and the first n powers including the constant for each retained energy row in (2). Keep the loads and price constraints. In (4) use an increasing finite net of states with dense union in the ball, including zero. Denote these minima by $L_n$.

Each problem is finite dimensional. Record the finitely many integrands for tests, loads and information entries at the net points. Any attainable expectation vector of dimension d is a combination of at most $d+1$ points by affine elimination in its compact image. The pointwise column action constraints at each atom remain in force. Thus finite atomic optimization is sufficient. Mapping surplus rows to infinity at a coarser level preserves every coarser constraint and objective entry. Consequently $L_n$ increases and is bounded by (4). The compact limit of any convergent subsequence of minimizers satisfies all marginal equalities by density, with no escape to infinity. At each net point lower semicontinuity bounds the inverse trace by $\lim L_n$. The center already forces nonsingularity, so continuity gives the same bound on the entire ball. This proves $L_n\uparrow C_{\rm joint}$. ML3 recovers an exact rule from a limiting optimizer.

**Effective data.** The series for the angular matrix has trigonometric degree one with coefficients given by the Gram and the cross sum $\sum_m r_m r_{m+1}^\top$. Its omitted norm is bounded by Cauchy–Schwarz on the two tails of the square sums whose exact totals are given by the Gram. Each $r_m$ is computable by the JT2 integrals. The retained rows are affine in $\lambda$ and the column coefficients use $\sqrt{\lambda(1-\lambda)}$. Moments can be enclosed by polynomial or elementary integration. All remaining receiver coefficients are computable by the original finite pulse and certified integral formulas. In a rational implementation bound uncertain coefficients in nested closed rational intervals, treating them as variables within the intervals and sharing them across atoms. Express positive denominators, unit-circle and radical constraints algebraically, using closed uniform positive denominator bounds. Inverse-trace upper tests can equivalently use a Schur complement with an auxiliary inverse majorant. Impose trace at most 2134 on these majorants, justified by the original feasible rotor in RC3. Solve the resulting compact real polynomial decision problems to increasing accuracy. Shrinking the coefficient boxes to the original constants gives the same lower limit by the preceding compactness argument. No fast convergence rate is asserted. See [finite feasible approximations](RECOVERY.md) for the other side.

**Other output conventions.** If the weight is erased from the output and both target marginals are integrated over it, use angle alone as the column and unconditional energy masses as rows. The same finite-index argument and the perturbation without conditioning on $\lambda$ still work. If a weight is available but only separate energy and angle laws are fixed, use the angle as column and allow the slot label to include a freely randomized weight. This latter convention can act as a flag and needs separate restrictions on what is meant by a calibrated weight. Neither convention is used to obtain the numerical bounds here.
