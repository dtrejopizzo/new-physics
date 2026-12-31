# CLOSED · Two compatible scores can defeat square-root transfer

## Record check

[824](../phase-824-bayes-restriction/FINAL-MEMO.md) gives the risk identity. [825](../phase-825-uniform-bayes-stability/FINAL-MEMO.md) gives qualitative stability and [827](../phase-827-entangled-restriction/FINAL-MEMO.md) excludes faster than square-root decay. This tests the endpoint by separating scalar from operator moment matching. [Priority limitations](bibliography/). No novelty claim.

## MOT1 · PROVED · An obstruction robust to unbounded reporting ranges

Let H be complex polynomials of total degree at most three in real variables x,y with inner product ℓ(conjugate(p) q). Define ℓ on degrees through six by zero on any odd exponent, exchange symmetry and moments

    m00=1, m20=2, m40=8, m22=1, m60=300, m42=3/4.

This is positive definite. The even-even block on 1,x²,y² has Schur complement after 1 with diagonal 4 and off-diagonal −3. The odd-odd block is 1. The block on x,x³,xy² is

    [2   8   1  ]
    [8 300   3/4]
    [1  3/4  3/4]

with Schur complement diagonal 268,1/4 and off-diagonal −13/4, positive definite. Exchange gives the other block. Yet the Motzkin polynomial x⁴y²+x²y⁴+1−3x²y² is nonnegative by arithmetic-geometric mean and has ℓ value −1/2.

Write S for degree at most two. Define self-adjoint a,b on H by multiplication by x,y on S, completing each matrix by the adjoint cross block and zero on the complementary diagonal block. Symmetry on S follows from the inner product. The weighted trace cost below uses any density D strictly positive on S and zero on its complement. For a POVM T with real coordinates z=(z₁,z₂) put

    Q_D(T;a,b) = sum_i tr D ∫(z_i−a_i) T(dz) (z_i−a_i),   (a₁,a₂)=(a,b).

Then inf Q_D > 0, even allowing arbitrarily large bounded ranges varying with T.

Otherwise take a vanishing sequence. For each p in S and each i the integral of the effect quadratic form on z_i p−a_i p tends to zero since |p><p| ≤ constant times D. On the one-point compactification of the plane take a weakly convergent subsequence of matrix measures (bounded mass, finite dimension, compact metric space). The limit is positive and normalized. For the constant vector 1, the scalar second moments stay bounded by the error estimate and twice the squared norms of x,y with the elementary squared triangle inequality. Thus its scalar probability μ has no mass at infinity.

On the finite plane, testing the error with compactly supported nonnegative cutoffs shows that the limiting positive matrix density F with respect to its trace measure annihilates z_i p−a_i p almost everywhere. Use a finite basis and countable exhaustion. Iterating from 1 gives F(z)p=p(z)F(z)1 for all p through degree three. Consequently ∫|p(z)|² dμ ≤ ||p||², allowing lost mass at infinity. Equality holds through degree two: for each p in S the same bounded second moment argument applied to p gives tightness of its scalar measures. In particular ∫x²y² dμ=1, while ∫x⁴y² and ∫x²y⁴ are each at most 3/4. This violates pointwise Motzkin positivity. The argument permits sixth moments to escape.

## MOT2 · PROVED · Matching two layers by a commuting dilation

A preliminary three-degree truncation leaves a gap: commutation on S alone does not justify moving a middle pair of letters in a fourth moment. Use the following enlargement throughout the construction instead.

Extend ℓ to degree eight, setting total degree seven to zero and on homogeneous degree eight using a large positive multiple of uniform unit circle integration. The new degree-four homogeneous diagonal Gram block is that multiple times a positive definite matrix (a homogeneous polynomial vanishing on the circle vanishes everywhere). The old block is strictly positive and cross terms fixed, so a sufficiently large finite multiplier works by Schur complement. Retain both sign symmetries and exchange. Now use H of degree at most four and a,b multiplication on degree at most three completed as before. MOT1 still holds verbatim for S of degree at most two: only its action into degree three and the original norms enter, and every larger POVM compresses to the old space for those tests.

