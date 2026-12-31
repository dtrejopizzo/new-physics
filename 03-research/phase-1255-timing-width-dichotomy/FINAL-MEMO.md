# CLOSED · Reference timing changes the width needed for exact leading precision

## Record check

[Design](DESIGN.md), [screen](bibliography/), [profile rule](../phase-1251-charge-window-risk/FINAL-MEMO.md), [shared optimum](../phase-1241-shared-reference-risk/FINAL-MEMO.md), [prior rate](../phase-1254-stationary-stream/FINAL-MEMO.md). Take N launches with independent flagged survival p fixed in (0,1], ideal stable equatorial phase, one sine reference with d/√N→λ in (0,∞), no further asymmetry and squared chord loss. Width counts maximum minus minimum retained rotation weight, including the reference. Neutral multiplicities, classical computation and invariant controls are unrestricted. The collective coefficient is π²/λ²+1/p by SR1241B. We compare isolation until all probes have passed the memory cut with joint processing from the start.

## TW1255A · PROVED · Late access requires more than any fixed multiple

Condition on n survivors. Before reference access, resolve the covariant channel into homogeneous shifts as in LS1250A. On symmetric input weight j let f_j be the probability vector of shifts s, supported where j−s belongs to the output interval of width W (translate its origin into s). Even with a branch-dependent origin the argument holds by including branch labels. Set v_j=√f_j componentwise. The same contraction bound as CW1251A gives excess risk over the collective value at least

    c Σ_{j<n} √(P_n(j)P_n(j+1)) ||v_j−v_{j+1}||²,

where c=cos(π/(d+1)) and P_n is the fair binomial law. The same profile occurs for every reference label because the reference is isolated.

For J distributed as P_n, vector variance satisfies

    Var(v_J) ≤ (n/4) Σ_{j<n} P_{n−1}(j) ||v_j−v_{j+1}||².

Indeed expand the function of n fair bits in orthonormal products of their signs. Variance counts each nonconstant squared coefficient once, whereas summing expected conditional variances over individual bits counts it by its degree. Conditioning on the other n−1 bits gives the displayed edge formula. Since P_{n−1}(j)/√(P_n(j)P_n(j+1))=2√((n−j)(j+1))/n≤2, excess risk is at least 2c Var(v_J)/n. For an independent J' the variance is half the expected squared distance and hence at least Pr{|J−J'|>W} by disjoint supports.

