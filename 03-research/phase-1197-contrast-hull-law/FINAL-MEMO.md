# CLOSED · Gain geometry and the cost of radial calibration

## Record check

Reopen [1196-1](../phase-1196-causal-arc-optimum/FINAL-MEMO.md). Keep its loss flags and timing, changing the family of hidden multipliers. [1194](../phase-1194-adaptive-reference-law/FINAL-MEMO.md) supplied the polar score and the tangent pilot. [Screen](bibliography/) incomplete. The [rational check](checks/hull.py) tests special cases only.

## CHL1197A · PROVED · A classification for compact gain sets

Take N=Bm shots with m tending to infinity, B arbitrary, fixed independent flagged survival η>0. In each block an unknown common rotation multiplies an arbitrary sequence in a known nonempty compact set K of the closed complex unit disk. Write p_j for the resulting gains. Use the actual 1185 disk states at coherence p_j for pilots and xp_j for signals, with common unknown |x|≤1. There is no accessible record of the gains. Paths are exogenous. In particular attenuation acts on the encoded state before measurement. A detector that loses contrast only after a competing arm can intercept the signal need not satisfy this converse.

Let c be the distance from zero to the convex hull of K. For c>0 put d=√(1−c²) and

    L = 1+d   if K contains at least two points,
    L = 1     if K is a singleton,
    r₀ = min(1, L/[c√(c²+L²)]),
    S = √(1−c²r₀²)+1+Lr₀.

For minimax squared disk risk R with ideal retained quadratures and only classical history between shots,

    lim N R/4 = S²/(4ηc²).

For c=0 the unscaled minimax risk is exactly one for every N. Thus the hull distance alone suffices among nonsingleton sets but fails across the singleton boundary. For example K={3/5} and K={3/5,1} give limits 49/9 and 9 at η=1. This difference is a cost of an unknown radial response even with identical worst contrast.

### Geometry and converse

The convex hull is compact: affine dependence reduces any finite mixture in the plane to at most three atoms by sliding its weights until one vanishes. If it contains zero, independent draws from a zero-mean mixture make all effective states independent of x by affinity, proving the claim by antipodal targets.

Otherwise let z be the nearest point. Differentiating squared distance along segments gives Re(conjugate(z)p)≥c² throughout the hull. Rotate z with each block. The proof of 1196B needs only this supporting inequality, |p|≤1, and the corresponding bound |p−z|²≤|p|²−c² for segment means. In particular the sampling covariance cancellation still holds pointwise. This gives the nonsingleton upper bound with its original fractions since L=1+d simplifies r₀ to the 1196 radius.

If K is not a singleton, the segment from z to any distinct hull point has strictly increasing norm away from z by the same supporting inequality. Every v in an interval just above c is thus a mixture modulus. Choose the block rotation to put its mean at v exp(iθ), independently drawing from the mixture in each slot. Only the mean enters the averaged disk states. Apply [1195D](../phase-1195-paired-reference-normalization/FINAL-MEMO.md) to the effective unknown signal radius s=vr, reference radius v and their two angles. Its score bound divided by η and the limit v down to c give the stated lower envelope. In the singleton case v=c is known: omit the v derivative column, retaining the pilot angle column. This removes r√(1−c²)/c from the unsquared envelope. For either case maximizing √(1−c²r²)+1+Lr over r gives r₀ by concavity, with boundary values taken by continuity. One common angle across all blocks suffices for both lower bounds.

## CHL1197B · PROVED · Exact centering at known modulus

For a singleton write p for the unit direction in the block, so the two disk inputs are cp and cxp. We construct unbiased block estimates before final projection, since even a small per-block bias need not be negligible for unrestricted B. Take h=ceil(m^(3/4)) preliminary shots for each Cartesian coordinate of signal and pilot. For a mean along any axis use the mean of surviving bits, zero if none, divided by the probability of at least one survivor. This is unbiased. For n attempts and bit mean t, its variance is (1−t²)/(ηn)+o(1/n) uniformly and its centered even moments through order eight are O(n^(−k/2)) at order k. Indeed the low-count tail is exponentially small as in 1196B, and expansion of a centered k-th power leaves at most k/2 distinct indices. The known survival assumption is used here.

