# CLOSED · Exact dimension equivalence for preserving an iid Fisher rate

## Record check

[313-1](../phase-313-singular-memory/FINAL-MEMO.md) reopens for any fixed finite memory dimension. [Search](bibliography/). Priority OPEN. This result uses the metric identities of QMC1, not an assumption that a quantum memory can be measured after every round without loss.

## FME1 · PROVED · Routing criterion

Fix a differentiable finite iid report law of full support at the design point. Write A for its finite set of distinct vector scores. At each round the encoder receives a classical report and must immediately emit one classical bit. Public history, clock and independent public seeds are free. All other persistent information is in a register of fixed dimension d, initially parameter independent. No hidden ancilla, timing channel or future entanglement resource persists outside it. Protocol parameters are fixed under differentiation. Full rate means convergence of transcript Fisher information divided by sample size to the raw one-copy Fisher matrix.

The following conditions are equivalent:

1. A d-dimensional quantum register achieves full rate.
2. A classical register with d possible values achieves full rate.
3. For every positive integer H the following finite tree exists. Start with S={0}. At each node before depth H partition S+A into at most two children, each containing at most d vectors. Recurse on each nonempty child, taking its set as the next S. The sumset uses distinct sums, not paths.

Classical to quantum follows by orthogonal storage. For tree to classical, retain the index of the actual cumulative score within its current S. The public path specifies S. Each step sends the partition bit and updates the index. After H samples, send the index in ceiling(log₂ d) additional slots, ignoring their fresh reports. The decoder then knows the entire H-sample score. Its conditional covariance is zero, so all its local Fisher information survives by the score projection identity. Repeat blocks, ignoring an incomplete tail. For horizon n choose H=floor(√n). The ignored fraction tends to zero. Alternatively cycle through H=1,2,... to obtain a single indefinite schedule. This proves sufficiency without any diameter assumption on the sets.

## FME2 · PROVED · Uniform spectral interpolation on a finite tree

Suppose the tree fails at a fixed H. Choose a scalar parameter direction separating all distinct vector sums at each depth through H, avoiding finitely many proper hyperplanes. This preserves tree feasibility in both directions. Denote the minimum spacing of distinct projected sums at equal positive depths by δ>0 and the minimum raw report probability by p>0. Work in this one direction. First condition on any independent public seeds.

Consider H consecutive rounds starting at a positive history with any conditional quantum memory state and derivative. Its support is locally constant by the finite path argument in QMC1. The same holds at descendants. Put

    m=(2^H−1)d(d−1)/2,   t_i=(1−i/(m+1))/2,   r_i=(1−2t_i)²,    i=0,...,m.

Use the QMC1 solutions X_t, metrics J_t and drops ℓ_t. The proof there works for every 0<t<1. At each positive internal node diagonalize its normalized conditional memory. For every unordered pair of positive eigenvalues a,b with ratio of larger to smaller at least 2, list y=((a+b)/(a−b))². These entries lie in [1,9]. There are at most m entries over the entire block. Pad with ones to length m. Set

    α_i=∏_y(r_i−y)/∏_{j≠i}(r_i−r_j),
    B_i=∏_{j≠i}(9+r_i)/|r_i−r_j|,    C=(m+1)Σ_i B_i².

Empty products are one. As in QMC2 the sum of α_i/(1−r_i x) is ∏_y(1−yx)/∏_i(1−r_i x), by partial fractions. The coefficients sum to one and |α_i|≤B_i. They are fixed across this block, not chosen separately per path. Define L=Σ α_i (X_ti+X_ti*)/2. For each off-diagonal entry the ratio of the symmetrized solution to the SLD as a multiplier is 1/[1−r_i((a−b)/(a+b))²]. Hence L has zero entries between all listed pairs. Scalar classical scores shift L by the same scalar.

Sort positive eigenvalues into clusters, cutting whenever adjacent ratios reach 2. Within a cluster the largest is at most K=2^(d−1) times the smallest. Choose the L eigenbasis within clusters. For every such unit eigenvector v the conditional density ρ dominates

    (〈v,ρv〉/K) |v><v|.

This is an operator inequality from the cluster minimum. It remains true after multiplying ρ by the node probability. No lower bound on that probability or on the global least eigenvalue is required.

For each update isometry V the QMC1 identity and Cauchy give

    ||(L_out V−V L_in)√σ||²_HS ≤ C Σ_i ℓ_ti,

where σ includes the new report. Indeed the squared symmetrized residual per metric is at most ℓ_ti divided by twice min(t_i,1−t_i), at most (m+1)ℓ_ti. Include the cumulative within-block public log derivative in L on both sides. The outgoing branch eigenvalues then match the next node's incoming memory eigenvalues before adding the next raw score. At leaves only the dimension bound is needed.

