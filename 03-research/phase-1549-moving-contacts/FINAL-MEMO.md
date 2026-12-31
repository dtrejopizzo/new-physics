# CLOSED · A growing regularity threshold for exact competition
## Record check
[Screen](bibliography/). DERIVED. Reopen [1548 D](../phase-1548-contact-dual/FINAL-MEMO.md) with moving tests. The quotient test and growth exponents are post-design. Use its fixed finite H,D, 0<a≤π/2 and strict area slack. Write c=b/2, h=(log c/c)^(2/3). Denote the longitudinal component by u₀ to avoid confusion with h.

## MC1549A · PROVED · Statement and normalized localization
For every sufficiently large b, a feasible drive u=u₀ e+v with price at most the scalar minimum q and nonzero transverse part v must satisfy, for w=v/||v||₂,

    ||w'||∞² + Lip(w') ≥ C/h

for some C>0 depending on the fixed problem. Interpret the left side as infinite outside C¹ with Lipschitz derivative. This does not impose a lower bound on the unnormalized deviation. The proof is by contradiction along any sequence with h times the left side tending to zero. Put L=1+||w'||∞, N=Lip(w'). Thus h L²=o(1) and h N=o(1).

Keep the dual μ,ν,λ of 1548 A. Abbreviate the sampled cost by

    B_b(w)=∫|w|² d|μ|/H + ∫|w'|² |ν| dt/D.

From (1) there, B_b(w)+Q_b(w)/λ≤2(a−M)/||v||₂²≤a/(1−cos a). Also λ≤q_s(a+h)/(2h) by convexity. The synthesis of [1547 B](../phase-1547-turning-layer/FINAL-MEMO.md) with area a+h gives log λ≤−b I(r*)+O(bh): in that construction enlarge the fixed dilation constant so the slack absorbs the extra area. Consequently for some fixed C₁ the L² norm of w outside central duration r*+C₁h is O(c⁻⁷). This follows exactly as in 1547 C by mode splitting with ||w||₂=1, without needing a fixed derivative bound for the normalized sequence.

On either exterior interval (length bounded below), w and w' are uniformly o(h) and o(1), respectively. Indeed select two points in adjacent separated subintervals of length h at distance at least h and within 5h of any given point on one side. Their values are O(c⁻⁷/√h) by averaging. Taylor with derivative Lipschitz constant N bounds the derivative at the given point by O(c⁻⁷/h^(3/2)+hN), and its value by O(c⁻⁷/√h+h²N). These estimates extend any fixed multiple of h inward using Taylor once more. In particular every O(h) strip at either foot of F has these bounds.

## MC1549B · PROVED · Sampling after smoothing
Let d=K h with K a sufficiently large fixed constant. In physical unit time let F_d be the maximal envelope of central duration r*−4d, extended by zero. Let P be convolution on the line with 2k+2 identical normalized centered boxes of total support radius d/2, k=⌈log c⌉. For every real bounded g supported on that shorter slot with ||g||∞=O(c), one has uniformly

    ∫g = ∫ Pg dμ + ∫(Pg)' ν dt + O(c⁻¹⁰).                 (2)

Here and below bounds apply also to varying g. To verify this use x=2t−1. The smoothed support is in |x|≤r*−3d and the projection threshold is r=r*−d. The derivative estimates of 1547 B hold with the additional factor O(c), since differentiating distinct boxes costs at most (2k+2)/d each in x. The reciprocal separation is at least 2d. Hence projection onto ρ≤r² changes the test by O(c⁻¹⁴) in C¹, with K enlarged if necessary. Subtract the affine endpoint interpolant from the projection. Its size and the square root of the corrected price are at most exp(−c I(r)+O(log c)) by 1547 A and the polynomial norm bound. By the lower price bound in 1547 C, I(r)−I(r*)≥C₂ K h with C₂>0 independent of K, and λ≥q/a, the absolute spectral pairing divided by λ is at most a times the square root of the test price over q, smaller than c⁻¹⁰ for K sufficiently large. Apply the dual identity of 1548 A to this idle approximation. The bounded dual masses and unit-mass convolution prove (2).

Let σ and τ be the signs of μ and ν respectively on their variation measures. Applying (2) to F_d and using the dual norm budget gives

    ∫ P(H−σ F_d) d|μ| + ∫ P(D−τ F_d') |ν|dt = O(h),      (3)

where each sign is evaluated at the sampling point, held fixed throughout the convolution. Both terms are nonnegative, and A(r*)−A(r*−4d)=O(h). This joint budget handles wrong signs and corners without any convergence assumption on the microscopic contacts.

## MC1549C · PROVED · Moving quotient
Cut w off to the shorter slot by multiplying by a piecewise linear function rising from zero to one over d at each inner foot and equal to one in the middle. Denote the result by W, zero outside. By A, W differs from w by o(h) in sup norm and its derivative differs by o(1) almost everywhere. In particular |W|/F_d≤C₃ L inside, by integration from a foot and the cap H. Define g=|W|²/F_d inside and zero elsewhere. This is Lipschitz by the quotient rule and the ratio bound, and ||g||∞=O(L²)=O(c). For either choice of signs and almost every point,

    σ g ≤ |W|²/H + C₄ L²(H−σ F_d),
    τ g' ≤ |W'|²/D + C₄ L²(D−τ F_d').

For the first inequality use g=2Z·W−F_d|Z|² with Z=W/F_d. For the second use g'=2Z·W'−F_d'|Z|². Both follow by completing squares, with Z=0 off support. Average first in the boxes and then in the contact measures. Within convolution range W differs from w at the sampling point by O(h L)+o(h), and W' differs from w' there by O(h N)+o(1). For samples close to the physical endpoints use the zero extension and A. The integrated squared terms therefore differ from the sampled ones by o(1) by Cauchy–Schwarz and bounded B_b. Equations (2),(3) give

    ∫ |W|²/F_d ≤ B_b(w)+o(1),

since h L²→0. The left side is at least (1−o(1))/H because W retains unit norm asymptotically.

## MC1549D · PROVED · Closing the contradiction
Take a weak L² limit w₀ along a subsequence. Since F_d≤F, lower semicontinuity (first truncate the weight) gives ∫_J |w₀|²/F ≤ liminf B_b(w). The limit is supported in the central slot and has zero mean. By [1548 C](../phase-1548-contact-dual/FINAL-MEMO.md), the longitudinal profiles tend uniformly to F and the second-order endpoint form is weakly continuous by compactness of the primitive. Its clock argument applies to every finite weighted norm, including zero. Thus

    limsup B_b(w) ≤ [a/(π+a)] ∫_J |w₀|²/F.

This contradicts the positive lower bound in C even for w₀=0. The claimed positive constant follows since failure of every uniform threshold would supply a sequence with h(L²+N)→0. In particular, when ||w'||∞≤R and Lip(w')≤R², any successful nonzero deviation requires R at least a constant times (c/log c)^(1/3). This parameter measures normalized shape regularity, not an imposed Fourier cutoff.

## Decision
The proof does not eliminate variations at or above this growth scale. The remaining issue is whether microscopic sampling can evade actuator contact costs while keeping the required spectral concentration. No universal equality, physical hardware claim or priority assertion follows. All four gates OPEN.