Choose D=(1−s)|1><1|+s P_S/6 for fixed sufficiently small s>0. Purify it to a unit vector Ω in H tensor C⁶ using its spectral decomposition. Lift a,b to the first factor, writing the same letters. Every monomial p through degree two acts on S by actual polynomial multiplication irrespective of order. Hence the Gram entries of p(a,b)Ω are scalar moments through degree four: for an eigenbasis of D in S average ℓ(conjugate(p) q |e|²) with its eigenweights. These moments have sign and exchange symmetry by invariance of D. Call the moments of x²,x⁴,x²y² respectively u,v,w. They tend to 2,8,1 as s decreases to zero.

Take each coordinate independently signed with magnitude either zero or sqrt(v/u). Give each coordinate nonzero probability u²/v and both nonzero probability wu²/v². The four occupancy probabilities at s=0 are 1/16 for both, 7/16 for each singleton and 1/16 for neither. Thus all remain positive for small fixed s. This nine-point law matches the Gram entries by substitution.

Map the six scalar monomials in the weighted grid space isometrically to p(a,b)Ω by Gram equality. Extend the isometry to all nine dimensions inside the 90-dimensional product. Transport coordinate multiplications to its range and extend by zero outside, obtaining commuting A,B. They agree with a,b on K=span{Ω,aΩ,bΩ}, since multiplying a linear polynomial stays within the matched list. Their expectations at Ω vanish. Their traces vanish by grid symmetry, and their compressions to K have trace zero since sign reflection preserves the linear polynomial space and negates the corresponding coordinate.

## MOT3 · NO-GO · A faithful circle with cubic suppression of separate loss

Let P project on Ω, Q on K minus its constant direction and R on the orthogonal complement of K. For 0<t<1 put

    W=(P+t²Q+t⁴R)/Z,    Z=1+2t²+87t⁴.
    Hθ=A cos θ+B sin θ,    δ=c t,
    ρθ=W+δ{W,Hθ}.

All traces are one by the preceding trace checks. Choose c=1/(36(1+||A||+||B||)). Since R Hθ P=0 and likewise in reverse, conjugating Hθ by W to powers ±1/2 costs at most 9(||A||+||B||)/t by summing the blocks. Congruence of the perturbation by W inverse square root therefore has norm at most 1/2. Every state is faithful. For uniform angle and cosine/sine targets the full scores are δA,δB by the anticommutator equation. Thus J(M)=0. The accessible algebra is the first factor. Its states identify the angle for small t: the first moments of a,b in the states have angular coefficient matrix divided by 2δ tending to u times identity by Gram matching and W→P.

Use δa,δb separately. By BRS1 their excess above full separate optima bounds L above by

    δ² t⁴/Z times tr R[(A−a)²+(B−b)²] = O(t⁶),

since the differences kill K. For any accessible common record, rescale reported coordinates by 1/δ. Its total excess over full optima is at least δ²/Z times Q_D of that rescaled record: retain only the positive P contribution in the full square identity, use agreement on Ω and trace out the purifying factor. MOT1 supplies a fixed strictly positive lower constant. This total excess minimized is L+J(N). Zero reporting bounds it above by δ²(||A||²+||B||²). Hence J(N) is of order t². L is strictly positive for sufficiently small t, since zero loss under faithful W would put both full scores in the accessible algebra by BRS1 and force J(N)=0.

Consequently J(N)/sqrt(L) tends to infinity. More generally no universal o(L^(1/3)) upper modulus works. The signal shrinks, and qualitative stability survives. Tensoring with an unchanged faithful type III spectator preserves all risks by the slicing argument in [827](../phase-827-entangled-restriction/FINAL-MEMO.md). This is a finite statistical obstruction, not a continuum electron realization.

## OPEN

Test longer moment hierarchies against every positive power. Higher matching requires genuine scalar quadrature beyond degree four while the accessible obstruction must remain intact. No claim of a sharp cubic relation, hardware advantage or priority.
