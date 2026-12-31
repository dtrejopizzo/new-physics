# CLOSED · The two-question recovery frontier at arbitrary geometry

## Record check

[953-2](../phase-953-general-modular-recovery/FINAL-MEMO.md) supplies one common channel and a measured moment bound. [944](../phase-944-fixed-memory-entropy/FINAL-MEMO.md) identifies the angle spectrum. [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md) treats one hidden permutation game. Here different visible branches can exchange probability under recovery, so a separate converse is necessary. [Design](DESIGN.md), [search](bibliography/). Priority open.

## WRF1 · PROVED · Formula and quantifiers

Let A,B be Pauli observables on a trusted qubit with unit directions of dot product h. Query weights λ,μ are positive and sum to one. Keep the fixed faithful full memory marginal, tracial trusted marginal and arbitrary unital accessible memory inclusion of GMR2. For each normal family member let the delayed bias be the sum of the two optimal sign correlations weighted by λ,μ, with success (1+bias)/2. Fix threshold 0≤t≤1.

For θ in [0,π] put q=λ²+μ² and

    x²,y² = q + 2λμ(h cos θ ± √(1−h²) sin θ),    x≥y≥0,
    z(θ)=(x,y,−y,−x).

Take the compact planar set of points

    (p·z(θ), b(p)),   b(p)=Σ p_i^(3/2),   p in the four-entry probability simplex.

Define G(t) as the lowest ordinate of its convex hull with abscissa at least t. Then the infimum over qualifying families and inclusions of the best common worst-case squared fidelity is exactly G(t)². The same recovery from 953 certifies all axes and weights. Sharpness is over instances and does not prescribe an optimizer for each given inclusion.

The minimum occurs at abscissa t since the uniform vector gives (0,1/2), the global minimum height, and interpolation can lower any positive overshoot. A boundary point of this planar convex hull is a mixture of at most two original points by supporting lines and compactness. Thus the formula has no optimization over operators or Hilbert-space dimensions.

## WRF2 · PROVED · Lower bound without discretizing the memory

For one state choose maximizing symmetries U,V as in 942 and S=λ A tensor U+μ B tensor V. The angle operator Θ=arccos((UV+VU)/2) commutes with both symmetries by conjugation, hence with S. It need not be central in the whole memory. Let P,Q be the joint spectral probability laws of (Θ,S) for the accessible state and the product reference respectively. Their angle marginals coincide since the memory marginal is fixed.

Under Q the conditional score law at θ is uniform on the four entries z(θ), counting repetitions. Indeed the normalized trusted trace of any continuous function of S is the average of that function on these four entries by TQRF2. Multiplication by a continuous angle function gives the joint identity and determines the law. Since P≤4Q by Pauli domination, take a Borel likelihood ratio l. With ν the common angle law put p_i(θ)=l(θ,z_i(θ))/4. These entries sum to one almost everywhere, also at degeneracies.

For any finite partition of the joint spectrum the measured inequality in GMR2 gives root fidelity at least half the Q-integral of the 3/2 power of the cell-average likelihood. Partition the bounded range of l into intervals of shrinking mesh and use their preimages. Uniform continuity then gives

    f ≥ (1/2) ∫ l^(3/2) dQ = ∫ b(p(θ)) dν,
    bias = ∫ p(θ)·z(θ) dν.

The pair lies in the compact convex hull. This argument certifies one channel, regardless of the state dependence of the spectral tests.

## WRF3 · PROVED · Converse with interbranch transfers

Choose finitely many branches j with positive masses w_j, angles θ_j, and initially rational proportions p_ji within each branch. The visible memory is a direct sum of qubits, the full memory adds a uniform hidden slot among m_j in each branch. Choose visible Pauli signs at angle θ_j. As in FME1, a signed singular value decomposition of the two-body correlation coefficients diagonalizes the branch score in a locally rotated Bell basis P_ji with eigenvalues z_i(θ_j). Assign these projections to slots in proportions p_ji. Include all permutations independently within each branch and independently conjugate each branch on the visible qubit by one of the four Paulis including identity. Denote the resulting projectors P_ji^g. All full memory marginals coincide and are faithful. The trusted qubit stays tracial. Rotating the guessing signs accordingly attains at least the specified average bias, which suffices for the threshold.

