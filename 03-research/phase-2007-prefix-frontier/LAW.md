# Detectable loss as a function of transmitted qubits
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2006 A–F](../phase-2006-coherent-output/LAW.md), [2005 E](../phase-2005-binary-side/LAW.md). This is a prefix-structured variant, not a lower bound on the particular random affine tables of 2005. The decoder knows the seed. The referee does not receive it except through the paid message.

## PF2007A · PROVED · Target and construction
Let L≥2, q the smallest power of two ≥max(32,L), R=log₂ q, c_j=q^(4^j), f_j=c_j/q, n_j=c_j^8=2^m_j where m_j=8·4^j R, n=n_L. Write G(b) for the supremal full minus restricted game value in 2006A with b transmitted qubits and unlimited side input. There exist single tables valid for all integer b≥1 with common recovery error 1−1/q and
    (1−1/q) max(0,u−3)/L ≤ G(b) ≤ min(1,(u+4)/L),
    u = min(L,max(0,floor(log₄(b/R)))).
In particular if log b / log log₂ n tends to γ≥0 along the sequence, the limiting detectable fraction of the recovery error is min(γ,1). All logarithms in a ratio use the same base.

Label i is an m_L-bit string. Draw j uniformly from 1 through L. At level j fix one base permutation of the n_j prefixes. Partition its order into parents of size c_j with children of size f_j. Apply a uniform invertible affine permutation over the field of n_j elements. For a resulting prefix block B, lift to the full space by making one block for each suffix z:
    { (x,z ⊕ T x) : x∈B }.
Here T is a uniform binary Toeplitz matrix with m_L−m_j rows and m_j columns, one independent fair bit per diagonal, common to both partitions. No matrix is needed for zero rows. This partitions all strings because z is determined by the label. The seed consists of j, the affine map and T, independent of the label. The fine record gives the seed and lifted child, the coarse record the seed and lifted parent.

## PF2007B · PROVED · Pair law and energy
For a nonzero binary vector v, Tv is uniform. Indeed choose the first nonzero input coordinate l. Row s uses a fresh diagonal bit indexed by s−l with coefficient one, while the other terms use smaller indices. Thus the linear system is surjective by successive solution. This also holds for every initial segment of rows.

Let P=n_j and H=n/P. Two different strings in the same prefix fiber never share a block. For different prefixes the probability of sharing a block of size k at this scale is (k−1)/[(P−1)H]. The first factor (k−1)/(P−1) follows from affine double transitivity, the remaining 1/H from the required suffix difference. This is not full pair balance.

For a strategy on k-blocks use conditional Choi matrices J_i, average J₀, D_i=J_i−J₀ as in 2006B. For x_i=D_i ξ the uniform block average still has second moment at most A/k, A=Σ||x_i||²/n. In the expansion all cross-fiber terms have equal coefficient and their sum is −Σ_F ||Σ_{i∈F}x_i||² over fibers F since Σ_i x_i=0. The diagonal contribution is A/k. The Cauchy–Schwarz argument of 2006B therefore yields
    Σ_i D_i²/n ≤ (a/k) J₀
for output dimension a, independently of the side dimension.

## PF2007C · PROVED · Correcting the excluded fibers
Transfer this strategy to r-blocks on a different level whose prefix count and fiber size are now P,H. Write Π for averaging over the fiber of each index, α=(r−1)/(P−1)≤1/2. Put
    D' = (I−αΠ)^(−1)D = D + αΠD/(1−α).
These deviations still sum to zero and have zero output partial trace. On observing C form B=J₀+Σ_{l∈C}D'_l. Conditional on i, the other selected terms have mean −α(ΠD')_i by B's pair law. Thus the mean is exactly J_i. For any ξ the sum of ||D'_l ξ||² is at most four times that for D by orthogonal projection in the index coordinate. The variance, after subtracting the conditional mean of the other terms, is bounded on ξ by
    (r−1)²/[(P−1)H] Σ_l ||D'_l ξ||² ≤ (8ar²/k) ⟨ξ,J₀ξ⟩.
