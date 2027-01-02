# A guard obstruction with three freely tuned sidebands
## Record check
[Design](DESIGN.md), [screen](bibliography/), [guard probes](../phase-2825-guard-rigidity/LAW.md), [bank](../phase-2856-autonomous-bank/LAW.md), [pilots](../phase-2862-pilot-rank/LAW.md). Reopen 2862-7 using guard energy rather than assuming a weak direction. An exploratory degree-two Gram estimate lost too much in extrapolation. Only degree one is certified.

## GS2863A · CONDITIONAL · Class
Use the three-slot star with no other mixing during capture, fixed port b=3.5 across [0,3], blank memory, passive guards and common fixed terminal rotation on the dark pair. Keep the two balanced pilots of PR2862A. Let the complex two-vector command be the AB2856 gate g times a period-four polynomial a with indices −1,0,1 and unrestricted vector coefficients subject to global peak 31. Use the common pole τ=(1+β)/500 and gain 1+α within FD2851 bounds at aligned timing. Failure at zero shift excludes uniform matching over the timing set. Require the post-loss exterior HS norm ≤.000365 and independent .8 transmission. No full response-ball hypothesis on this rival.

## GS2863B · PROVED · Right guard
Use [X,q] of RI2859A before loss undoing terminal rotation, X'=−qd*, q'=Xd+cq, c=6.125, d the delivered drive. On [1,3] the field column is bq, so ||q||₂≤z=.000117. Passivity gives ||X||,|q|≤1. Since |d|≤32, q is 39-Lipschitz. On [1,2.5] average forward over .0004 to get |q|≤50z+.0002·39<.014. After 2.5 the zero command gives |d(t)|≤32 exp(−499(t−2.5)). Integrated drive beyond 3 is below 10⁻⁸. Since X ends at identity, ||X−I||≤32√2 z+10⁻⁸<.006 throughout [1,2.5]. Hence Z=X⁻¹ has norm ≤1.007 and derivative norm ≤.46 there.

## GS2863C · PROVED · Weighted guard test
Write s=(t−1)/1.5 on [1,2.5], w=s²(1−s)², p=1.5s(1−s)w. Then g≥1.5s(1−s) by the plateau and linear ramp. Put E²=∫p|a|²dt. Test τd'+d=(1+α)ga against wa, then substitute d=Z(q'−cq) and integrate by parts again. Both wa and its first derivative vanish at both ends. With H=wa−τ(wa)' obtain

    .999999 E² ≤ z [1.007 ||H'||₂ + (.46+1.007c)||H||₂].

Complex pairings use real parts. By D, ||H||₂≤(.413+3.32τ)E and ||H'||₂≤(3.32+35τ)E. Thus even on the unobserved central interval sup |a|≤190E<.137718. When E=0 the same conclusion follows from the Gram bound directly.

## GS2863D · NUMERICAL · Gram proof
Use basis exp(iπj(t−1.75)/2) with j=−1,0,1. Let G integrate the p-weighted products and A_r the unweighted products of derivatives of order r of the w-multiplied basis. The [check](checks/control.py) verifies I≤12000G and A₀,A₁,A₂ bounded respectively by .17G,11G,1200G by positive pivots. Apply componentwise and use √(3·12000)<190. For frequencies a,b the three product integrands after integration by parts, omitting their common exponential, are

    w²,
    w'²+(a²+b²)w²/2,
    w''²+2(a²+ab+b²)w'²+(a⁴+b⁴)w²/2.

These follow by expanding the derivatives and transferring derivatives of w² and w'² to the exponential. All boundary terms vanish. Symmetry removes sine terms. The script integrates degree-58 cosine series exactly using rational π within 10⁻⁴⁹ by Machin's identity (tangent addition yields tan(4 atan(1/5)−atan(1/239))=1 in the first quadrant). On |argument|≤2.4 the remainder is below 10⁻⁵⁶. For π between 3 and 4 the product polynomials and their π derivatives are bounded by 10⁶ using |w|≤1, |w'|≤12, |w''|≤26 and |a|,|b|≤2. Thus including phase error and length 1.5 each entry differs by less than 10⁻⁴¹ before rounding to 10⁻²². Even multiplying by 12000 and bounding operator norm by three times max entry costs below the subtracted 10⁻¹³ margin.

## GS2863E · PROVED · Central field
For a unit input supported on [0,1], bright amplitude stays at most one. The dark pair at 1 has norm at most ∫₀¹|d|≤1.000001 sup |a| by the normalized positive filter. Multiplying the three slots by [X(1),q(1)] adds at most .014 to this bound. To price expected total occupation we need the HS norm, not just the operator norm. The same integral proof holds in HS: each bright-state functional is a single row of norm at most one, so its outer product with d has HS norm at most |d|. The endpoint bright term likewise has rank one. After attenuation and adding exterior response, squared HS norm is below .019 by the [output](experiments/control.txt). Every fermionic incident covariance is a positive contraction by CAR. Hence the exclusive click probability is below .019, also with rejection.

## GS2863F · NO-GO · Pilot separation
Pool the 45000 independent standards and test exclusive frequency above .039. The reference mean is at least .060214 and at most .060690 by CS2848C. The rival mean is below .019. Variance of each empirical frequency is at most its mean divided by 45000. By Chebyshev the sum of errors is at most .080/(45000·.02²), so transcript total variation exceeds .9955. This holds after arbitrary allowed retuning of all three sidebands. At 47 ps the first harmonic is about 5.32 GHz. For this period grid matching requires at least index two, not necessarily that index itself. This does not preclude other statistics achieving similar estimation risk.

## GS2863G · OPEN · Boundary
The argument uses only the right guard. Test whether the left guard can constrain degree two without assuming an invertible beginning dark block. An unknown terminal contraction, extra port or independently changed gate would require another proof.
