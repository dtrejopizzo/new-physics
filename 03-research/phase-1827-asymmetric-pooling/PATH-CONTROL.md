# Physical prefix scores from finite deletion ratios

## Record check

[Design](DESIGN.md), routes 257–258, [IW](FEEDBACK-PAIRS.md), [IT](LOCAL-SCORE.md), [II–IJ](CAUSAL-DRAIN.md), [HH](SWITCHED-COUNTS.md), [screen](bibliography/). Reopen IW with a finite recursion instead of Taylor continuation. The row and effect budgets were chosen after analysis. Priority OPEN.

Use the undrained sharp field and finite adaptive trees of local even POVMs, with settings fixed by the path. For each prefix and each operating point in the HH disk use the independent-slot probabilities p_i for the actual effects on that path. Ignore identically null outcomes. Independent local source registers and a parity-invariant apparatus induce effects E_i on finitely many orthonormal field modes including local vacuum extensions. Write R_i=||E_i||/p_i≥1. Here the norm is taken after the local source has been averaged, with earlier settings fixed. Let B_ij be the incident cross covariance of those modes. These quantities describe the instrument, not estimates inferred from the data.

## AP1827IX · PROVED · A sufficient criterion at full coupling

On a prefix ending at j put

    w_ik=4 sqrt(R_i R_k) ||B_ik||₁   (i≠k),   w_ii=0,
    d=max_i Σ_k w_ik,   q=d/(1−z).

Suppose 0<z<1, q<1 and

    q²/(1−q) ≤ z,
    (5+m) q²(2−q)/(1−q)² ≤ m(1−z).

Then in every unit direction |Σ_{i<j} D_ij|≤m for the actual field on this path. No expansion of a reciprocal likelihood around zero coupling is required.

### Connected weights

For a subset V of the prefix let Z(V) be its joint outcome probability divided by ∏_{i in V} p_i, holding the original path settings fixed even if earlier slots are removed. Expand the quasifree expectation in off-diagonal covariance blocks as a finite polynomial, one variable per unordered edge. Every nonzero multigraph has even degrees by slot parity. Its coefficient factors over connected components by setting all other edges to zero and using even effects. Hence Z is the sum over disjoint collections of connected vertex sets S of size at least two, of products of their weights u(S), summed over connected graphs on exactly S. Empty collection has weight one.

For clarity, a mixed derivative in Hermitian directions L_1,...,L_k of a quasifree density at the product covariance has trace norm at most ∏ 2||L_l||₁. For a unit rank-one direction the derivative is the occupied-minus-empty state on that mode times the compressed density on the orthogonal complement, by the Wick cofactor argument in ID of [shared sea](SHARED-SEA.md). This identity is polynomial, so further derivatives compress their directions, without requiring positivity beyond the base point. Induct and spectrally decompose each direction. An edge direction has trace norm 2||B_ik||₁. Taking expectations and dividing by local probabilities therefore costs at most ∏ R_i over active vertices times ∏ 4||B_ik||₁ over edges, divided by edge multiplicity factorials. Every active vertex has degree at least two, so the product of w bounds the coefficient.

Vary all earlier source coordinates in the chosen direction, keeping j fixed. The independent local label representation in IS gives −(5/2)E_i ≤ E_i' ≤ (5/2)E_i and |p_i'|≤(5/2)p_i. Thus differentiating normalized effects would cost 5 per vertex. We use this normalized bound below.

Let a(S) be the sum of the product bounds ignoring factorials. Every connected even multigraph containing v admits a closed Euler walk from v, obtained by splicing unused cycles. Distinct multigraphs give distinct walks after selecting one each. Thus for length k the total bound at v is at most (w^k)_vv≤d^k and |S|≤k. We have |u|≤a and |u'|≤5|S|a.

### Deleting one vertex

Set F_v(V)=Z(V)/Z(V minus v). Partitioning collections by the component of v gives

    F_v(V)=1+Σ_{S containing v} u(S) Z(V minus S)/Z(V minus v).

The ratio in each summand is a product of |S|−1 inverse deletion factors on smaller sets. Induct from singletons. If |F−1|≤z on smaller sets, the sum in absolute value is at most Σ_{k≥2}q^k≤z. If also |∂ log F|≤m there, the derivative of the sum is bounded by (5+m)Σ_{k≥2} k q^k. Division by 1−z proves the derivative induction with the stated sufficient condition

    (5+m) q²(2−q)/(1−q)² ≤ m(1−z).

For v=j the omitted p_j factor in the actual conditional likelihood has zero earlier derivative, proving the score bound. The argument applies to arbitrarily small prefix probabilities satisfying the ratio test.

On failing paths one can always use |Σ_{i<j} D_ij|≤5(j−1) by taking the difference of two posterior means of bounded past labels. Thus for exceptional prefix probabilities ε_j, a directional mean-square budget is m²+(25/n)Σ(j−1)² ε_j. No exceptional probability may be set to zero without a uniform check.

## AP1827IY · CONDITIONAL · Short spacing for a restricted independent class

Use P=12 and n=50000. Allow arbitrary independent local rail planes of total rank at most five, classical adaptation and arbitrary within-pair even POVMs subject to two explicit conditions. The squared norm of the map from incident bath to the retained rows before mandatory attenuation is ≤10⁻⁷, and R_i is uniformly bounded as certified below. The first condition holds for all combinations of II's matched rows by CSC1. It does not hold for arbitrary temporal rows.

Indeed if the pre-loss bath map is L, the environmental rows after loss have Gram matrix .8 LL*+.2 I from the independent vacuum. Normalize by its inverse square root, whose norm is at most √5. The inter-slot incident kernel has operator norm ≤1/[6·11|i−k|] by the unit-window size and the sharp kernel on each parallel rail. Thus ||B_ik||₁≤5·4·10⁻⁷/[66|i−k|]. The factor five bounds the rank. The harmonic sum on either side is ≤17 by dyadic grouping.

For a concrete nonempty family, mix any within-pair measurement with an unflagged replacement distribution proportional to the trace of its effects on the retained Fock space. With replacement probability ρ the probability of an effect is at least ρ times its trace divided by dimension. Its pulled-back norm is at most the original trace, so R_i≤32/ρ. This is one sufficient way to meet the ratio requirement. It is an extra restriction on the comparison, not a modification to IJ or a universal assumption.

For the certificate use the following sharpened IX test. If w_ik≤c/|i−k|, use d=34c as an upper bound. Closed walks obey (w^k)_vv≤||w e_v||² d^(k−2)≤4c² d^(k−2) by symmetry, the row sum bound and Σ l⁻²≤2 over positive integers. Thus multiply both left sides of IX by 4/34², keeping q<1. This refinement was chosen after the initial row-sum test.

Use R_i≤40000 (for example ρ=.0008), z=.01 and m=.002. The sufficient test fails at the envelope 60000. For each coordinate the late score is bounded by m, while the current trace obeys IT. By the triangle inequality in the prior-weighted square norm and HH, normalized total information including prior is at most A+2√A√2 m+2m², A=4·2546/10125. The prior is orthogonal to the current martingale differences. Thus the [certificate](checks/path_control.py) gives scaled independent risk above 3.94 versus IJ below 3.94 for the stated restricted class. See [receipt](experiments/path_control.txt). The row sum used here grows logarithmically with train length. For summable uniform row majorants IX is length uniform.

OPEN. Remove the effect ratio and bath exposure restrictions or control the exceptional histories quantitatively. The unrestricted period remains 500. No threshold, optimality or hardware claim follows.
