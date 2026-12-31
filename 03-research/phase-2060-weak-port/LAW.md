# Reallocating a weak counter and a continuum tail test
## Record check
[Design](DESIGN.md), [screen](bibliography/), [balanced comparison](../phase-2059-trine-cost/LAW.md), [weighted rows](../phase-2057-shared-triples/LAW.md), [counts](../phase-2055-clock-compression/LAW.md), [delay hull](../phase-2026-span-frontier/LAW.md), [matched risk](../phase-2053-matched-budget/LAW.md). The aggregate tail test, free lift and mass cutoffs were developed after design. Priority open.

## WP2060A · PROVED · Conditional information
Fix a point on IS2049C and freeze all controls. Use the rank-one count law CC2055A with b=.054, j=1−b. Retain two outputs and let the tail be all other counted labels. Under independent background B write z_i=(x_i−b)/(bj). Let D=1+Σ_ret t_i z_i, d=Σ_ret v_i z_i, S=d/D for excesses t and path derivatives v. Write u,w for tail excesses and derivatives, and I for retained information. Assume the full density relative to B is at least ρ>0. The conditional score of the tail is (w−uS)·z_tail/(D+u·z_tail). Its conditional mean vanishes by normalization. Therefore
    F−I = E_B [((w−uS)·z_tail)²/(D+u·z_tail)]
         ≤ E_B ‖w−uS‖²/(bjρ).
The bound uses independence and centered variance 1/(bj) under B. For one omitted bit the exact integrand after background averaging that bit is
    (w−uS)² D/[bj(D−u/j)(D+u/b)].
The effective lower denominator after removing bj is at least
    R(u)=ρ [1+u/(b(ρ+u/j))].
Indeed (D−u/j)(1+u/(bD)) increases with D≥ρ+u/j. Use R=ρ for a larger tail.

## WP2060B · PROVED · Comparison with the best pair
Suppose a physical two-port redesign multiplies both retained excesses and derivatives by 1/(1−a), with 0≤a<1. Assume positive redesigned masses. Its information I* obeys
    (1−a)I*−I=E_B [a d²/(D(D−a))] ≥ a E_B S².
Let L=.001278, below the attainable pointwise endpoint-pair information throughout the path by TC2059B,H. If
    ‖w‖²/L+‖u‖² ≤ a bj R,                                      (1)
then F≤(1−a)I*+aL. Indeed squared Cauchy bounds ‖w−uS‖² by the left side of (1) times L+S². Apply A and subtract the exact gain. With strict inequality the best pair strictly wins. More generally the positive excess over this convex comparison is at most
    max(0,(‖w‖²/L+‖u‖²)/(bjR)−a) (L+E_B S²).
This controls the optimized report itself, allowing all tail interactions in that report. Failing (1) does not certify a gain.

## WP2060C · PROVED · Pricing the retained pair with continuous delays
For the full parallel-arm class take ρ=1−.72/j by the capture contraction of SD2058A. At the retained clocks use the real four-vector v(d) of SF2026B (here d is delay). Let μ be a nonnegative measure on [0,1] and C a complex two-by-four matrix whose own-clock entries in each row are fixed to the two actual response coefficients. Minimize μ([0,1]) subject to
    C* C ≤ ∫ v(d)v(d)ᵀ dμ(d).
Call the minimum c. This is a convex problem by the block matrix with upper left integral, lower right identity and lower left C. The original network is feasible at mass one by contraction. Compactness of the mass-bounded moment hull and boundedness of C give attainment. At most eleven atoms suffice: at fixed positive mass take convex combinations in real symmetric dimension ten, eliminating affine dependencies until eleven remain. Compactness of this finite parametrization also includes limits of discrete approximations to continuous measures.
For c>0 divide the measure by c and C by √c. The Gram inequality gives a contraction on the four input vectors, well defined on their span even for singular Gram matrices. Complete it with background arms as in SF2026B. Thus a=1−c is achievable with the same fixed clocks for the entire parameter box. The converse follows by scaling down any realization amplifying the specified complex responses uniformly. This optimality concerns amplitudes with those fixed coefficients, not arbitrary equivalent count laws. If c=0 all retained responses vanish and any a<1 works. A strict version of (1) at a=1 then follows by continuity. This test permits arbitrary finite numbers of outputs and continuous delay support.

## WP2060D · PROVED · Explicit two-delay saving
Write a physical input-weighted row effect as m(I+xX+yY+zZ)/2 with x²+y²+z²=1 and r=√(x²+y²). Include unused rows if needed. ST2057A gives Σm=1 and Σm(x,y)=0. For a triangle using all mass omit row i. The remaining off-diagonal entry has modulus mr/2. The smallest positive completion cancelling it has trace mr by the determinant inequality, attained by equal diagonal entries. Thus retaining the actual two column products costs 1−m+mr and a=m(1−r). Normalize and implement by ST2057A. More generally with tail including unused rows the cost is the retained mass plus the length of the retained transverse vector sum. When the tail is just one row with m=1,r=0 there is no retained signal, as handled in C.

