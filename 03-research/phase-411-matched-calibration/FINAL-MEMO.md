# CLOSED · Paid response matching for the causal band record

## Record check

[410-1](../phase-410-causal-band-router/FINAL-MEMO.md) reopens for unknown response. [Search](bibliography/). Priority OPEN. The eight-round schedule and sharper column constants were selected after deriving the single-update recursion. [Exact checks](checks/). All losses here are expected squared Hilbert–Schmidt errors, not percentages of correct decisions.

## MAT1 · PROVED · Compare the actual responses instead of estimating an inverse

Keep the n-band aperture and CBR2 bound with nominal map A₀, actual unknown A, and the same unknown efficiency η in [η_min,1] on both source and standards. Use independent shots through this stationary detector, including nulls. Assume a trusted source of specified states in the same phase frame. Assign each retained outcome j the Hermitian matrix Z_j=A₀⁻¹ e_j, and zero to null. Write S for an upper bound on max ||Z_j||²_HS. Then

    E_ρ Z = Bρ,    B=η A₀⁻¹ A,
    ||I−B||_HS→HS ≤ 1−η+ηβ ≤ q=1−η_min(1−β),
    β=2ε sqrt(n S),     E_ρ ||Z||²_HS ≤ V=(c+2ε)S.

Here c=2/5 and ε is CBR2's amplitude plus clock allowance. The norm bound follows from CBR2 and the column triangle inequality. Require β<1. The procedure knows A₀ and budgets, not B. No gain division, estimation of its matrix entries, or conditioning on successful detections is needed.

Start at σ₀=I/n. In round j, take b_j fresh unknown copies and b_j independent trusted preparations of σ_{j−1}. A spectral mixture of pure preparations suffices. Add the unknown sample mean of Z minus the standard sample mean to σ_{j−1}, then project onto the density matrices in Hilbert–Schmidt distance. Conditional on all earlier rounds the mean pre-projection error is (I−B)(σ_{j−1}−ρ) and centered variance is at most 2V/b_j. Nonexpansiveness gives

    R_j ≤ q² R_{j−1} + 2V/b_j,   R₀≤1−1/n.

This works on the entire continuous density space. For fixed β below one and η_min bounded away from zero, geometrically allocating samples in proportion to q^(J−j) gives order V/N: with B₀ pairs and J<B₀ rounds use at least (B₀−J)q^(J−j)/Σw pairs per round by rounding each up, w_j=q^(J−j). Sum the recursion to obtain q^(2J) R₀ + 2V/[(B₀−J)(1−q)²]. Take logarithmically many rounds for 0<q<1, one for q=0. The CBR2 bound S=O(n²) therefore retains the quadratic dimension price with calibration shots included.

## MAT2 · PROVED · Fixed standards option for three bands

Let ω=exp(2πi/3). Take the nine rank-one projectors onto cyclic permutations of (0,1,−ω^k)/sqrt(2), k=0,1,2. Their Hilbert–Schmidt Gram matrix has diagonal one and off-diagonal 1/4: equal-support distinct vectors use |1+ω|=1 and different supports share one component. Thus they form a real Hermitian basis. For σ=Σ w_j Π_j, trace gives Σ w_j=1 and purity gives (3Σ w_j²+1)/4≤1. Therefore Σ w_j²≤1 even though some coefficients can be negative.

One block now has three unknown shots and one shot of each fixed standard. Estimate Bσ by the weighted sum of standard observations and Bρ by the unknown average. This identifies any desired mean response by linearity. Independent fresh blocks at each iteration give the MAT1 recursion with 2V replaced by 4V/3 and b_j counting blocks of twelve shots. The entire data acquisition schedule can be fixed before measurements. Use disjoint batches in the indicated order when processing. Applying the same noisy estimated matrix repeatedly would invalidate the conditional variance proof. This comparison does not prove adaptive probes are necessary or optimal.

## MAT3 · PROVED · Three-band budget with explicit constants

For a unit accepted letter at port l the kth harmonic before triangular inversion has modulus 1/[c sinc(πk/L_l)]. Let d_i be the diagonal of H_k in PBT3, so d_i²=(1−i b²)b² for k>0 and (1−i b²)² otherwise, b²=1/(2n). In column l of H_k⁻¹, rows beyond l vanish and row l equals 1/d_l. Each earlier row i is −b²/d_i times the suffix sum below. Updating that sum multiplies it by 1−b²/d_i in [0,1], and d_i≥d_l for i≤l. Thus squared column norm is at most (1+l b⁴/d_l²)/d_l². Sum the resulting squared harmonic bounds with multiplicity two for k>0 and use sinc x≥1−x²/6 on the sampled range. The [receipt](experiments/matched.txt) gives S≤231 and β≤.050467 for the n=3 CBR1 design (power nine, 198 sections, delay 33T, J=1/27000). The numerical risk computations use the unrounded rational bounds.

At η_min=.8 the eight-round results are

| Protocol | Batch sizes in chronological order | Unknown | Standards | Risk upper |
|---|---|---:|---:|---:|
| Matched pairs | 2,8,31,127,528,2195,9129,37980 | 50000 | 50000 | .006420 |
| Fixed bank blocks | 1,2,6,22,88,366,1521,6327 | 24999 | 74997 | .025684 |

For comparison the first two output rows after the constants use one block per step with gain 1/[(1−q)(j+1)] at step j≥1, at most one since 1−q>.7. The contraction becomes j/(j+1), so multiplying risk by (j+1)² and summing yields the checked bound [2+J times block variance/(1−q)²]/(J+1)². The improved constants versus phase 410 use a tighter column estimate. Comparing two upper bounds does not establish a benefit from ignorance of calibration.

## MAT4 · PROVED · A continuous marginal obstruction

In the three-band basis take ψ₊=(1/2,1/sqrt(2),−1/2) and ψ₋=(−1/2,1/sqrt(2),1/2). They are orthogonal. Their energy laws coincide because the bands are disjoint with equal populations. Their time laws coincide on the entire line because reversing the real coefficients preserves Fourier modulus (equivalently the nearest-neighbor products sum to zero and the second-neighbor product is −1/4). Thus the entire segment ρ_t=(1−t)Π₋+tΠ₊, 0≤t≤1, has identical unmodified marginals, including null events under fixed gates. Any adaptive selection between these separate marginal measurements on independent copies, with classical processing and independent standards, has identical transcript laws by induction. This statement excludes new phase-sensitive preprocessing and joint measurements on several unknown copies.

The minimax squared Hilbert–Schmidt risk on this segment is exactly 1/2 for that benchmark: the midpoint attains it and averaging endpoint losses gives 1/2 plus the squared distance to the midpoint. The full disk-independent MAT3 bounds apply on the whole three-band state space. In particular the fixed bank and matched procedure give small errors on the segment without assuming membership. This does not compare against all signal-subspace measurements. The receiver acts on the signal bands themselves. Neither a universal uncertainty law nor the hardware gate follows.

## OPEN

The standards assume exact preparation of coherent band superpositions, and the common response is stationary. Price errors in that resource, especially an unknown phase shared by all standards. The shot counts include trials but not the cost of synthesizing pilots, establishing the tolerance envelope or maintaining a reference above a thermal sea.