Normalize the preliminary signal estimate to a direction u. For the reference choose a uniformly rotated Cartesian frame before its preliminary pair of batches and normalize the resulting vector to v, using a uniform fallback at zero. All preliminary data are independent between arms. The angular error δ=arg(p/v) has a law independent of p by rotation and symmetric by reflection. In particular E|v−p|^k=O(h^(−k/2)) for k=2,4,8 by the normalization inequality at radius c. The preliminary measurements are counted.

Set H=√(1−c²r₀²), and use fractions a=H/S, b=1/S, f=r₀/S of the remaining block for signal along u,iu and pilot along iv, rounding within two. Combine signal means in this frame and divide by c to obtain Y. With final pilot mean t define

    Z₀=v(1+i t/c),    A=E(cos δ+sin²δ),    Z=Z₀/A.

A is a known design expectation, independent of the unknown phase. It tends to one with error O(1/h), hence is positive eventually. Conditional on v the pilot mean has expectation c sin δ. Multiplying Z₀ by conjugate(p) and averaging gives real part A and zero imaginary part by reflection. Consequently E Z=p and E Y=xp. The unprojected block estimate Y conjugate(Z) is exactly unbiased by independence.

The conditional mean error of Z₀ is v(1−cos δ), with squared norm expectation O(h^(−2))=o(1/m). The final bit variance thus gives m Var(Z)≤1/(ηc²f)+o(1). For the signal, the expected squared tangent component of xp along iu is O(1/h) even at x=0 by preliminary projection error. Hence m Var(Y)≤[(1−c²r²)/a+1/b]/(ηc²)+o(1). Independence gives the block product variance Var(Y) E|Z|²+r² Var(Z). Its scaled numerator is bounded by

    (1−c²r²)/a + 1/b + r²/f ≤ S².

Indeed this expression is affine in r², equal to S² at r₀, with zero slope at an interior optimum and nonnegative slope at a boundary optimum. Average over blocks and project once to prove A. The same moment bounds give fourth centered moment O(m^(−2)) for the block product: the pilot radial remainder uses the eighth preliminary moment and the estimates are uniformly bounded for large m. Thus the final projected error has fourth moment O(N^(−2)) by independence and centering before projection.

## CHL1197C · PROVED · Shrinking uncertainty in the gain

Fix 0<c<1 and K_N=[c,c+w_N] on the real axis, with w_N tending to zero. For √N w_N tending to zero the singleton limit holds. For √N w_N tending to infinity the nonsingleton limit holds. These statements allow m to grow arbitrarily slowly to infinity.

For the narrow case use B without modifying its nominal c. Along each history the conditional bit mean changes by at most w_N from a nominal value of modulus ≤c. The second moment under the nominal law of the conditional likelihood ratio is at most 1+w_N²/(1−c²) by direct summation over the two bits and the unchanged loss flag. Iterating bounds the full chi-square divergence by exp(Nw_N²/(1−c²))−1. Cauchy–Schwarz against the fourth moment in B changes risk by o(1/N), uniformly. The singleton is a submodel.

For the wider case the upper construction for the fixed set [c,1] applies. In the converse use a smooth squared bump for v scaled into the middle half of [c,c+w_N]. Its score cost is O(w_N^(−2))=o(N). Keep the signal radius prior fixed around cr with 0<r<1 and support strictly inside (0,c). All polar coefficients and derivatives remain bounded there. The same score argument passes to c as N grows, then localizes the signal radius and takes the supremum over r. This proves the two regimes without assuming the limits commute.

## Next decision · OPEN

At √N w_N tending to a finite positive constant neither endpoint proof fixes the minimax interpolation. Determine whether the optimal receiver allocates a positive fraction of radial pilots throughout this window. The law addresses state-level gains and ideal readout. No finite hardware, general uncertainty principle or priority claim follows.