Hence the marginal, mean and variance hypotheses of 2006C–D all hold. The positive-part normalization there gives a valid channel with half trace error ≤min(1,√β+β) on arbitrary entangled inputs, β=√2 a² r/√k. No label is used in implementing this correction.

## PF2007D · PROVED · Simultaneous projected intersections
Choose the base permutations independently uniformly. For j≤t the projection of a level-j block to m_t bits has the same size and form with truncated z,T. At most n_t^4 descriptions per level and block type suffice: n_j² affine choices, at most n_t Toeplitz choices (at most m_t diagonal bits), and at most n_t block choices including z. For levels i<j compare projected blocks at t=j. For fixed descriptions the earlier block is independent of the later uniform subset of n_j points. Both sizes are ≤n_j^(1/8). The probability of overlap at least 20 is ≤n_j^(−15) by sampling without replacement as in 2005E. Counting both parent-child orders and earlier levels gives failure probability at most Σ_{j=2}^L 2j n_j^(−7)<1 (use n_j≥2^j). Here descriptions specify permutation positions, not block members. Fix a successful table.

At every t≥j further projection down to level j is injective on each of these blocks, so their intersection cannot be larger at t. At equal levels the child-to-parent size ratio is 1/q regardless of seeds. Thus any projected parent and any projected child of levels ≤t intersect in at most fraction 1/q of the parent since the smallest parent has size q⁴. At t=L the membership game and uniform-child return of 2005E give exact common error 1−1/q.

## PF2007E · PROVED · Matching game and upper bound
For each t=1,...,L take uniform labels. The action names a projected child of any level ≤t at prefix length m_t. Score one if the true prefix belongs to it. There are at most t n_t^4≤n_t^5 actions, encodable by 5m_t classical bits or orthogonal qubits. At every level ≤t the fine record scores one. Given a coarse record the true projected label is uniform in its projected parent, so D bounds its value by 1/q. This witness requires no side input. At later levels the optimal gap is nonnegative by restriction. The same game is used throughout and the decoder may optimize separately for each public level. Therefore G(5m_t)≥(1−1/q)t/L. For u≥4 choose t=u−3, so 5m_t=40·4^(u−3)R≤b. This proves the lower bound even without coherent encoding.

For the upper bound take a=2^b. By C the telescoping inequality of 2006E holds with
    log₂ β_j=(1+R)/2+2b−4^(j−1)R.
If u+4≥L use G≤1. Otherwise b<4^(u+1)R. For j≥u+4 we have 2b<4^(j−1)R/8 and (1+R)/2≤4^(j−1)R/8. Thus β_j≤2^(−3·4^(j−1)R/4). In particular √β_j+β_j≤2^(−j) for j≥4, R≥5. Charge the first level and all earlier comparisons at one each, and the remaining geometric sum at most one. This proves the upper bound in A. Since log log₂ n= L log 4 + log(8R) and log R=o(L), the limit follows by squeezing.

## PF2007F · PROVED · Inverse cost and scope
For fixed 0<τ<1 let b_min be the least integer budget with supremal gap ≥τ(1−1/q). Then for sufficiently large L,
    log₄(b_min/R)=τL+O(1).
Indeed the upper bound on G forces u≥τ(1−1/q)L−4≥τL−5 because q≥L. The witness at t=ceil(τL) needs at most 40·4^t R qubits. Equivalently b_min is within constant factors of R^(1−τ)(log₂ n)^τ. This is a statement about a constructed sequence with public partitions and free local processing. The leading exponent agrees for classical messages without side input and coherent messages with arbitrary side input. Constant factors, optimal finite codes and the original unstructured affine tables remain unresolved. This is a classical information obstruction, not a quantum uncertainty law for electron observables.

## PF2007G · NUMERICAL · Controls
[Exact enumeration](checks/control.py) checks binary matrix images, a fiber correction, the budget brackets and geometric tail inequalities. [Output](experiments/control.txt) is not an explicit construction of the large tables.
