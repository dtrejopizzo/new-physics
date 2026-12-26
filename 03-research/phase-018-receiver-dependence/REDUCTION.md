# A finite prediction theorem for any calibrated register

## Record check

12 December 2026. Checked the [objective](../../05-meta-and-planning/05-GOAL.md), [design](DESIGN.md), [routes through 017-18](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [BG1](../phase-014-background-floor/DUAL.md), [AF1–AF3](../phase-017-asymmetric-records/FINITE.md), [AM3–AM5](../phase-017-asymmetric-records/MENU.md) and [literature review](bibliography/). Searches covered chamber decompositions, rank, finite decision lists, signed maxima and measurement simulation. Changing the physical receiver activates 017-14. The bound below uses a known representation theorem. The reduction from an operational frontier must also handle unsupported directions, ties and the realized load constraints.

## HR1 · PROVED · All necessary allocation data are finitely many integrals

**Model.** Take a known finite qubit POVM with some raw words allowed to report. Keep every trial. Assign every vetoed word to failure. Write an allowed effect as $w_i(I+p_i\cdot\sigma)$, in a fixed orthonormal Pauli frame, $w_i>0,\ |p_i|\le1$. Its probability $s_i\ge0$ on an independent source-off trial is calibrated separately. A zero on-source effect can always be sent to failure when minimizing any nonnegative off cost and is removed. Let the target at a known baseline $\tau>0$ have successful effects
$$
 \tau(I+p(y)\cdot\sigma)\,\nu(dy)
$$
with probability law $\nu$, $|p|\le v\le1$, and the complementary null. Retain this law and vary the center mass t. The supplied total successful effect fixes $\bar p=\int p\,d\nu$. The physical comparison here uses $v=0.133$ and $t\le0.8$. In general also intersect the allowed interval with $t(1+|\bar p|)\le1$. The tests are on the specified **target** at a valid baseline. They need not be executable on this parent at that baseline.

Set $x=(1,p)$, $a_i=w_i(1,p_i)$ and $A=[a_i]$. For positive t a decoder must have successful kernel densities $t k_i(y)$ relative to $\nu$, since their nonnegative w-weighted sum equals $t\nu$. Conversely, the exact conditions are
$$
 k(y)\in K(p)=\{k\ge0:Ak=x\}\ \text{a.e.},\qquad
 0\le t\int k_i\,d\nu\le1 .
$$
The unused probability of each word is its failure probability. This formulation keeps any extra labels sharing a direction. Feasibility at a point is exactly $p\in B=\operatorname{conv}\{p_i\}$ by barycentric weights $w_i k_i$. For an empty register only zero is possible. Otherwise test each facet inequality of B in its affine hull and both signs of every defining equality of that hull. The integral of the positive part of a violation vanishes precisely when it holds almost everywhere. Finitely many such binary tests decide whether any positive mass is possible. If all pass, $0\le k_i\le 1/w_i$, so every sufficiently small positive mass in the prescribed range is feasible.

**Integrated polytope.** Work in independent coordinates on the column span, of rank r. For a word-price vector c define
$$
 f_c(p)=\min_{k\in K(p)}c\cdot k
       =\max_{u:A^\top u\le c}u\cdot x .
$$
The primal is nonempty compact on B. The dual is feasible by a sufficiently negative multiple of the center coordinate, contains no line and attains its finite maximum at a vertex. Equivalently enumerate every independent r-column basis J. The candidates are $u_J=A_J^{-\top}c_J$, with linear feasibility inequalities $a_i^\top u_J\le c_i$. Thus $f_c$ on B is a maximum of finitely many affine functions, each extendible to ambient coordinates. Degeneracy creates no exceptions.

For completeness take the finite central hyperplane arrangement of **all** the nontrivial dual slacks in c and include the coordinate planes in price space to make its cones pointed. On the interior of any full-dimensional cone take one representative price. For every p choose the first basis with both primal and dual feasibility at that price. Such a basis exists even at a boundary p. At any optimal dual vertex the objective x is a nonnegative combination of tight columns, by separation or the feasible-direction test. Eliminate dependent columns in that combination, then extend to a basis among the tight columns, using zero coefficients as needed. The resulting primal vector is a measurable selection by the finite linear tests. Its dual basis stays feasible on the whole closed cone. Its primal solution depends only on p and the chosen basis, hence minimizes every price there. Consequently $f_c(p)$ is linear in c on that cone, with the same selection valid throughout.

Take the extreme rays of those cones, with orientation and one representative per ray, forming a finite set R. Then the set of unscaled integrated loads is exactly
$$
 Z_\nu=\{z:c\cdot z\ge\int f_c\,d\nu\quad\text{for every }c\in R\}.
 \tag{1}
$$
Indeed the convex hull of the finitely many mean selections just constructed is achievable by constant mixing. It realizes all the minima in every direction by cone linearity. Conversely every vector satisfying (1) satisfies all directional inequalities by conic combination and so lies in this compact hull by separation. This proof does not need full-dimensional fibers, general position, continuous densities or a rank-four assumption.

## HR2 · PROVED · Prediction and what counts as a test

At positive t the achievable word loads are $tZ_\nu\cap[0,1]^m$ where m counts the retained words. At zero take the zero vector. Equivalently scale the right side of (1) by t and intersect with the cube. At zero these inequalities force the zero vector since the cones cover price space. Maximizing t or minimizing the linear off cost $s\cdot z_{\rm scaled}$ at given t is a finite linear program. This determines the closed interval of feasible yields and a convex piecewise affine lower price, including its breakpoints. The target law and the constructive selection argument additionally supply an optimal stochastic kernel. The finite data alone give the integrated choices, generally not the labeled kernels.

To read an integral of $F(p)=\max_i(d_i+b_i\cdot p)$ use $q_i=D+d_i>|b_i|$ with D sufficiently large, $Q=\sum_i q_i$, priors $q_i/Q$ and physical input states with Bloch vectors $b_i/q_i$. This gives an ordinary one-use minimum-error decision on the target. The correct probability S satisfies
$$
 Q S=\tau(D+\textstyle\int F\,d\nu)
       +\max_i\{(1-\tau)q_i-\tau b_i\cdot\bar p\}.
 \tag{2}
$$
The last term optimizes the observed failure, and is fixed by the supplied total effect. This follows by taking the largest prior-weighted density on each successful label and on the null separately. Conversely every such success is an integral of a maximum of affine forms plus the known null term. A one-form integral follows from the mean. The facet tests above use two forms. Mixtures of test scores in the prediction may have signed coefficients. The experiments themselves use positive normalized states and priors.

## HR3 · PROVED · Four hypotheses always suffice on the ball

**CITED RL0.** [Koutschan, Moser, Ponomarchuk and Schicho, v1, p. 5, Theorem 2.4](../../00-references/receiver-dependence/2305.16933v1.pdf) prove an affine maximum representation in dimension d with at most $d+1$ arguments per term. Their [Theorem 5.4, p. 13](../../00-references/receiver-dependence/2305.16933v1.pdf) gives the sharp unrestricted example. We give the short reduction for the maxima needed here and prove a *physical* lower bound separately in [FOUR](FOUR.md).

In $d=r-1$ affine coordinates on B consider a maximum of more than $d+1$ affine functions. The slopes are affinely dependent. Split the dependence by sign and normalize to equal convex averages of slopes. On the two disjoint nonempty index sets this gives affine averages differing by a constant. Call the lower-average set I and retain all other functions J, including the higher-average set. At every point $\min_{i\in I}L_i\le\max_{j\in J}L_j$. Hence
$$
 \sum_{S\subseteq I}(-1)^{|S|}\max_{j\in J\cup S} L_j=0 .
$$
At that point simply pair subsets by toggling a minimizing index of I. Solving for the full maximum reduces its term count strictly in each summand. Iterate and extend the resulting affine functions off the hull. Equations (1) and (2) now use at most $\max(2,r)\le4$ hypotheses per test, including the support checks. The list is finite, fixed by the parent, with no uniform sample-size guarantee. For the sphere a different argument in [SPHERE](SPHERE.md) lowers four to three. The distinction is the support of the successful normalized effects. It is independent of whether the unknown logical **input** is pure.
