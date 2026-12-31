# CLOSED · A homogeneous shared-counting certificate

## Record check

[Design](DESIGN.md), [screen](bibliography/), [prior normalized estimate](../phase-1216-balanced-row-obstruction/FINAL-MEMO.md), [matched hull](../phase-1212-matched-slater-reduction/FINAL-MEMO.md). Use the same matched complementary Slater pair, uniform equatorial electron, ideal passive blind measurement and unit-ball decoding. We put no spectral or signal-support condition on the frame. Passing the inequality below is sufficient for exclusion. It does not follow from blindness alone.

## SP1217A · PROVED · Frame test

Write the two normalized ancillary determinants in output coordinates as left wedges P_i, mixed coefficient matrices M_i (left rows, right columns) and right wedges Q_i, i=1,2. The signal columns s,t are unit on the two respective sides. Write

    p = Σ ||P_i||²,   q = Σ ||Q_i||²,   m = Σ ||M_i||_F² = 2−p−q.

For the left test let B_i=M_i transpose, a map from left coordinates to right coordinates. Define three Hermitian matrices on the left

    Z = B₁*B₁ − B₂*B₂,
    X = B₁*B₂ + B₂*B₁,
    Y = (B₁*B₂ − B₂*B₁)/i.

Let D be the sum over rows of Euclidean lengths of their three diagonal entries, and F the square root of the sum of the three squared Frobenius norms. Set g_L=min(m,D+F). For the right test use B_i=M_i (a common minus sign is immaterial) to obtain g_R. Then

    H ≤ [√(p(m+g_L)/2) + √(q(m+g_R)/2)] / 4.

Proof. For an unordered left pair j<k define u=s_j e_k−s_k e_j. Its mixed branch right vectors are B_i u. Contract the right singleton against t and use Cauchy–Schwarz as in BR1216A. The absolute interference sum on this side is bounded by half the square root of p times the sum of largest eigenvalues of the two-vector Gram matrices, with the sum inside the square root. Here the factor 1/2 is the branch mixture weight. The trace sum is m because M_i transpose annihilates conjugate(s) by column orthogonality and Σ uu*=I−conjugate(s)sᵀ. The eigenvalue gap is the length of the vector of u*Hu for H in (X,Y,Z).

The diagonal terms of those forms sum in length to at most D by the triangle inequality and Σ|s_j|²=1. The remaining terms sum in length to at most

    2 Σ_{j<k} |s_j s_k| √(Σ_H |H_jk|²) ≤ F,

since Σ_{j<k}|s_j s_k|²≤1/2 and the off-diagonal square sum is at most F²/2 by Hermiticity. The gap cannot exceed the trace. Repeat on the right and average the two bounds. No division by a small row probability is involved. A tighter implementation can retain the actual two off-diagonal sums. All bounds are dimension independent for finite banks.

## SP1217B · PROVED · Unsaturated, noncommuting splits with dark ports

On each side take a unit signal s supported on five bright rows, constant 1/√5. Let U be the remaining four orthonormal columns of the five-point Fourier matrix in frequency order 1,2,3,4. Append four dark rows and define the local ancillary isometry

    V = vertical stack of U/√2 and H₄/√2,

where H₄ is the normalized real four-by-four Hadamard matrix (tensor square of the two-point Fourier matrix). Use the same prescription on the right. Every row has equal squared weight on the first and last pair of columns. Half of each ancillary column norm squared is on rows with exactly zero signal.

In the incident ancillary basis take the equal mixture of determinants 12 and 34. Embed the four columns by L=V√K and R=V√(I−K) on the respective sides, with

    K = I/2 + ε J,    J Hermitian, ||J||≤1,    0≤ε≤1/10000.

This is an isometry orthogonal to the signals and extends to a unitary with empty inputs. At zero, each M_i is one half the product of V, the antisymmetric elementary matrix on its incident pair, and Vᵀ. Thus X=Y=0, Z is one quarter the difference of orthogonal rank-two projections, D=0 and F=1/2 on both sides. Here p=q=1/2 and m=1. The score bound is √6/8.

For the perturbation, each of L,R changes by operator norm at most ε by scalar rationalization of the square root (the sum of the two roots exceeds one). Since M_i=L J_i Rᵀ with pair skew matrix J_i of Frobenius norm √2, its Frobenius change is at most 2√2 ε≤3ε. Each M_i has Frobenius norm at most one as a sector of a unit vector. Each product B_i* B_j therefore changes by trace norm at most 6ε by telescoping. Each Hermitian matrix changes by trace norm at most 12ε. Thus D increases by at most 36ε using the absolute diagonal sum bound by trace norm, and F by at most 36ε. Each outer determinant squared norm is a principal two-by-two determinant of K or I−K with eigenvalues between 1/2±ε. Hence p,q≤1/2+3ε and m≤1+6ε. Substitution gives

    H² ≤ (1/2+3ε)(3/2+78ε)/8 < (51/100)(151/100)/8 < 1/9.

This uniform family includes strictly unsaturated splits. For example take J with diagonal blocks diag(1,−1)/4 and zero, cross block [[1,1],[0,1]]/4 and its adjoint. Its absolute row and column sums are at most 3/4. For ε>0 the first diagonal block of K is nonscalar, excluding relaxed equality by SM1214A. It does not commute with the cross block times its adjoint, so no rotations inside the two preparation planes can simultaneously diagonalize those blocks as required for an orthogonal two-family splitting.

## SP1217C · PROVED · The test need not rely on lost signal sensitivity

The same estimates apply if the bright and dark blocks of V have weights √(1−r),√r for any 0≤r≤1, since row balance and isometry persist. At ε=0 and r<1 there is nonzero interference. Choose two distinct bright left rows 0 and 1. The first pair determinant is nonzero since its Fourier columns have distinct frequencies. At least one mixed right component is nonzero because the first two bright columns each differ between these rows and s is constant. The two branches' right contributions lie in disjoint Fourier column spans on the bright block, so they cannot cancel identically. The signal t is nonzero throughout that block. By continuity a nonzero harmonic persists for sufficiently small positive ε at fixed r<1.

## OPEN

The test applies to a given frame and complementary pair. To certify an entire fixed receiver against arbitrary matched mixtures it must hold for every complementary pair, or the common spectral optimization of MR1212C must be used. Large diagonal differences may make g=m. A uniform matched bound over all frames, physical noise and priority remain open.
