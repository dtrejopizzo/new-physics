# CLOSED · Uniform obstruction for a free sea

## Record check

[751](../phase-751-background-budget/FINAL-MEMO.md) bounds the cost by mean occupation, which can diverge. Here exploit projection minors instead of pricing all survivors. [Search](bibliography/README.md) is incomplete. The [rational check](checks/sea.py) and [receipt](experiments/sea.txt) test examples only.

## SLO1 · PROVED · Uniform overlap

Use BGB1 with any gauge-invariant quasifree background independent of the one electron. For the two endpoint count laws at x=0 and y=±1, total variation satisfies

    TV ≤ min(q, 2q√(q+q²)).

All constants are independent of the number of outputs, background occupation, window and modes. Any finite bank may depend on q. Transmission is independent pure loss bounded by q. The bound also holds for mixtures of Slater backgrounds independent of the parameter with the same signal subspace and passive map.

### Reduction to a full projection

Grant common q and undo any downstream classical noise as an upper experiment. Restrict to the finite background span of BGB1. Diagonalizing its covariance gives independent occupation bits: Wick determinants give products for inclusions and inclusion-exclusion gives the bit probabilities, with off-diagonal normal ordered moments zero. Hence the state is a mixture of Slaters. Reveal the mixture index. Blindness is unchanged since only the signal contributes slopes.

Complete the measured orthonormal rows to a unitary on signal, relevant background and vacuum. The two endpoint signal vectors have equal coordinate moduli on measured rows by blindness. Their residuals therefore have equal norm. Choose a basis of the residual space giving equal moduli there too: in their span diagonalize the difference of the residual outer products, which has trace zero and rank at most two. Mix the positive and negative eigenvectors equally to zero the diagonal, or use any basis if the difference vanishes. Measure all added outputs with the same loss. Forgetting them returns the original experiment.

In these coordinates let P be the occupied background projection of rank n, and u either normalized endpoint vector orthogonal to P. The full input projection is P+uu*. The ideal occupied set has fixed size n+1 and inclusion probabilities det(P+uu*)_S by the Slater expansion. Thus the probability of seeing exactly S after loss is

    p_u(S)=q^m (1−q)^(n+1−m) det((P+uu*)_S),   m=|S|≤n+1.

Indeed, conditional on inclusion the remaining n+1−m particles must all be lost. Use 0<q<1, with endpoints trivial. The blank law B uses n and P instead. Its inclusion probabilities are det((qP)_S).

### A common subprobability · corrected 2026-12-28

Write d_i=P_ii and Z={i:d_i=0}. Rows of P on Z vanish. Any detected set touching Z has identical endpoint probabilities: two such indices force a zero minor, and one index i contributes |u_i|² times the complementary blank minor by expansion. Their total probability is q times the common signal weight on Z since two cannot occur.

Off Z and on blank support define

    D(S)=Σ_{i in S}|u_i|²/d_i,
    Y_u(S)=Σ_{i,j in S} conjugate(u_i) P_ij u_j/(d_i d_j).

The common comparison measure there is M(S)=(1−q)B(S)[1+D(S)]. Put M=0 on other sets off Z and use the actual common probabilities on sets touching Z. The original unit-mass claim is withdrawn. The mass is 1−q² Σ_{i outside Z}|u_i|² by blank inclusion probabilities. See [QSL1](../phase-753-quadratic-sea-law/FINAL-MEMO.md). The rank-one determinant identity gives p_u=(1−q)B[1+u_S* P_S^(-1) u_S] on blank support. For positive definite C=diag(d)^(-1/2) P_S diag(d)^(-1/2), C^(-1)≥2I−C by scalar spectral calculus. Consequently

    (M−p_u)_+ ≤ (1−q) B |Y_u−D|, since the inverse quadratic form is at least 2D−Y_u.

Singular blank minors require no inverse because M vanishes there off Z. The missing mass must be included in the comparison.

### Dimension-free cancellation

For i outside Z condition the blank on seeing i. The other inclusion minors have kernel qH with H=P−P_:i P_i:/d_i by the Schur determinant identity. H is a projection with zero row i. Set w_j=u_j/d_j outside Z and zero otherwise. For X_i=Σ_{j in S}P_ij w_j the conditional mean is

    u_i + q Σ_j P_ij w_j (d_j−|P_ij|²/d_i)
      = u_i − q Σ_j P_ij w_j |P_ij|²/d_i.

The first term comes from the certain index i. The cancellation uses Pu=0. The off-diagonal form Y_u−D uses X_i−u_i in row i.

Put A_i=Σ_{j outside Z}|P_ij|² |u_j|²/d_j. The squared mean of X_i−u_i is at most q² A_i by Cauchy–Schwarz since Σ_j |P_ij|⁴/(d_i² d_j)≤1 using |P_ij|²≤d_i d_j and Σ_j|P_ij|²=d_i (omit zero denominators). The conditional variance is at most q A_i: the covariance matrix of the random inclusion indicators is diag(qH_jj)−q²[|H_jk|²] by the two-point minors. The subtracted matrix is positive by the tensor Gram representation. Therefore

    E_B |Y_u−D| ≤ Σ_i q |u_i| √[(q+q²) A_i] ≤ q√(q+q²),

using inclusion probability qd_i and Σ_i A_i≤1 by the projection column identity. Use the corrected signed remainder argument in [QSL1](../phase-753-quadratic-sea-law/FINAL-MEMO.md) for the second TV bound. The first follows by revealing signal survival as in BGB1. Mixture averaging and record coarsening preserve both bounds.

## SLO2 · NO-GO · No linear recovery by growing the free sea

On the diameter, the law is the affine mixture of the two endpoints. Split off their pointwise minimum of mass 1−TV. On the residual branch reveal the endpoint label, a Bernoulli draw with weights (1±y)/2. The branch probability is independent of y and this experiment simulates the original one. Thus for |y|<1,

    I(y) ≤ min(q, μq², 2q√(q+q²))/(1−y²),

combining BGB1 and SLO1. Conditional score addition gives the per-trial ceiling under adaptive settings on fresh inputs. Uniformly on compact interior diameters I/q tends to zero even if occupation and bank size grow arbitrarily. The finite-aperture example BGB2 gives a quadratic lower order for optimal central information. The gap between powers 3/2 and 2 is unresolved. This is not a universal thermodynamic ceiling. Correlated signal preparation, genuinely interacting backgrounds outside Slater mixtures, paired states, and direct phase-sensitive means are not covered.

Next test whether the overlap estimate can be strengthened to quadratic Fisher order, or a family of increasingly diffuse projections violates that order.
