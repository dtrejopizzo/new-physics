# Sharp information envelope from two distinguishability caps
## Record check
[Design](DESIGN.md), [GS prior](bibliography/), [linear bound](../phase-2868-signal-price/LAW.md), [two-mode blocks](../phase-2773-coherence-price/LAW.md). Reopen 2868-7 with simultaneous caps. The midpoint formula is prior art. Exact optimality below is over arbitrary endpoint states subject to upper bounds. Numerical path slopes were chosen after trying different budgets.

## SE2869A · PROVED · Block inputs
Let ρ(y)=M+yH be the mixture with weights (1±y)/2 of two states, M their mean and H their half difference. Use |y|<1. Let J(y) denote symmetric logarithmic derivative information for y. On the support of M, M is faithful and the complement is killed by both endpoints by positivity. Use D=||H||₁ and

    J(0)=Σ_{i,j:m_i+m_j>0} 2|H_ij|²/(m_i+m_j)

in a midpoint eigenbasis, by SP2868C and the [known formula](bibliography/). In the gauge-invariant two-mode case assemble each endpoint with covariance C from vacuum det(I−C), one-particle block C−det(C)I in the occupation convention and double det C. Wick gives the double entry and subtracting its contribution from the one-body matrix gives the middle block. Average states before diagonalizing. Thus only the two-dimensional block needs a nontrivial rotation.

## SE2869B · PROVED · Sharp statement
Assume D≤d and J(0)≤j with caps in [0,1]. Put u=min(j,d), t=|y|. If u=0 information vanishes. Otherwise put a=max(u,2u/d−1). Then

    J(y) ≤ F(j,d,t) = u / [(1−t)(1+ta)].

This is the best possible uniform bound given those upper caps. Interchange endpoints for negative y. For a measurement let p be the midpoint law and r the outcome half difference divided by p, ignoring null events. Then |r|≤1, E r=0, E|r|≤d, E r²≤u and the information is E f(r), f(r)=r²/(1+tr). Conversely any such finite scalar law defines commuting endpoints p(1±r). The spectral measurement of the local logarithmic derivative attains J(y), so a scalar upper bound suffices.

## SE2869C · PROVED · Majorants
If a=u, take the quadratic polynomial Q interpolating f at −1 and tangent at u. For t>0,

    Q(r)−f(r)= t(r+1)(r−u)² / [(1−t)(1+tu)²(1+tr)].

This follows by multiplying through and evaluating at −1/t. Its quadratic coefficient in Q is positive, 1/[(1−t)(1+tu)²]. At t=0 use Q=r². Thus E Q is maximized at second moment u and mean zero.

Otherwise a=2u/d−1>u. Put k=(1+ta)⁻², A=ta²k, B=1/(1−t)−k. For r≥0 the tangent of r/(1+tr) at a gives f(r)≤kr²+Ar. For r=−s≤0 convexity of s/(1−ts) and the chord through zero and one give f(−s)≤ks²+Bs because k≤1/(1−t). Hence E f≤ku+(A+B)d/2 using the equal positive and negative first moments. All multipliers on the budgets are nonnegative.

## SE2869D · PROVED · Attainment and singular limit
Assign probabilities m, 1−m−m/a, m/a to −1,0,a with m=u/(1+a). These are nonnegative since a≥u. The mean is zero, second moment u and absolute moment 2m≤d. If a=u the middle weight vanishes. Otherwise 2m=d. The applicable majorant is tight on the support and direct summation gives B. At t>0 equality requires a local optimal measurement supported on the corresponding contact points with the positively priced moments saturated, which is also sufficient. At t=0 only attainment of the second moment is required.

A uniform bound proportional to D² alone fails: take commuting Bernoulli endpoints with occupation 0 and h>0. Then D=h and J(0)=h/(2−h). The midpoint occupation goes to zero. In contrast if all positive midpoint eigenvalues are ≥λ, A gives J(0)≤||H||HS²/λ. No fixed floor is assumed in B.

## SE2869E · PROVED · Adaptive budgets
For fixed t the envelope is nondecreasing and jointly concave in the upper caps by mixing the optimizing scalar laws with a visible branch flag. It increases in t since (1−t)(1+ta) decreases. For a per-command pair of uniform caps j,d, use the nuisance path v=.8, bias −γx with 0≤γ≤.4. With R=.35 the score price is

    max{(.8−γ)² F(j,d,(.8−γ)R), γ² F(j,d,.64+γR)}.

Apply SP2868C's history and product argument and SB2867E's prior to obtain risk ≥1/(100000·price+π²/R²). For only average caps one may instead use the maximum squared slope times F at the maximum label magnitude and apply Jensen. The maximum of two concave prices is not assumed concave.

## SE2869F · NUMERICAL · Conditional exclusions
The [check](checks/control.py) verifies 2100 rational witness cases and two sufficient exclusions. Uniform j=.0125 alone with γ=.288 gives risk above .00208785. Uniform j=.015 and d=.018 with γ=.315 gives above .00209254. The initial γ=.288 for the second case gave .001966286 to nine decimals rounded down, inconclusive. These are analytic nuisance paths, not fitted data. Both final bounds exceed .002021337. The certified receiver itself is outside these small midpoint caps: the single signed statistic at y=0 has incident derivative at least .035025 and second moment at most .060690 by CS2848C and affine interpolation between the standards bracketing zero. Cauchy gives midpoint information above .0202 even including heralding. The [output](experiments/control.txt) is a finite check, not the sharpness proof.

## SE2869G · OPEN · Physical gap
The commuting extremizers need not be compressions of the given electron pair. A useful next step is to bound J(0) from the spectral budget more tightly than D using the compressed background and aperture overlaps. No improved universal control threshold or experimental implementation follows here.
