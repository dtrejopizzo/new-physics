# CLOSED · Charge resolution and the calibration limit
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1498-2. Hold protected reference access fixed. Use the four-line continuum loader and assumptions of [1496](../phase-1496-reference-channel/FINAL-MEMO.md), with t=.4√g in [.398,.4], g in [.992,1]. Each independent block of L apertures has n=4L transmitted modes and n matched protected modes. The incident state in the line is independent of the probe. Each received mode is b_i=√t c_i+√(1−t) e_i, combining all environmental terms into normalized orthogonal fermionic modes e_i by the row CAR. No assumption of independent effective occupations is used within a block. The inverse-pair refinement and bounded-block converse were added after design.

## BC1499A · PROVED · A number-conserving exchange probe
In the pair order (c_i,d_i) with d protected, put one electron in each pair. Prepare the normalized equal-amplitude sum over all subsets S of size n/2, occupying c_i on S and d_i elsewhere. Use pair order for all creation products. This fixes transmitted charge n/2 and reference charge n/2 separately. It is the normalized charge projection of the 1496 probe. We assume direct state preparation; probabilistic projection would have to price failures separately.

On the received and protected modes define

    E_i=b_i† d_i,    T=Σ_{i≠j} E_i E_j†,    K=n²/4.

T is Hermitian and preserves both aggregate charges. Even operators at distinct sites commute. Before transmission the corresponding sum swaps an occupied signal and a reference on complementary sites. Each configuration has K neighbors, so the initial state is an eigenvector of eigenvalue K. In any expectation with one exchange factor per distinct site each factor must flip the reference and signal together to return to the one-per-pair input subspace. Thus only the signal term contributes, with factor √t per site. In particular E[T]=tK, independent of the environment.

## BC1499B · PROVED · Exact variance with a correlated bath
Write R for the total occupation of the n effective environmental modes. We obtain

    Var(T)=K [ n t(1−t)/2 + (1−t)² E[R(n−R)]/(n(n−1)) ].

Expand T² in ordered pairs of directed swaps and subtract t² times the input second moment K². Four distinct sites cancel by A. Equal orientations at a repeated site vanish by nilpotence.

For three distinct sites i,j,k, the two orders of the chain with endpoints E_i and E_k† give E_i E_k† times the projector onto single occupancy at j, since E_j E_j†+E_j† E_j equals this projector. The endpoints contribute t. In the input matrix element conditional on an allowed endpoint exchange the remaining n−2 sites are balanced. At j a transmitted electron gives single-occupancy probability t+(1−t)〈n_{e_j}〉, and a reference electron gives 1−(1−t)〈n_{e_j}〉. Their equal average is (1+t)/2. Cross terms vanish because the reference bit at j is unchanged. This gives the chain correction (n−2)K[t(1+t)/2−t²]. There are no such chains for n=2.

Inverse swaps give the projector onto a signal-only pair i and a reference-only pair j. The reference pattern selects exactly those input configurations having i in S and j outside S. Thus the input contribution summed over ordered sites is K. The corresponding output is that weight times the ordered-site average of

    〈(t+(1−t)n_{e_i})(1−(1−t)n_{e_j})〉.

Indeed each site must be diagonal in its input signal occupation, so linear cross terms vanish even for correlated environmental modes. Using Σ_{i≠j} n_{e_i}(1−n_{e_j})=R(n−R) gives the average t+(1−t)² E[R(n−R)]/[n(n−1)]. Subtract t² and combine with the chain correction to prove the formula. The [independent finite enumeration](checks/) tests both moments on all bath weights for n=2,4,6. It is not the proof for arbitrary n.

## BC1499C · PROVED · Exact growing-block price
For N a multiple of L average T/K over independent blocks, project to the allowed t interval and square after division by .4. The map to g has Lipschitz constant 5. Since R(n−R)≤n²/4, t(1−t)≤.24 and 1−t≤.602, the worst squared risk obeys

    N R_N ≤ 3 + 25(.602)²/[4(4L−1)].

For L=3 this is below 3.21, strictly below the 1498 local-charge asymptotic lower bound 3.27 even allowing arbitrary memory there. For N not divisible by fixed L the remaining uses can send two electrons each and be ignored at asymptotically negligible cost. Choosing L=N yields limsup ≤3. The 1496 universal protected converse applies because the present probes are a restriction, so the limiting minimax constant under a single aggregate transmitted charge 2N is exactly 3. This compares equal mean transmitted charge and equal access to protected modes. It is not a no-reference result.

## BC1499D · PROVED · Bounded sharp-charge blocks cannot reach 3
On the least-favourable tracial path of 1496 B, let each block of L uses be supported in a known fixed transmitted parity sector. Entanglement between blocks is allowed with that support constraint. In the classical sign simulator the 8L signs and their simultaneous negatives act identically on the allowed input, including spectator extensions. The extra reflection is implemented by transmitted block parity, scalar on this sector. Equivalently, channels for complementary patterns differ by conjugating the input by block parity. For adaptive processing this statement requires that each block be furnished as a joint input before its outputs are processed. It also applies to parallel blocks entangled with memory, since the sector condition is preserved on unused inputs.

Hence only the unordered complementary pair of patterns is needed for simulation. For sign parameter τ=√t, the score of the full pattern with j positives is

    (dτ/dg) [j/(1+τ)−(8L−j)/(1−τ)].

The score of a pair is its conditional average by differentiating the two probabilities. The Fisher loss is the expected conditional variance, strictly positive at g=1 because all-positive and all-negative patterns have positive probabilities and different scores. It is continuous near one. For any fixed finite maximum block length, the minimum per-aperture loss at one over those lengths is positive. The full sign information per aperture is 1/3 there by 1496 C. Independent grouped labels therefore have per-aperture information strictly below 1/3 uniformly near one, also under classical length choices since conditional scores are centered. The interior prior argument of 1495 C forces a limiting inferior risk constant strictly above 3 for such bounded joint blocks. This qualitative gap may be very small. It does not extend to blocks of increasing size.

## Decision
With protected references, growing the range of allowed coherent charge fluctuations removes the leading local-charge penalty. The measurement requires a collective exchange spectral readout and matched stable reference modes. No finite-speed implementation of that readout or deterministic block source is proved. Next determine the effect of finite reference coherence on the exchange moments and whether simpler measurements suffice. The no-reference non-Slater problem of 1498 C remains open, as do priority and all global gates.
