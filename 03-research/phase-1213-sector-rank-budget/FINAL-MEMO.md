# CLOSED · A port budget for the matched Gaussian threshold

## Record check

[Design](DESIGN.md), [screen](bibliography/), [matching](../phase-1212-matched-slater-reduction/FINAL-MEMO.md), [sector relaxation](../phase-1210-vacuum-frame-reduction/FINAL-MEMO.md). Keep the ideal passive fixed-charge model with four ancillary inputs, one-body matrix I/2, arbitrary empty extensions, no hidden labels and every output individually blind. The score H is the uniform phase directional reward after optimal unit-ball decoding. This is an upper bound analysis, with no claim of priority.

## SR1213A · PROVED · Two-dimensional sector test

By MR1212B and convexity in the background it suffices for upper bounds to take an equal complementary Slater pair. Write V for the isometry whose two columns are these orthogonal determinants embedded in the output ancillary space. Partition by signal support as in VF1210A. Let V_n project those columns onto n particles on the left, and G_n=V_n* V_n for n=0,1,2. These positive two-by-two matrices sum to I. The charge-block trace norm bound of BN1209A gives

    4H ≤ F(G₀,G₁)+F(G₂,G₁),
    F(A,B) = sqrt(Tr AB + 2 sqrt(det A det B)).

Indeed the density block is V_n V_{n+1}*/2. By polar decomposition the nonzero singular values before division by two are those of √G_n √G_{n+1}, whose sum has the stated square by expanding the square of the sum of two singular values. This works for singular matrices too. The test is computable from K alone once the pair is specified. In the input determinant basis G₂ is the compression of the exterior square of K to the pair, since overlap of projected determinants is the determinant of projected overlaps. G₀ uses I−K. In particular the simultaneous off-diagonal entries agree because the two original occupied planes are orthogonal and the cross overlap is a two-by-two matrix negated on changing sides.

For any orthonormal basis of the two-column index space, let a_i,b_i,c_i denote diagonal entries of G₂,G₀,G₁ respectively. Then

    4H ≤ Σ_i (√a_i+√b_i)√c_i,       a_i+b_i+c_i=1.

Indeed rotate both columns by the same unitary before splitting each block into two rank-one terms and apply the trace triangle inequality. Rotated columns need not be Slaters. This is a bound on the original mixed state without releasing a physical branch label. Each term is at most 1/√2 by two scalar Cauchy inequalities. The side names may be exchanged.

## SR1213B · PROVED · One empty port cannot close the gap

If one outer Gram has rank at most one, choose its eigenbasis and call that Gram G₂. One term has a_i=0 and is at most 1/2. Hence

    H ≤ (1/2+1/√2)/4 = (1+√2)/8 < 1/3.

This bound holds for every complementary pair whenever one side receives at most two independent ancillary directions, because the exterior square of that side map has rank at most one. This rank condition depends only on the network. It therefore survives arbitrary matched convex Gaussian mixtures.

With at most seven total ports one side has at most three rows. One dimension there is occupied by its signal column and the ancillary columns are orthogonal to it, giving the required rank. The statement covers every assignment of silent rows and every independent randomization of networks by conditioning on the setting. In contrast BN1209B still achieves 1/3 by appending an unused empty port. Thus even with one extra vacuum port the coherent protocol beats the optimized matched Gaussian class by a factor at least 8/[3(1+√2)]. The upper bound is not asserted attainable. By the decoder variational formula of MR1212C the common reward operator satisfies λ₁+λ₂≤(1+√2)/4 for each such frame and decoder.

## SR1213C · PROVED · Quantitative exclusion for arbitrarily many ports

Let k₁≥k₂≥k₃≥k₄ be eigenvalues of K. The second largest eigenvalue of its exterior square is k₁k₃ by diagonalizing K. The smaller eigenvalue of G₂ is at most this number: its two-dimensional domain contains a unit vector perpendicular to a top eigenvector of the exterior square. Similarly the smaller eigenvalue of G₀ is at most (1−k₄)(1−k₂). Put

    r = min(k₁ k₃, (1−k₄)(1−k₂)).

Diagonalizing the corresponding Gram yields one term with a≤r. Since √(bc)≤(1−a)/2 and √(ac)≤√a,

    4H ≤ 1/√2 + 1/2 + √r.

In particular r≤1/64 excludes 1/3 uniformly since 1/√2 < 17/24 by squaring. This is a sufficient exclusion, not a threshold characterization. A stronger pair-specific test follows by using the actual smaller eigenvalue a and maximizing (√a+√b)√(1−a−b) over b. For 0≤a<1 the positive stationary root is √b=(√(8−7a)−√a)/4 from 2b+√(ab)=1−a. The derivative changes from positive to negative there. For a=1 the term vanishes.

## SR1213D · NO-GO · Rank alone stops at eight

The VF1210C example uses exactly three ancillary directions on each side plus the two signal directions, hence eight outputs after unitary completion. The left Gram has spectrum (1,1/2,1/2,0) because the first and third ancillary columns have identical left projection of squared norm 1/2 and the other projections are orthogonal of squared norm 1/2. In the complementary determinant pair basis G₂=G₀=I/4 and G₁=I/2 by the sector orthogonalities. Thus every column rotation gives the relaxed ceiling 1/(2√2). No optimization of these Gram trace bounds alone can exclude 1/3 in the eight-port class. [Common-frame obstruction](../phase-1211-minor-saturation-obstruction/FINAL-MEMO.md) still excludes attaining that ceiling.

## OPEN

Any matched Gaussian counterexample at eight ports must use a 4+4 partition with three active ancillary directions per side. For randomized protocols this condition applies to at least one component reaching the target. Analyze the shared determinants on that split, especially the example above. Necessity of at least two added ports does not imply sufficiency. Unequal channel noise, calibration and the global unrestricted vacuum comparison remain open.
