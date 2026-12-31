# Distributed lifts and a batch leakage budget

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DI](RECIPROCAL.md) by replacing the matching with a weighted graph. A trial correction price 20/40 with saving .23 failed the subdivision test. With 20/62 the old .21 and 2.6 constants failed the orientation sign check. These failures concern certificates only. The final choices are post-inspection. [Exact check](checks/distributed.py), [output](experiments/distributed.txt). Priority OPEN.

## AP1827DJ · PROVED · Distributed routing
Keep DI's center, efficiency, active sites, padding and orthonormal local pairs u_i,v_i. Let H be any complex matrix with zero diagonal and squared moduli doubly stochastic. Join i,j if either directed entry is nonzero. Suppose the missed space contains, for each active i,

    u_i + z_i,     v_i + Σ_j H_ij v_j + t_i.

Both tails live on active sites outside i and its undirected neighborhood. They can overlap arbitrarily there. Suppose ||z_i||² ≤ 1/62. Then

    active mean < 6912/10000 + (3/25) mean_i ||t_i||².

In particular mean squared secondary leakage at most 1/40 implies padded J < 5/9. These are conditions on supplied vectors, with no independent rank assumption on their list. This enlarges the topology class of DI at a tighter first-tail budget.

### Proof
Use [DH](MATCHING-CYCLE.md) with DI's full reverse charges, replacing 31 by 62 in the base price. On graph edges use the six-row partner correction with all actual forward and reverse coefficients, including zero directions. Each directed donor's squared weights sum to one. Ordinary reverse majorization and the C savings are homogeneous in the corresponding coefficients. No orthogonality of H rows is required.

An error from correcting endpoint i of edge ij into k has three changed sites. The partner and flag changes at i give even particle-number change there, possibly zero but with nonzero occupation differences. Both j and k have odd change. Thus the correcting endpoint is unique. Of the two odd sites only j is adjacent to i, so even the edge is unique. The partner changes then determine the corrected transfer up to reversal as in DI. Consequently the penalty 10(1+t²)/62 in DH's angular variable t suffices. The replay deliberately uses twice this bound, also valid by positivity. No correction error enters a two-site term.

For λ=.16 and A=2.05 the six-row comparison passes on 100 terminal squares. Summing DH's directional savings with weights |H_ij|² uses row sums for donor terms and column sums for recipient terms. Keeping the recipient flag loss untilted gives the upper coefficients

    M−λS,   P+2AS,   Q,   L+4λ(2S+3R₂)

on 1,p²,q²,l² respectively, in DH notation.

On nonedges charge both directions by M₀ before expanding the two donor rows. The extra squared secondary cost per ||t_i||² is at most

    E = Σ_axes [α b²(1+2R) + m(e,w)]/(1+2C)²

after summing axes. Indeed with O the summed ordinary contribution and R₂ the real b² weight, s²≤1−4q² by the determinant bound on the second diagonal of I−4(G−I/2)². Hence the excess over the untilted price is at most (12αR₂−4O)q²≤2αR₂ since O≥αR₂ by the [audit](checks/shared_odds.py). Use the coordinates in [BW](FRAME.md). The ordinary cross term vanishes by local orthogonality even with the imaginary branch signs, which occur twice. The swapped rows have zero overlap on the imaginary axis. On the real axis their tilted overlap before scalar coefficients is (1+2q)l−(1−2q)l=4ql. Thus |l|≤1/2 bounds the extra cross cost by

    D |q| ||t_i||/√62,    D=4α|cb|/(1+2C)²

using the real-axis scalars. Charge (3/50)q² plus D²||t_i||²/[4·62·(3/50)]. The replay checks the resulting three orientation coefficients are negative, the constant below .6912 and the leakage coefficient below .12. Averaging gives the claim.

### Rank-compatible dense example
Split active sites into two equal blocks, each with two equal halves. In each block take H with off-diagonal blocks U and U* and zero diagonal blocks, U a normalized discrete Fourier matrix of half-block size. Then I+H has rank half the block size by H²=I and trace H=0. Choose one unit orbital in each block orthogonal to all local u,v. For sources in the opposite block take z_i equal to that orbital divided by √62. Take t_i equal to that same orbital times entry i of (I+H)x, with x supported on the source block. These second lifts have precisely the same row dependencies as I+H by projecting onto v and by the displayed factorization. The first lifts are independent modulo them by projection onto u. Thus the active missed rank is 3n/2 as required. Scale x in each positive eigenspace to attain the leakage budget. This realizes dense routing with coincident tails. The proof leaves open leakage into neighbors themselves, where corrections can meet two-site rows.