Fix any common channel. Its input is the branch mixture of Bell mixtures, independent of the permutations. Write q_ji for the Bell diagonals of its unnormalized output in branch j after summing the output slots, tested against P_ji^g. For fixed rotations, average root fidelity over permutations. Measuring output slots and the corresponding ideal projectors, then using Cauchy–Schwarz over the m_j slots, bounds the average by

    Σ_ji √w_j p_ji √q_ji
    ≤ (1/2) Σ_j w_j b(p_j) + (1/2) Σ_ji √p_ji q_ji.

The inequality is scalar arithmetic-geometric mean, valid also at zero probabilities. We must bound the second sum even if the channel changes branch masses.

Let Λ_jk be the completely positive memory map from input branch k to output branch j after forgetting output slots. Put a_jk=Tr Λ_jk(I/2). Each column sums to one. For k=j the transition matrix between input and output Bell labels has every row and column sum a_jj. Columns use the tracial marginal of each input Bell state. Rows use completeness of the Bell basis and the tracial marginal of each output test. Thus the contribution to the second sum is at most w_j a_jj b(p_j) by doubly stochastic rearrangement as in CRF3, with zero maps contributing zero.

For k≠j, average over the independent output branch rotation g_j. Its test projector averages to I/4 by Pauli twirling and the trusted tracial marginal of a Bell state. The input from k is independent of g_j. The expected contribution is therefore

    w_k a_jk (Σ_i √p_ji)/4 ≤ w_k a_jk/2 ≤ w_k a_jk b(p_k).

Summing by columns proves the expected root fidelity is at most Σ w_j b(p_j). Some member does at least this badly for every common channel. The construction needs no assumption that a channel preserves the reference, flags or slots.

For t<1 first mix an arbitrarily small positive weight of a unit-score branch into a minimizing design to give slack, then approximate all within-branch probabilities by rationals. Continuity and vanishing slack give the matching infimum. At t=1 only maximal eigenvalues equal to one are admissible. Their maximum multiplicity is one for nonparallel axes and two for parallel or antiparallel axes, directly from x,y. The uniform top distribution is rational and minimizes the cost. A common faithful type III spectator on both sides leaves the converse unchanged by simulation and discarding.

## WRF4 · PROVED · Controls and implementation of the formula

At zero the squared value is 1/4. At one it is 1 for nonparallel axes and 1/2 for collinear axes. For collinear axes the full curve is

    G(t) = [(1+t)^(3/2)+(1−t)^(3/2)]/4.

Indeed the spectrum is ±x twice with x≤1. At fixed positive bias the two group masses become least unequal at x=1, equal splitting minimizes within-group cost, and the displayed even curve is convex. For orthogonal axes every weight pair has one extremal spectrum (1,|λ−μ|,−|λ−μ|,−1). To verify this, for every slope b≥0 and intercept a use the tangent inequality of CRF1. The paired cubic g of CRF2 is convex also for negative a since then only (a+b√u)_+³ contributes and the active second derivative has sign b²u−a². Since x²+y² is fixed, the largest cubic sum occurs at maximal split θ=π/2. At this spectrum the minimizing probabilities for 0<t<1 obey √p_i=(a+b z_i)_+ by convex minimization with normalization and score constraint (strict feasibility by a positive near-top distribution). Thus the tangent is exact and bounds the whole hull. Equal weights recover B(t).

For general angles the hull can equivalently be evaluated by supporting slopes m≥0. Minimize b(p)−m p·z at fixed angle by √p_i=(a+2m z_i/3)_+, choosing the unique a that normalizes the squares. Minimize this intercept over θ and take the supremum after adding mt. This follows by convex separation, with limiting slopes permitted at one. No numerical optimizer or empirical fit is used.

## Scope

This is a worst-family recovery theorem for two delayed binary queries. It does not establish a three-query law, calibrated tomography or a detector. Next audit the use of the fixed memory promise and test whether the angle-block argument extends to more questions without an Abelian angle algebra. All program gates remain open.
