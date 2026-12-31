# What can local spectra certify?

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DL](NEIGHBOR.md) through a substochastic routing certificate rather than a nearest projection algorithm. The first arithmetic check rejected the proposed .0015 margin. The [replay](checks/spectral_lifts.py) checks .0013 and seven exact instances of the separation below. [Output](experiments/spectral_lifts.txt). Priority OPEN.

## AP1827DM · PROVED · Local upper test
Use DK's setting, including its partition, and write x_i ≥ y_i ≥ z_i ≥ w_i for the local eigenvalues of R. Define sums divided by N, using active sites for the first three and the remaining sites for the last.

    U = Σ(1−x_i)/N,   V = Σ(y_i−1/2)²/N,
    Z = Σ(z_i+w_i)/N,   D = Σ Tr(I−R_ii)/N.

Then

    √J < 93/125 + 8√U + 4√(V+U+Z+D) + √(10D).

In particular a premium requires the last three terms together to exceed .0013. This is a sufficient exclusion near one family, not a tight global estimate.

### Incomplete routing
DK still holds when the row and column sums of squared moduli are at most one. In DJ let r_i be the outgoing sum. The off-site nominal M₀ charge at i decreases by at least (1−r_i)αS since the ordinary price is nonnegative and the tilted C mass is at least one. Here α=43/25 and S is DH's summed squared unit. In the savings calculation the constant decreases by (1−r_i)λS, λ=.16, while the subtracted endpoint losses can only decrease in magnitude by both sum conditions. Thus the missing charge covers the lost saving. The incident label bound in DK likewise uses only upper sums. The same argument handles no edges. Separating the local error from the correction error in DK gives an active contribution at most 2√(U+Y)+6√U, where Y is the sum of squared secondary lift errors divided by N and u_i is the leading eigenvector.

### Canonical trial
Choose orthonormal leading eigenvectors u_i,v_i on each site. Write P for projection onto the active v family and C for the compression of R to it. Set the nominal secondary vector at i to

    b_i = v_i + 2 Σ_{j≠i} v_j C_ji.

The squared off-diagonal weights in either direction sum to at most 4y_i(1−y_i)≤1 by C²≤C. Since K=I−R kills Rv_i,

    N Y = Σ ||K b_i||² ≤ Σ ||b_i−2Rv_i||²
        = 4NV + 4 Tr(C−C²).

The second term before multiplication by four is the squared norm of the block from P to its complement. Into the leading u and remaining-copy spaces it is at most N(U+D) by using −K for the off-diagonal block. Into the bottom two active eigenspaces it is at most NZ by using R. The remaining-copy error of DK is at most D. Triangle gives the bound. One may retain Tr(C−C²)/N instead of U+Z+D when connections are available.

## AP1827DN · PROVED · Identical local blocks, unbounded residual ratio
Fix the local eigenframe. Minimize Y over all DK routings with row and column squared masses one, keeping this frame. Even knowing every local compression exactly cannot approximate that minimum within a universal multiplicative factor.

Let n be divisible by four and δ in (0,1/4) rational with nδ integral. Set y=1/2−δ. Fully miss the remaining copies and all active u. The other active orbitals are v,g,h. Both constructions below have active diagonal block diag(1,y,δ,0), and use n/2 additional missed dimensions, hence the prescribed rank.

1. On the v and g families take independent Fourier projections of ranks ny and nδ. Any subset of columns of the normalized discrete Fourier matrix gives the required constant diagonal by equal entry moduli. In particular C is a projection. For any unit off-site v combination t, the squared error of v_i+t is at least (√(1−y)−√y)². Indeed the minimum eigenvalue of K on the two-vector plane need not suffice, but projection onto the unit vector K v_i/√(1−y) gives this bound since the off-site part of K v_i has norm √(y(1−y)). Equality holds for t=(C v_i−y v_i)/√(y(1−y)), using the natural embedding. These choices simultaneously have both squared sums one by Hermiticity. The minimum per active site is 1−2√(y(1−y)).
2. Partition the active sites into pairs. Let p_j be their normalized v sums and q_j the corresponding g sums. Miss the orthonormal vectors √(1−2δ)p_j+√(2δ)q_{j+1}, cyclically. Distinct adjacent pairs ensure zero on-site v,g cross entries. Now C=(1−2δ)Σ p_j p_j*. Each v_i+t has squared norm two, hence squared error at least 4δ. Choosing the paired v as t attains it simultaneously in every row and column.

Multiply both minima by n/N to obtain Y. The first per-site minimum is 4δ²/(1+√(1−4δ²)), between 2δ² and 4δ². The second is linear, giving an unbounded ratio as δ tends to zero, for example δ=1/n. The same obstruction to quadratic scaling persists with substochastic routing since the second construction still costs at least 2δ per site. The distinguishing quantity Tr(C−C²)/n is zero versus δ(1−2δ). These are residuals of a proof construction. No separation of attainable information follows without a separate operational comparison.
