# CLOSED · Reference calibration can consume the entire local gain

## Record check

[368-1](../phase-368-passive-score/FINAL-MEMO.md) reopens by changing the reference occupation. [Search](bibliography/). Priority OPEN. The paired opposite-shift control and finite-risk path below are stress tests added after the threshold calculation.

## RFD1 · PROVED · Optimal local information with unknown offset

Use PSC3 with second occupation 1/2+δ and take the local point θ=δ=0, b interior. Strict input determinant margins permit a neighborhood. Write c=4b². In order θ,δ the complete two-port count information per copy is

    4/(1−c²) [1 c; c 1].

Indeed the derivatives for δ in PSC3 order are (−1,1,−1,1)/2. Both are orthogonal to the b score by complementary pairs. For every combination of these two tangents the symmetric score is diagonal in the port occupation basis: in the bonding basis the tangent has equal diagonals and real equal off-diagonals, and the two diagonal denominators in PSC1 coincide. Hence this entire block is a quantum upper bound in quadratic form, attained by the same counts. Unknown b cannot improve the bound calculated with b known, and orthogonality makes the same bound attainable with b unknown.

Allow n>0 target copies and m independent reference-only Bernoulli observations with mean 1/2+δ at cost one each. More generally let each calibration exposure provide information 4g for δ alone (g≥0, a specified classical experiment). The optimal efficient information is

    4n (n+gm)/(n+(1−c²)gm).

Add 4gm to the bottom diagonal and minimize the quadratic on (1,z) by completing the square. The upper bound also holds for joint measurements on independent target copies because the symmetric score for a fixed direction is the sum of the centered scores on the factors by the product derivative. For sequential choices on fresh copies with fixed total, conditional score orthogonality gives the same formula as an upper bound with expected counts.

## RFD2 · NO-GO · Equal-priced reference shots

Signal alone with N=n+m target shots yields 4N. For m>0 exceeding it requires exactly

    n(gc²−1) > (1−c²)gm.

This follows by clearing the positive denominator. Thus ordinary g=1 calibration never wins, and at m=0 the efficient information is exactly 4N. Even arbitrarily strong correlations short of the singular boundary do not rescue this local comparison. The result concerns one unknown offset shared by all preparations. It does not retract the known-mean risk comparison.

## RFD3 · PROVED · Finite-risk obstruction on a drifting family

Take the least favorable path δ=−c₀θ, b=b₀√(1−4θ²), c₀=4b₀², b₀=.45095 and |θ|≤3/100. Then .45<b≤.451 by squaring. The covariance deviations from half filling have norm at most b₀+.04 in a crude triangle estimate. For the actual transmission condition use the exact determinant lower bound

    η²/4 − η(1−c₀)|θ|/2 − c₀ θ² − b₀²(1−4θ²)
      = η²/4 − b₀² − η(1−c₀)|θ|/2 > 0

at η=.95 for particles and holes. This path permits joint variation of unknown parameters across the family, not temporal drift during one run.

In the occupation matrix of the central state multiply rows and columns by the square roots of 1+2θ for first mode occupied and 1−2θ otherwise. This is normalized and Gaussian by the exterior-power argument PSC1. The first mean shifts by θ, the second by −4b₀²θ by Wick, and the off-diagonal contracts by √(1−4θ²) as claimed. Its symmetric score is the classical first-bit score because differentiating each square root supplies half that score. Thus quantum Fisher information is exactly 1/(1/4−θ²). A reference bit contributes c₀²/(1/4−c₀²θ²), no larger. The PSC3 prior argument with a=.03 (10/a²+100000/(1/4−a²)<416666) now bounds worst-case risk below by 2.4 × 10⁻⁶ for 100000 copies even with full access and ordinary paid calibration (fixed allocations or fresh adaptive observations). The first-bit mean alone has worst-case risk at most 2.5 × 10⁻⁶. This precludes an order-unity minimax improvement on the enlarged nuisance family.

## RFD4 · PROVED · A matched differential control that survives common drift

In one aperture use two independent PSC3 blocks on four orthogonal sine modes, with opposite signal shifts θ and −θ, common δ and common b. This doubles the active pairs on both sides of the comparison. In the signal basis rotated by the balanced real two-mode transform the signal covariance has constant diagonal 1/2 and real coherence θ. Thus the target can also be read as a signed coherence in a specified basis. At the origin the two θ,δ cross entries cancel and both θ,b cross entries vanish. Four counts attain 8/(1−c²) efficient information versus 8 on the full two-mode signal by RFD1. This gain disappears as a guaranteed strict local gain if offsets are independent unrestricted nuisances per block: minimizing separately returns 4+4. Neither fixed diagonal in this basis nor this product embedding establishes equal physical time and energy marginals.

## OPEN

Price the differential control with nonidentical offsets and a finite shot budget, then test whether equal time and energy densities and a physically generated background can coexist with the required symmetry.