If W≤K√N along a subsequence, n≥pN/2 with probability tending to one. Uniformly there the last probability stays bounded away from zero: (J−J')/√n converges by the independent bounded-summand central limit theorem to a centered normal of variance 1/2, and W/√n≤K√(2/p). Thus exact leading equality requires W/√N→∞. Conversely [SS1254B](../phase-1254-stationary-stream/FINAL-MEMO.md) suffices at any such growth. This proves necessity and sufficiency for late storage.

## TW1255B · PROVED · A causal early-reference stream of width d−1+o(√N)

The idea is to export a blurred charge record whose law, conditional on final signal weight J and reference weight l, changes very little under (J,l)→(J+1,l−1). Dependence on l is implemented coherently. No measurement of l is made.

For large N use B=ceil((log N)^4) consecutive blocks of lengths differing by at most one. Let L=√N/B² and H=√N/log N. At all times retain logical labels (j,l), with j cumulative signal weight and l original reference weight. After n survivors and previous shifts s_b, physical weight up to a fixed offset is

    q = j+l−floor(n/2)−Σ_b s_b.

Within a block use the same two-parent rotation as ST1242A separately at fixed l. The two inputs to each new j have common phase exp(ijθ) and known nonnegative coefficients conditional on the record. Rotate to their Euclidean norm and emit the deterministic floor increment on the outgoing rail. This implements classical addition of probabilities while preserving relative phases. For a fixed record q and l determine j, so at most d neutral labels per weight suffice between updates.

At block end let x_b be that block's signal weight and g_b its known increment of floor(n/2). **Retain the starting j of the current block coherently until this step** so x_b is available. This requires extra neutral multiplicity during a block. Use a diagonal instrument with probabilities for integer s_b given by

    s_b = floor(x_b−g_b+l/B+L Z_b),

where Z_b has density proportional to (1−z²)^12 on [−1,1], independent across blocks. Use the positive square root of each probability as its amplitude and subtract s_b from physical weight. This is a homogeneous Kraus operator, realizable with sharp charge supplies. The density specifies bin integrals, not a sampled hidden variable retained by the environment. After the shift, merge all starting labels at equal (j,l) by a conditional neutral unitary: their phases coincide and the vector of amplitudes is known up to that common phase. Clear the starting label and copy j into a fresh neutral basis label for the next block. Thus the d-label bound applies at block boundaries after clearing; inside a block at most d(N+1) neutral labels per weight suffice. No quantum copy of the phase state is used.

At block boundaries q differs from (1−b/B)l by at most B(L+1). Inside a block it differs from the starting q by the centered partial count up to one unit. Abort to a uniform report if the magnitude of this centered count exceeds H, projecting only onto pass/fail. Conditional on flags the fair-bit path has failure probability at most 2N exp(−2H²/ceil(N/B)) by the sign exponential bound and a union bound. This is smaller than every inverse power of N. Hence an offset and padding on both ends of B(L+1)+H+O(1) suffice, yielding total width d−1+o(√N). The same bound covers incoming rail and floor increments. Shifts of either sign use invariant charge eigenstates and a sink; no hidden asymmetric standard is required.

### Why the exported record loses o(1/N)

First omit aborts. Conditional on the flags and J, the vector x of block counts has the multivariate hypergeometric law of a uniform J-subset of n survivors. This follows from the probability recursion, since the shifts have normalized conditional laws. Write F_{J,l} for the joint shift distribution conditioned on J,l. At the end pair (J+1,l−1) with (J,l) by the partial shift of CW1251A. The two physical weights agree and the labels are orthogonal. The exact excess risk over collective is the sum over J,l of

    √(P_n(J)P_n(J+1)) r_l r_{l−1} D²(F_{J,l},F_{J+1,l−1}),

where r are the sine amplitudes and D² is the sum of squared differences of square roots. This formula averages over every classical history. Restoring aborts removes total population at most the failure probability ε. For each shift and endpoint the amplitude becomes the square root of a smaller mass. The squared norm of the amplitude change is ≤ε by the scalar square-root inequality. The readout contraction therefore changes risk by at most 4√ε. A uniform abort has zero reward.

Couple J+1 by adding one uniformly random unselected survivor. Given x and block survivor counts n_i, its block i has probability u_i=(n_i−x_i)/(n−J). Before rounding the adjacent shift law is thus a mixture of translations by h_i=e_i−1/B (subtract 1/B in every coordinate) of the same product density centered at x−g+l/B. Both common mixing over x and rounding can only decrease D² by Cauchy-Schwarz. It matters that we compare with the mixture over i before bounding the distance.

Here are uniform details of the smooth estimate. In standardized coordinates with density f proportional to the product of (1−z_j²)^12, discard the region where some |z_j|>1−L^(−1/4). Its mass under either law is O(B L^(−13/4)) by integrating the twelfth-order boundary zero and using translations at most 1/L. On the remaining box, along any segment translated by h_i/L the distance to the boundary is at least half the cutoff for large N. Each log derivative is O(L^(1/4)) and each diagonal log second derivative O(L^(1/2)), with zero mixed log derivatives. Since ||h_i||₁≤2 the density ratio along the segment is bounded by exp(O(L^(−3/4))). Taylor expansion of the mixture divided by f gives

    1 − (u−1/B)·∇log f / L + O(L^(−3/2)).

Here 1/B denotes the uniform vector. Squaring the deviation bounds the squared root-ratio deviation. The contribution to D² is therefore O(||u−1/B||₁² L^(−3/2)+L^(−3)), plus the discarded mass.

Average over flags conditional on n and J. The n−J unselected launch positions form a uniform subset of all N slots. Thus E||u−1/B||₁²≤2B/(n−J)+2B²/N² by the hypergeometric variance sum and block rounding. On n≥pN/2 and J≤3n/4 this is O(B/N+B²/N²). Complementary contributions are exponentially small by the Bernoulli tails and Cauchy-Schwarz for the adjacent binomial affinity. Since B is polylogarithmic and L=√N/B², all three error terms are o(1/N). This proves exact leading equality, uniformly in θ, without knowing future flags.

## Scope and next test

The construction counts charged width at cuts, including the reference. It permits large neutral coherent labels, classical histories, arbitrarily accurate rotations and charge-shift supplies. It does not prove a square-root bound on total Hilbert dimension, a small finite constant at 100000 launches or noise tolerance. The asymptotic choice B can exceed N for small experiments, where it is not prescribed. Next price neutral degeneracy and test whether noisy branch processing destroys the cancellation. Priority remains open.
