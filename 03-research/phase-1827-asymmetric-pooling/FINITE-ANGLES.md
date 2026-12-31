# Finite-angle stability for arbitrary partitions

## Record check

[Design](DESIGN.md), [GF](COHERENT-LEAKAGE.md), [FU](SPECTRAL-SPREAD.md), [FR](HYBRID-STABILITY.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). FU already handles vanishing intercopy mixing. Here the comparison is with the actual directional quantum information of any block design, allowing extensive mixing inside blocks. The ordering argument and partition corollary were developed after design. Priority OPEN.

## AP1827GH · PROVED · A bounded purification correction without a spectral floor

At the disk center use a unit direction. In a nominal block of n copies purify each lossy input by copying its occupation label to an ancilla. Apply the nominal passive unitary to physical modes. Call the resulting vector Ψ. Its derivative can be taken as ZΨ/2 with Z acting only on ancillas. Indeed the input score is a sum of intact Pauli swaps commuting with the null density. Transposition in the copied basis moves that action to the reference. Thus Z is even Hermitian with norm ≤ n. Physical loss precedes mixing and has fixed efficiency η=4/5.

Let L be the retained symmetric logarithmic derivative with zero kernel block. There is an even Hermitian H on discarded ports and ancillas such that

    ZΨ/2 = LΨ/2 + iHΨ,    ||H|| ≤ n(1+⌈log₂ r⌉)/2

for retained null rank r, including singular densities. The first vector has squared norm one quarter the actual nominal directional information.

Write Ψ=Σ √λ_i |i⟩|e_i⟩ over positive Schmidt values only, in homogeneous parity bases. Put z_ji=⟨e_j|Z|e_i⟩. Partial trace gives retained derivative entry ij equal to √(λ_i λ_j) z_ji. All rows and columns outside the support vanish. Therefore L_ij is twice this entry divided by λ_i+λ_j on the support. Comparing coefficients of |i⟩ gives the required K=iH on the environment Schmidt span,

    K_ji = [(λ_i−λ_j)/(λ_i+λ_j)] z_ji/2.

The complementary output component on e_i is the projection of Z e_i/2 outside that span. Complete by negative adjoint and zero complementary diagonal. The resulting skew operator preserves parity. Its off-diagonal block pair has norm ≤ n/2.

To bound the internal compression draw independent exponential clocks with rates λ_i. Integration of λ_i exp(−(λ_i+λ_j)t) gives the probability that i precedes j for distinct indices. Thus the bracket is the mean of the signed ordering matrix, zero on the diagonal. For every order, multiplying entries by these signs costs at most ⌈log₂ r⌉ in operator norm. Bisect the ordered list recursively. At any depth the cross rectangles together form a direct sum of off-diagonal pairs with opposite signs. Each pair has norm equal to the larger rectangle norm, at most the original matrix norm by compression. Every off-diagonal entry occurs at just one depth. Sum over depths and average. This proves the stated bound without reciprocal eigenvalues.

## AP1827GI · PROVED · Arbitrary angles, total squared sine cost

Partition N copies into independent nominal blocks of at most m copies, with arbitrary internal passive mixing. Let P₀ be the nominal retained projection, P any equal-rank retained projection on the same physical modes, and

    D = Tr P₀(I−P) = Σ sin² θ_i,
    d = 4m,    C = m(1+4m)/2.

Here θ_i are principal angles. With the [1825 normalization](../phase-1825-pooling-window/FINAL-MEMO.md) one has

    √J(P) ≤ √J(P₀) + 108 C √(d D/N) / η.

The same inequality holds for each square root directional information normalized by η√N. The bound can be capped by the input value one.

### Proof

Use nominal output coordinates. A unitary S mapping P₀ to P is obtained by rotating each principal plane through its angle (diagonalize P₀ P P₀ on ran P₀, pair each nontrivial eigenvector with its normalized orthogonal component in the target projection, and pair perpendicular remainders arbitrarily). Write S=exp(ih), identity on unused directions. Then ||h||_HS²=2Σ θ_i² ≤ 2(π/2)² D. Equivalently apply S* before nominal discard.

Sum GH's local generators to H. The paid derivatives are centered and orthogonal across blocks, giving total norm √F₀/2 for nominal directional information F₀. As in GF subtract the rotated experiment's discarded generator and a scalar phase. The additional root cost is at most twice the standard deviation of H−α_S(H). Its variance is bounded by the sum of squared commutator norms with the local purified vector projections, by the commuting projection inequality in GF.

For block j with physical projection Q_j, use GF's auxiliary unitary U matching S* on that block, now along exp(−ith). The local generating Hamiltonian has trace norm at most

    2√d ||h Q_j||_HS,

because the moving projection is exp(−ith)Q_j exp(ith), the two summands each have rank at most d and their Hilbert-Schmidt norms are bounded by ||h Q_j||_HS. Integrating GF's CAR commutator estimate gives ||α_{U*}(H)−H|| ≤ 12 C √d ||h Q_j||_HS. Since SU fixes the block pointwise the local projection commutator costs at most twice this. Summing squares and taking twice the root gives at most 48 C √d ||h||_HS. Use 48√2 π/2 <108. GH allows C since retained rank is at most 2^(4m). The two-direction claim follows by the Euclidean triangle inequality. Neither a maximum angle restriction nor a nonzero spectral floor was used.

## AP1827GJ · PROVED · A cut criterion for sustained gain

For any partition as above let A=Σ Q_j P Q_j and b=||P−A||_HS²/N. Choose P₀ on the largest rank(P) eigenvalues of A in block bases. Then Tr P₀P=Tr P₀A≥Tr PA=Tr A² by maximizing a linear sum of eigenvalues with weights in [0,1] of fixed sum. Hence D≤Nb. In particular

    √J(P) ≤ √J(P₀) + 135 m^(3/2)(1+4m) √b.

For fixed m this excludes any asymptotic excess over the corresponding block allocation frontier if b tends to zero. Even m growing with N is allowed when m⁵ b tends to zero. For example, changing o(N) principal planes through arbitrary angles from a fixed-size block bank costs o(1) in normalized root information by GI directly. Arbitrary extensive mixing inside each bank block is allowed.

For m=1, the [1819](../phase-1819-shared-disk/FINAL-MEMO.md) one-copy J maxima at ranks 0 through 4 are 0,0,25/72,5/6,1. Each is at most 5k/18 at rank k. Half budget gives 5/9, attained in the allocation with two thirds rank three and the rest zero for N divisible by three. Thus any gain ε>0 above 5/9 requires b ≥ [(√(5/9+ε)−√(5/9))/675]² for singleton cuts. This recovers the singleton limit with a conservative constant.

For larger blocks, replacing their frontier by 5/9 requires an independent block resource proof. In particular the cut criterion does not rule out repeated finite counterexamples. OPEN whether the affine bound 5k/18 per bank holds for two-copy banks of every retained rank k. This is the next test because variable ranks enter even at fixed global budget.

[Rational checks](checks/finite_angles.py) · [Output](experiments/finite_angles.txt). The finite ordering check includes equal weights and a relative weight of 10^(−60). The proof uses all finite spectra.
