# Limits of pairwise evidence and a joint posterior certificate

## Record check

[737-7](MIXTURE.md) excluded averaging 17 particular numbers. Here the prior, pairs and loss allocations may all change. Searches and limits are in the [bibliography](bibliography/README.md). The exploratory global affine fit to the 68 states failed to supply a low-risk estimator. No impossibility of fitting them follows. The two test frequencies, cross-pair and ellipsoid grid were chosen after inspection. [Independent arithmetic](checks/edges.py), [receipt](experiments/edges.txt). Priority OPEN.

## FBR10 · PROVED · Arbitrary cross-pairs can rescue the old test point

Index the 68 states from zero in the [mixture](checks/mix.py) line order, signs (−,−),(−,+),(+,−),(+,+). For one fixed frequency let r_ij be the minimum single-click Hellinger affinity over the four pulse shapes. At any common past the same policy is used under both laws. Conditional iteration gives record affinity at least r_ij^N, including randomized policies. At frequency 2 the equal prior on states 8 and 27 alone gives a lower risk above .01862 by FDB2. This crosses the switched upper .017022 where all 17 old certificates failed.

## FBR11 · NO-GO · An ellipsoid dual for matrix allocations

Let π be any prior on these states. For each unordered pair assign two positive semidefinite matrices A,B to its endpoints i,j respectively. At each vertex all incident allocations sum to at most π_i I. This spends each loss once, including nonorthogonal projected losses, unequal endpoint weights and arbitrary splitting of prior atoms. Matrices can depend on the fixed frequency but must be chosen before data.

For record densities P,Q and target difference δ=z_i−z_j, the pair charge is bounded below by

    r_ij^(2N) δᵀ(A:B)δ,    A:B=(A⁻¹+B⁻¹)⁻¹.

Indeed completing the square pointwise gives δᵀ(PA:QB)δ. In the integral, apply Cauchy to √(PQ) times a constant test vector against the inverse quadratic form. Equivalently use the variational identity xᵀM⁻¹x=sup_y(2xᵀy−yᵀMy) with M=Q A⁻¹+P B⁻¹ and x=√(PQ)δ, restricting y to be constant before integrating. This gives the squared affinity factor. For singular allocations add εI and let ε decrease to zero, defining the parallel sum by the infimum of the two quadratic costs for a fixed difference. The minima converge by testing every fixed split. Zero density events contribute zero.

Crucially, the resulting lower certificate itself is at most the sum of b_ijᵀ(A+B)b_ij over pairs, with b_ij=r_ij^N δ/2, by the half split. If at vertex i a positive matrix D_i dominates every b_ij b_ijᵀ then this sum is at most Σ π_i tr D_i. This bound is independent of prior optimization.

At frequency 1.25 the check covers all 2278 unordered pairs. For each vertex use the direction of its longest enclosed vector and its perpendicular. In those coordinates choose D_i=L diag(t,1−t) with t from .10 to .99 in steps of .01. For a vector (X,Y), domination is equivalent to X²/t+Y²/(1−t)≤L by conjugation with D_i^(-1/2). Minimize the maximum required L on that grid. For norms below .001 throughout a vertex use .0000011 I. Every trace is below .01410. Consequently no combination of these pairwise affinity certificates on the 68 states proves a uniform lower bound above .017022. This includes choosing entirely different matchings at different frequencies. It says nothing about the true optimal Bayes risk or lower bounds using the actual joint likelihoods.

Arithmetic uses [FBR7](MIXTURE.md)'s 24000-cell allowance. Each Bernoulli parameter moves by at most three coefficient errors. Affinity is the cosine of the difference of arcsines of square roots. Its extrema on the two probability intervals occur at the closest and farthest points. The equal radii justify clipping both nearest endpoints at their midpoint when intervals overlap. Enclosing lengths is enough because target directions are independent of the rows. The 48-digit evaluation has absolute slack over 10⁻⁶ in both conclusions. In particular click probabilities exceed .00001 here (offset alone from the decimal candidates), so square-root derivatives in the single-click expression are below 10⁵ even for products. Powers cost at most 100000 in absolute sensitivity. Basis normalization costs below 10⁴ in the nontrivial case and grid divisions at most 100. With fewer than 1000 arithmetic operations per compared entry, even 10⁻³⁵ per bounded operation leaves error below 10⁻¹⁵. Selection of a basis need not be optimal.

## FBR12 · PROVED · Full posterior alternative

For a finite prior, write q_i=√(π_i P_i(record)). For a nonnegative vector q let

    V(q)=Σ q_i² ||z_i||² − ||Σ q_i² z_i||² / ||q||²,

with V(0)=0. This is the minimum weighted terminal loss by completing the square. For row a and bit b write D_ab for the diagonal matrix of square roots of the respective conditional probabilities. For each fixed frequency define

    F₀=V,   F_{n+1}(q)=min_a Σ_b F_n(D_ab q).

Conditional minimization proves this is exact by induction. Private randomness cannot decrease a Bayes minimum. The common-prior lower bound for an arbitrary initial lottery is therefore min_ω F_N(√π,ω), with frequency held fixed throughout the recursion. A sufficient certificate uses symmetric matrices H_n(ω) satisfying

    qᵀH₀q ≤ V(q) for q≥0,
    Σ_b D_ab H_n D_ab − H_{n+1} copositive for every a.

Here copositive means nonnegative quadratic form on all nonnegative vectors. Induction proves F_n(q)≥qᵀH_n q. The terminal check is a homogeneous quartic after multiplying by ||q||². This rule retains the common record without revealing any sign.

For example put d_ij=||z_i−z_j||. For arbitrary nonnegative t_ij the identity ||q||² V(q)=Σ_{i<j} d_ij² q_i²q_j² yields the terminal minorant

    Σ_{i<j} d_ij² (2 t_ij q_i q_j − t_ij² ||q||²)

by completing squares. Preserve the diagonal and multiply each off-diagonal entry by r_ij per step. The residual is entrywise nonnegative, hence copositive. Choosing t_ij=√(π_i π_j) r_ij^N gives the simultaneous certificate Σ_{i<j} π_i π_j d_ij² r_ij^(2N). Unlike independent loss allocation this uses every pair at once.

Strict comparison of methods: take three targets forming a unit circumradius equilateral triangle and one classical record uniform on the two edges incident to the true vertex. All pair affinities are 1/2. The uniform joint certificate is 1/4 (three terms of 3/36), whereas the actual squared risk is 3/4 by the posterior midpoint.

In the three-vertex experiment a posterior can only be supported on two vertices. At each reached leaf the posterior is exactly uniform on that pair. The exact recursion thus gives 3/4. For the pair method D_i=(3/16)I dominates every edge since d²=3 and r=1/2, giving trace 3/8. Even a quadratic certificate reaches 3/4 if terminal constraints are restricted to reachable rays: take H₀=(3/4)I there and propagate the unchanged matrix. This restriction is valid by induction only for the specified root and reachable sets. The example separates proof methods, not physical receivers. The simple universal minorant is weaker here.

## FBR6 · OPEN

For the disk problem the actual full-record minimax comparison remains undecided. Next test reachable posterior restrictions or sharper joint minorants at the troublesome frequencies. Avoid more sign-pair tuning on this fixed support.