## WP2060E · PROVED · Uniform physical bounds
Take any two delays and arbitrary clocks. At a row write U,V for the responses to the two delays. TC2059D gives endpoint interpolation factors p,q with .978≤pq≤1.035, M=(p/q+q/p)/2≤1.0004, |D₀|=|p/q−q/p|/2≤.028. The squared norms and real mutual product lie in [.149,.243]: every unscaled real Gram entry is between .193429−.041 and .193435+.041 by TC2059H and interpolation. The imaginary product is bounded by .015 by the interpolated determinant. The diagonal contribution per unit mass is a convex average of squared norms. Summing the real cross terms uses Σmx=0 and Σm max(x,0)≤1/2. Thus total excess is at most .243+.094/2+.015 even when unused rows are added at arbitrary clocks. Take ρ=.67. For the omitted row
    max(0,.149−.243r) ≤ T=u/m ≤ .243(1+r)
by the complex product bound.

For |z|≤Z and r≤r₀ one can take |w|/m≤K with
    K=1.035 [max(.0092(1.029+r₀), .0092(1.001 Z+.028)+.017165 r₀) + .0008(.515+r₀)].
To verify this, differentiate the two interpolants using PR2035A endpoint Gram derivatives ±H,G,±E. For a normalized interpolant with probability l of the first endpoint, its squared-norm derivative is (2l−1)H+2l(1−l)G. The cross derivative is bilinear. Divide by pq. The G coefficient in absolute value is at most 1.029/2+r₀ from the two diagonal weights and the cross term. The remaining expression is separately affine in both interpolation probabilities. On equal endpoints its absolute value is at most |H|(M+|zD₀|+r₀). On opposite endpoints it is at most |H|(|D₀|+M Z)+|E|r₀. Use TC2059H. Signs of the imaginary term are immaterial.

## WP2060F · NO-GO · Excluded region
For any r≤r₀ and 0<m≤m₀, set Z=1 in E. It suffices to check at both T endpoints of E enlarged using r₀ that
    m₀(K²/L+T²) < (1−r₀) bj R(m₀T).
Indeed the right minus left is concave in T, and R(mT)/m decreases in m. This proves strict (1). Section H certifies the following sufficient upper limits on m.

| Maximum r | Maximum m |
|---|---|
| .05 | 1 |
| .10 | .8067 |
| .20 | .3051 |
| .40 | .0943 |
| .60 | .0375 |
| .80 | .0113 |
| .90 | .0046 |

For all r<1 a further sufficient condition is m≤.0565(1−r). In the opposite-endpoint branch use .0092·1.001 |z|+.017165 r≤.0195 by squared Cauchy, then T≤.486 and R≥ρ. These tests apply if any row qualifies. They cover genuine noncollinear triangles: take masses .3,.35,.35, first transverse vector (.2,0), others (−3/35,±1/2), and complete each with positive axial coordinate. Weighted transverse sum is zero and all three axial coordinates are nonzero. The effects are physical by D. The comparison is with the better of the redesigned pair and the endpoint comparator, not necessarily the original two retained ports.

## WP2060G · PROVED · Risk transfer and boundary
When (1) holds along the clean path for every allowed history-dependent action, the IS2049D direct envelope still bounds each conditional Fisher information by B. Score orthogonality and the MB2053C preparation bound therefore give the same risk converse under the original monitor and independent pilot assumptions. The pointwise pair choice is only an upper bound. No free calibration, distribution simulation or achievable global risk is inferred.
For an equatorial omitted row D gives zero saving. If u>0, w=0 and the retained score has positive variance, A gives a strictly positive deletion loss even at zero omitted derivative. This situation occurs at phase zero: take the balanced equatorial trine with one vector (1,0), the other two (−1/2,±√3/2), both delays at endpoints and all clocks zero. The real row has positive excess and zero derivative by evenness. The other two have opposite nonzero derivatives by PR2035A. Thus a small derivative alone cannot justify dropping a bit. Whether response-preserving changes of delays in C recover enough mass near this boundary remains open.

## WP2060H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). Exact rational comparisons on a ten-thousandth mass grid certify sufficient cutoffs, not physical optima. Synthetic tangents test the conditional and gain identities. Endpoint constants are inherited from [TC2059H](../phase-2059-trine-cost/checks/control.py). Independent priority review open. Next test the free-lift cost for noncollinear near-equatorial rows with distinct clocks.