## FME3 · PROVED · Approximate spectral paths force exact routing

Let W sum all m+1 local metric drops over this block weighted by their node probabilities conditional on the block start. Choose a root L eigenvector of population at least 1/d and eigenvalue l. Define

    η₀=1/(dK),    η_{j+1}=η_j p/(2dK).

Inductively follow a chosen eigenvector at depth j whose projector multiplied by η_j is dominated by the unnormalized node density. For every possible next score choose a representative raw letter. Its input vector together with the chosen memory vector has squared intertwining error at most CW/(η_j p), using the weighted inequality and input domination. Resolve the isometric image into the at most 2d outgoing bit and eigenvector labels, leaving environment vectors as coefficients. Choose a label of squared coefficient at least 1/(2d). Its eigenvalue lies within

    E=√(2dCW/(η_{H−1}p))

of the previous eigenvalue plus the letter score. Its population in the unnormalized child density is at least η_j p/(2d), so FME2 propagates domination at every internal child. This reasoning uses actual densities, not a fictitious projective measurement of the memory.

If W < δ² η_{H−1}p/(8d C H²), then 2HE<δ. Follow these choices for every letter path. Each reached eigenvalue is within HE of l plus the cumulative projected score. Thus in a fixed public prefix one eigenvector label cannot represent two distinct sums. At most d sums occur there. If a sum is represented multiple ways, retain one representative and continue it with all letters. For a child sum reached via several parents in the same node choose one outgoing bit and one representative, discarding duplicates. Every continuation is available from that representative, and pruning cannot increase subsequent node sizes. This constructs the forbidden tree. Consequently the stated threshold lower-bounds W.

Sum over disjoint blocks using conditional expectations. The original metrics, unlike the interpolating coefficients, are common to all blocks. Their initial information is zero. By QMC1 each metric's total expected drop is at most nI minus transcript information in the selected direction, even subtracting the mean final SLD memory information if desired. Therefore

    nI − I_transcript ≥ floor(n/H) δ² η_{H−1}p / [8d C H²(m+1)].

This proves the quantum converse for every fixed d and even horizon-dependent encoders. The constant is not intended for numerical risk certification. In particular the proof gives no uniform penalty for growing d.

## FME4 · PROVED · Three noncollinear scores require dimension four

An affine change of coordinates within their plane sends any such triple to A={(0,0),(1,0),(0,1)}. The offset shifts all depth-j sums by a common translation. This also shows why normalizing each node by subtracting its lexicographic minimum is harmless.

The [integer check](checks/route.py) enumerates the finite recurrence of FME1. It places the least sum in the first child to quotient out bit exchange, then enumerates every subset of the remaining sums respecting both capacities. Empty second children are allowed. Induction on depth proves the recurrence exact. The [receipt](experiments/route.txt) gives first failures at depths 1,2,4 for dimensions 1,2,3. This is a finite obstruction, not extrapolation from a successful finite search.

For d=4 the second half of the program starts with all normalized subsets of the 3 by 3 lattice square with at most four occupied sites. It repeatedly deletes shapes without a split into surviving shapes, ignoring empty children. The singleton survives at a fixed point. The receipt lists ten reachable shapes with their normalized children. The actual translations are recomputed by the same enumeration at the public node. Each split stays inside this finite family, proving feasibility to all depths by induction. Because the shapes have bounded diameter, forgetting the last index even without flush slots costs only bounded total score covariance. Combining with FME3 proves the exact minimum for both memory types.

## FME5 · PROVED · Finite memory suffices for every fixed finite alphabet

With k distinct scores choose a block length B with binomial(B+k−1,k−1)≤2^B, possible by polynomial growth. Store the type (count vector) of the current block while sending the previous type index, one bit per slot. The first block sends dummy bits. Only the two terminal blocks can be lost at any stopping time. Their raw Fisher cost is bounded independently of the horizon. At fixed B both registers are finite.

For the [SCM2](../phase-312-score-memory/FINAL-MEMO.md) joint slope and intercept experiment the two concordant score vectors and a discordant one are noncollinear. Restricting the routing tree to those three scores proves d≥4. With all four scores take B=7. There are 120 complete types. Send their seven-bit indices least significant bit first. After j slots of the current block there are at most ceiling(120/2^j) possible unsent quotients and binomial(j+3,3) partial types. For j=0 through 6 the products are 120,240,300,300,280,224,168. Update directly to the completed type at the seventh slot. Hence d≤300 with the public clock. This is a bound, not an exact dimension for four scores.

## OPEN

Determine the exact memory cost of the four-score electron experiment. FME1 quantifies over all depths and does not supply a general terminating decision algorithm. The equivalence is about preserving the full local Fisher rate after a fixed classical readout. It does not assert equivalence of partial rates, finite-sample risk, coherent access to incoming quantum states, or state recovery.
