# CLOSED · A dual test for the full frontier and a strict analytic bound

## Record check

[Design](DESIGN.md), [screen](bibliography/), [GF1274](../phase-1274-general-charge-frontier/FINAL-MEMO.md). Retain that calibration, sine density π, deadline α, c=1−α, v=αc/4, scaled phase excess budget ε and optimal normalized charge error V(ε). Use π_math below for the numerical circle constant. The reduction covers adaptive reporting with unrestricted coherent storage and a single classical charge report.

## DC1275A · PROVED · Exact dual without unknown report probabilities

Set b(q,t)=∂_q log w(q,t)=π'(q)/π(q)+4(t−q). For a GF1274 test g define

    L_g(q,t,h)=−2[∂_q g(q,t,h)+b(q,t)g(q,t,h)]−g(q,t,h)².
    D(λ,g)=E_{Q,S} min_{h real} { (h−S−cQ)²
                  + λ E_B L_g(Q,S+cQ+B,h) } − 4λε,

where B is independent N(0,c/4), λ≥0. Then

    V(ε)=sup_{λ≥0,g} D(λ,g).

The expectation uses the known input law alone. Every test provides a lower certificate. The pointwise minimand is continuous and coercive in h because L_g is bounded. Its infimum can be taken over rationals and approximated measurably by the first rational within a prescribed tolerance. The resulting squared errors have finite integral by comparison with h=S+cQ. Thus D is precisely the infimum over kernels of C+λ(E L_g−4ε). Weak duality follows immediately.

For the converse choose any real r<V(ε). If negative, λ=0 already gives a larger bound. Otherwise consider the closed kernel constraints C+λ(E L_g−4ε)≤r for every test and multiplier. The λ=0 constraint is compact in the joint-law topology by the tightness and disintegration argument of GF1274C. Every other constraint is closed by lower semicontinuity and bounded continuity of the averaged test. The intersection is empty, since arbitrarily large multipliers enforce the score budget. A finite list including λ=0 therefore has empty intersection.

In finite-dimensional Euclidean space form the upward hull of the vectors of these finitely many costs for all finite-C kernels. It is convex and closed: any convergent sequence of upper bounds bounds C by the zero-multiplier coordinate, so a subsequence of the joint laws converges and lower semicontinuity suffices. The constant vector r is outside. Strict separation by the normal from that point to its closest hull point gives nonnegative weights by upward closure, normalized to sum one. The weighted sum of costs has infimum strictly above r. Combine multipliers by their weighted mean and tests by the weights times their multipliers normalized by that mean. Concavity of L in g makes the combined cost at least the weighted sum. A zero mean simply gives C. This proves the dual formula even at ε=0 without assuming a dual maximizer.

For a feasible proposed K with finite score U, the gap C−D is the sum of the expected pointwise minimization slack and

    λ (4ε−I) + λ E[(U−g)²].

Indeed E L_g=I−E[(U−g)²] by the score definition. Thus a candidate and a sequence of tests certify optimality exactly when that total gap tends to zero. This statement does not assume that a single smooth test attains the supremum.

## DC1275B · PROVED · An explicit charge-phase inequality

For any finite-cost feasible kernel let Z=S+cQ, W=S−αT and R=H−Z. Then W is centered with variance v independent of (Q,T). The conditional score U satisfies E[U|Q,T]=0 by testing functions independent of h. The full score b+U has squared norm

    J+I,       J=4π_math²/D²+4,

using the sine density derivative and the variance of T−Q. Integration by parts with H−cQ−αT gives

    c = E[(R+W)(b+U)] = E[R(b+U)] + E[W U].

To justify the test, first truncate h and t continuously and use interior q cutoffs. Then remove truncations by finite second moments. The cutoff derivative term vanishes by Cauchy-Schwarz since a strip of width δ at the two ends has π-mass O(δ³) and cutoff slope O(1/δ). All score terms converge in L¹ by L² bounds. Applying Cauchy-Schwarz twice yields

    c ≤ √(C(J+I)) + √(v I).

Consequently the full adaptive optimum satisfies

    V(ε) ≥ max(0, c−√(αcε))² / (4π_math²/D² + 4 + 4ε).

This bound detects exactly the zero-error threshold ε=c/α. It is strictly below V throughout 0≤ε<c/α. Indeed a minimizing kernel exists. Equality there would require I=4ε, U=√(I/v) W (also true for I=0), and R a positive constant times b+U. Conditional on Q,S,H the independent innovation B in T=S+cQ+B has variance c/4. Its coefficient in b+U is 4−α√(I/v), strictly positive below threshold, whereas R is fixed. This contradiction proves strictness. The analytic inequality is a check on candidate curves, not the exact interior value.

## OPEN

Construct converging, numerically certified primal and dual values at a physically motivated interior budget. Physical storage and bandwidth costs are absent here. The [checks](checks/README.md) test algebra only. Priority remains open.
