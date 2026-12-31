# CLOSED · Complete counts with distributed auxiliaries

## Record check

Reopen both [1183 routes](../phase-1183-hole-exposure-bound/FINAL-MEMO.md). Use the balanced disk, full refined counts and central deficit of [1182](../phase-1182-balanced-aperture-risk/FINAL-MEMO.md). The [screen](bibliography/) is preliminary. Constants below were selected after deriving the bounds. See [check](checks/) and [receipt](experiments/blocks.txt).

## BCD1184A · PROVED · Only active blocks pay

Condition on vacuum double transmission. Partition output ports into disjoint blocks b with projections P_b commuting with the filled projection F. Write r_b=rank P_b F and n_b for the count total. Each r_b is deterministic and n_b−r_b is nonnegative with sum two, since the pair lies in G=I−F and each filled orbital can be chosen within a block. Use the central count law w. Set

    R = E_w Σ_{b:n_b>r_b} r_b,     C = Pr_w{some n_b=r_b+2}.

For arbitrary finite filled supply and arbitrary empty ports,

    δ ≥ 1/[36(3+R)].

Use the matrix statistic of [1165A](../phase-1165-slater-variance-latency/FINAL-MEMO.md), summing its centered terms over active blocks only. Indeed given all totals, each inactive block contributes a fixed determinant independent of the remaining state. This follows by expanding the signal wedge in the block decomposition of G, with zero extra legs in that block. Its pattern probabilities factor out of both logical Gram matrices, including off-diagonal register entries. Its centered statistic has mean zero. Thus removing inactive terms preserves the pairing ≥1/6 in [1164B](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md).

For each diagonal coordinate X of the statistic, the variance of an inactive block is exactly v_b(X)=Tr P_b F X G X F, by applying the centered one-body operator to its determinant. These independent terms subtract Σ Pr(inactive b) v_b(X) from the full second moment. The full one-hole cost is at most Σ v_b(X) by the creation norm bound. The filled-sector cost summed over coordinates is ≤3c by the balanced head exchange calculation of 1182, c=1/2. Since Σ_X v_b(X)≤c r_b, the remaining second moment is ≤c(3+R). Weighted Cauchy–Schwarz as in 1165A gives the claim. In particular r_b≤1 suffices for R≤2, regardless of block number or size. The unbounded-exposure family of 1183C satisfies this condition.

## BCD1184B · PROVED · A separate collision bound

Even when every block has arbitrarily high filled rank,

    δ ≥ (1−12C)_+² /108.

For each block form an isometry from its unfilled space P_b G into the space indexed by local patterns of size r_b+1. Map a vector to the count amplitudes of its wedge with the local filled determinant. Norm preservation follows from orthogonality. Compose the direct sum of these maps with the six signal columns, obtaining an ordinary vacuum array. Measure its exterior square. For two distinct output blocks the virtual rows agree with the physical rows up to an ordering sign and the product of inactive determinant amplitudes: expand a simple wedge into the two assignments of its legs and extend linearly. Summing squared factors over inactive patterns gives one. Thus distinct-block contributions to the deficit agree exactly, including any register interference. Both arrays have collision probability C because the virtual isometry preserves each leg's block. This construction imposes no equivalence within collisions.

For the virtual array use the full centered statistic B of 1164B with zero auxiliaries. Its operator norm is ≤1 since there are two counts. For each pattern the register difference satisfies ||Δ||₁≤d+e=2w in that notation. Removing collisions therefore leaves pairing ≥1/6−2C. The remaining second moment is ≤3c by 1182 with no filled columns. Using ||B||²_op≤c||B||²_HS for traceless two by two matrices and Σ_distinct ||Δ||₁²/w≤4δ yields 1/6−2C≤√(3δ). This proves B. For example, splitting every signal column equally across m orthogonal replicas of the six-dimensional input gives C=1/m by exterior expansion. Each replica can then be mixed locally with any number of filled and empty ports. This example need not separate Alice from Bob.

## BCD1184C · PROVED · Imperfect partitions and finite risk

Allow a partition with

    e = Σ_{b≠d} ||P_b F P_d||²_HS ≤ 10^(−7).

Round the block diagonal compression T=Σ P_b F P_b at eigenvalue 1/2 to a projection F₀. Since Tr(T−T²)=e, the sum of absolute rounding errors is ≤2e. Thus F₀ has the same integer rank as F. Orthogonality of the off-block and rounding errors gives ||F−F₀||²_HS≤2e since min(t,1−t)²≤t(1−t). Rotate the entire array by the direct principal-plane rotation taking F to F₀. Specifically diagonalize F F₀ F on ran F, with eigenvalues cos²θ_j, and normalize the F₀ projections of eigenvectors. They are orthonormal, and their components orthogonal to F give mutually orthogonal rotation partners after normalization for nonzero angles. No angle is right since Σ sin²θ_j≤e. Act identically off these planes.

On either logical input with its filled determinant the rotation changes the norm-one output vector by ≤η=0.001. Indeed the skew generator has only off-diagonal F,G blocks. On the wedge the terms creating in F vanish, while terms removing different filled orbitals have orthogonal holes. Its squared norm on the vector is ≤Σ θ_j²≤4e by θ≤2 sin θ. Integrating the unitary orbit proves the bound independent of total supply.

For clarity, √δ changes by at most 2η. Stack the two register rows of each count as a vector Z, with squared norm D(d+e), D=2. The deficit is the sum of squared trace norms of

    (V*V−H*H)/(√(2D) ||Z||),

by equality in 1164B at balance, taking zero for absent rows. The numerator map is a trace-norm contraction on the outer product, by compressing onto the two diagonal blocks and subtracting (equivalently test against diag(−K,K) for contractions K). The map Z↦ZZ*/||Z|| is 2-Lipschitz into trace norm: for lengths a,b and unit overlap modulus u the squared distance is (a−b)²+4ab(1−u²), at most four times the squared vector distance. The same holds at zero. Summing by the triangle inequality in the direct sum of pattern norms and using Σ||Z−Z₀||²≤2Dη² proves the assertion.

Suppose the rounded array has R≤2 **or** C≤3/200. A or B gives √δ₀>0.074. Thus δ≥0.072²=81/15625. The condition can hold separately at every classical history, even with different partitions. For the original array on the 1182 sharp-sea aperture the unchanged 1182B prior and residual correction now give normalized worst disk risk >0.984959 against the forward receiver's <0.984856, at 100000 shots with half transmission per bank. No perturbation loss is multiplied by the shot count because we compared conditional information before applying the prior.

## Next decision · OPEN

The bounds allow both supplies to diverge but do not cover a dense single block with large occupied rank and frequent collisions. Determine whether a signal-dependent decomposition can handle that case or whether such mixing enables nearly optimal fixed measurements. This is a small theoretical separation under trusted controls. Hardware and priority remain open.
