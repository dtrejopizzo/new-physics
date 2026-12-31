# CLOSED · Sharp energy span for causal repetition

## Record check

[868](../phase-868-static-reference-readout/FINAL-MEMO.md) SRDO1 prices one circular decision. [869](../phase-869-confidence-square-bound/FINAL-MEMO.md) instead considers one squared-error decision. [026](../phase-026-shared-standard/bibliography/PRIORITY.md) discusses asymmetry broadcasting. [Search limits](bibliography/). The experiment changes to N independently variable phases with no fresh phase standard. Analytic proofs only. The near-saturation estimate was added after the exact argument.

## Model and boundary

Use the ideal converted ports in units of ℏΩ, with independent positive sine amplitudes a_j on D≥2 signal levels and b_n on M≥2 initial reference levels as in SRDO1. The N input phases θ_i multiply a_j by exp(i j θ_i). Each incoming signal is processed once in order. A cut after t signals retains arbitrary invariant classical history and a quantum memory. All retained quantum systems count. Fresh ancillas are invariant. Maps with classical outcomes are covariant for simultaneous integer-charge rotations, and final labels are invariant. No outside phase-dependent control or later access to discarded ports. Classical conditioning, deferred decisions and joint final decoding are allowed. Assume finite charge memories, allowing arbitrary degeneracies and classical branches, with standard measurable instruments. Charge span means largest minus smallest occupied integer, not a count of bits.

This model is realized on the continuum packets of 867 by acting identically at each kinetic energy, discarding the common kinetic packet after each step. It imposes a separate conservation constraint on internal charge. General total-energy conserving networks could use kinetic coherences of several incoming packets. The lower bound does not silently grant that larger class, nor does it cover repeated copies of a single promised phase, finite switching errors or an occupied bath.

## SRMC1 · PROVED · Equality along elementary transfers

Set C_k=cos(π/(k+1)) and S=C_D C_M. For any joint invariant measurement averaging over the independent uniform phases, each score E cos(φ_i−θ_i) is at most S. In fact write input basis labels as x=(n,j₁,...,j_N) with positive coefficients p_x=b_n product_i a_(j_i), amplitudes rather than probabilities. Let y transfer one unit from n to j_i whenever allowed. Fourier integration cancels all but these edges in E exp(i(φ_i−θ_i)), since other signal indices must agree and total charge is conserved. The result is

    sum_edges(i) p_x p_y ∫ exp(iφ_i) E_xy,

where E is the effect density against the trace measure, E_xy=〈x|E|y〉. Each integral has modulus at most one by effect positivity and normalization, and the weights sum to S by the neighboring sine overlaps. Refining outcomes by hidden labels while keeping the same reports leaves the score unchanged.

At equality, for every such edge and almost every outcome,

    exp(iφ_i) E^(1/2)|y> = E^(1/2)|x>.

Indeed the integrated squared distance is twice one minus twice the real edge integral. In particular outcome distributions on these two basis vectors coincide, even for a refined measurement. If the score is at least S for every unknown phase vector this average equality is necessary. It also applies when the equally weighted average of all scores reaches S.

## SRMC2 · PROVED · Sharp causal memory requirement

At each cut 0≤t<N, simultaneous saturation requires a memory with at least

    M + t(D−1)

distinct consecutive charge levels in a common classical branch, hence span at least M−1+t(D−1). This counts capacity, not initial excitation.

To prove it, refine the channel to the cut by classical history and Kraus charge shift s. A covariant CP map admits this refinement: Fourier-project each Kraus matrix onto output charge minus input charge equal to s. Averaging the input-output conjugated map over rotations kills unequal shifts and leaves the original map by covariance. Equivalently apply this to the finite-dimensional Choi density in each history against its trace measure. The later decoder ignores added indices, so this gives a refinement of the final invariant effects. Let P_u be the distribution of these cut labels on a prefix basis state u=(n,j₁,...,j_t). By causality it is independent of the suffix basis input.

Past-score equality in SRMC1 makes P_u identical across every allowed exchange between n and a past coordinate. Equality for one future score makes P_u identical across n and n−1 with past indices fixed: choose that future index initially zero and finally one and integrate out the suffix outcomes. Those moves connect the entire prefix box. In particular to increment any past coordinate first move n to one, transfer its unit, then restore n freely. Thus all prefix basis inputs have the same distribution of refined histories. There are finitely many such inputs, so almost every occupied refined history has nonzero Kraus action on every input. A fixed shift sends a prefix of charge l to charge l+s. The input charges fill every integer from zero through M−1+t(D−1), proving the requirement. Unlimited classical memory cannot replace these sectors.

For attainment, at each step absorb the arriving index into a ladder by the outcome Kraus maps

    K_φ |n,j> = exp(−ijφ) |n+j> / sqrt(D),    φ=2πk/D, 0≤k<D.

Summing K_φ* K_φ gives identity by Fourier orthogonality and equal sums. Each map preserves total charge. Physically the outgoing rail label can be reset to charge zero and the orthogonal pointer labels assigned zero charge. The isometry extends sector by sector with blank ports. The final ladder need not be retained after the last measurement. After t steps its required length is exactly the lower bound. The joint effects on x,y at equal total charge are D^(−N) times exp(−i sum_i (j_i(y)−j_i(x))φ_i). To ensure constant scores for fixed phases rather than just uniform averages, offset each grid independently by zero or π/D with equal probability. The resulting 2D roots exclude first-harmonic aliasing. Each marginal mean is then S exp(iθ_i) for every phase vector. The energy accumulating in the memory is supplied by the inputs, with unconditional mean increase (D−1)/2 per step by symmetry and Fourier orthogonality. No return to the initial state is asserted.

For M=502 and D=6144 the first cut before a second optimal reading requires 6645 levels. This is a necessity for exact simultaneous circular optimality, not for merely satisfying the earlier risk inequality. The construction gives per-phase squared loss 1−S² using radius S even on repeated use.

## SRMC3 · PROVED · A compulsory error correlation

Let Z_i=exp(i(φ_i−θ_i)). Under the uniform independent prior, every jointly saturating receiver satisfies for distinct i,k

    E Z_i = S,    E Z_i conjugate(Z_k) = C_D².

Indeed the second integral keeps only pairs of basis states moving one unit from j_k to j_i with n unchanged. For n>0 first raise j_i by spending a reference unit, then return a unit from j_k. For n=0 use the reverse order since M≥2. The two edge equalities give the required phase relation on the composite edge, so its integral equals one. Summing amplitude products leaves the two signal overlaps and the normalized reference mass. Thus the centered complex covariance is C_D²(1−C_M²)>0. In particular the error phasors cannot be independent under this prior. The average of the N error phasors has complex mean-square deviation from S equal to

    (1−C_D²)/N + C_D²(1−C_M²).

This is not a universal risk bound for estimating one common phase. It is a forced second moment for independent unknowns at simultaneous saturation. For the displayed grid protocol the same mixed moment holds at fixed phases by root orthogonality.

## SRMC4 · PROVED · A quantitative obstruction below the span

If every branch has smaller span than SRMC2, the shift-history distributions at opposite prefix corners have disjoint supports: a single shift could not place both in the same memory. Fix any simple path in the connected prefix graph between these corners, lifting each edge to one full elementary transfer as above. Let w_e be its full amplitude product p_x p_y. The sum over questions of uniform-prior circular deficits is at least

    1 / sum_path (1/w_e).

For each edge the real score integral is bounded by the classical affinity of its two refined cut distributions, by positivity and Cauchy–Schwarz on the other outcomes. Hence the edge costs at least w_e/2 times squared L² distance of their square roots in a common dominating measure. Distinct prefix edges lift to distinct score terms. Weighted Cauchy–Schwarz along the path bounds the sum from below by half the squared endpoint distance divided by the sum of inverse weights. Disjointness gives endpoint distance squared two. This positive bound can be extremely small. It does not determine the memory needed to preserve a specified finite tolerance.

## OPEN

Determine a useful accuracy versus capacity law at finite slack, with kinetic coherence priced rather than assumed inaccessible. Price the physical charge-reset instrument, finite storage time and repeated use of the driven converter. Priority and all four gates remain open.
