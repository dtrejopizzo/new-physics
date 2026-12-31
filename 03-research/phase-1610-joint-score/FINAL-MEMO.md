# CLOSED · A finite price for a common phase standard
## Record check
[Screen](bibliography/). Reopen [1609](../phase-1609-shared-standard/FINAL-MEMO.md) with a matrix-weighted joint score. The nominal transmission, modest output shrinkage, score weights and prior were selected after inspecting bounds. The first scalar-radius and unsplit sector bounds overlapped. The earlier .110 operating point remains OPEN at finite budget. No priority claim.

## JS1610A · PROVED · Contract and attainable upper risk
Use 1609 A with nominal T=.080 instead of .110, common t in [.0795,.0805], x in [0,.0001], h in [0,x], η=.999, d=η−t−x. The same filled positive-band aperture and slew bounds of [1604 A](../phase-1604-finite-bell-risk/FINAL-MEMO.md) apply since the required coupling fraction decreases. Hold the setting fixed for both classes. Keep independent shots, a stationary unknown common angle φ on the first packet side and ideal readout after loss. Measure total squared error on the two complex unit disks. Write the four measured coordinates as y, target g=O y with O the two-plane rotation by −φ on each disk, and r=||y||.

At each of 100000 uses choose a signal or the standard of 1609 A. On standards the first packet is equatorial with known input phase and empty dots, and the second side supplies the fixed occupied and empty rows. No other standard or stored quantum ancilla crosses shots. On signals the separable class may choose any independent one-dot-electron-per-side separable loading and any joint POVM on the four returned modes. Pilot measurements may also be arbitrary. Choices may be randomized and depend on all earlier classical data. The converse even grants t,x,h to that class but not φ. The competing Bell procedure uses the same standard and a fixed allocation.

Use 1700 pilots per initial axis, then 11000 in quadrature, then 85600 Bell signal shots. Follow 1609 C with a₀=.0795, v₀=.0807, relative gain error ≤1/160. The centered pilot observations remain bounded by 10/9. With

    λ=1700 a₀²(7/11)²/[2(v₀+(10/9)a₀/3)],
    M_j=2 j!/λ^j+(22/7)^(2j) exp(−9λ/4),

the same wedge and scalar Bernstein argument bounds phase chord risk by P=v₀/(11000 T²)+M₃/18+2 M₁/160². Multiply the nominal signal vector average by b=.988 before angle correction and projection. In the notation of 1604 C, a=bL/G, independence and the rotation identity give

    risk ≤ 16b²V/(85600 G²)+2[(a−1)²+aP] < .02382.

This bound includes the full gain box. It does not assume the analyzer errors of 1605.

## JS1610B · PROVED · A weighted signal budget
Use c=3/2, R=4/5 and W=I−c yyᵀ for r≤R. Fix the admissible t=.0795 and allow any physical x,h there. A conditional signal outcome at fixed history has affine likelihood p₀(1+v·y). If p₀=0 it is identically zero. Otherwise ||v||≤1 by positivity on the Euclidean unit ball. Refining the signal by revealed pure product loads and local charge flags is valid by [1603 A,C](../phase-1603-coherent-loading/FINAL-MEMO.md). Coarsening cannot increase weighted score energy by conditional Jensen.

Outside the sector (1,1), at least one local output has dimension one. Each refined effect thus pulls back to a product of positive effects on the two incident qubits, since at a fixed product load the channel is local. Dividing each by its trace gives Bloch vectors of norm at most one. Their equatorial outer product has Frobenius norm ≤1. The incident correlation map of 1603 A is orthogonal times 1/√2, hence ||v||²≤1/2 here. No such product assumption is made inside (1,1).

For u=r², A=c(2−cu), and ||v||²≤m, each weighted contribution relative to the central unweighted trace contribution is at most

    ||Wv||²/[||v||²(1+v·y)]
       ≤ [1−(A/m)(v·y)²]/(1+v·y)
       ≤ F_m(u)=2/[1+√(1−m/A)].

Zero gradients contribute zero. The final inequality follows by maximizing the quadratic numerator divided by the linear denominator on (−1,1), since A>m. The function F is convex in u: m/A is increasing convex, and 2/(1+√(1−z)) is increasing convex for 0<z<1 by differentiation. Use its endpoint chord. At u=0 the upper factors for m=1/2 and 1 are 1.046 and 1.102, and at R² they are 1.097 and 1.252.

For clarity, split the longitudinal scalar f of 1603 C as l+g₁, where l=k²(1/b₂+1/b₀)/4 comes from double and empty charges with probabilities b₂,b₀, k=td. The single sector contributes g₁. Write u₁ and v₂ for the transverse and two-flip coefficients there. For endpoint factors F₀,F₁ the weighted central ceiling is half the maximum of

    F₀(l²+2lg₁+2lu₁)+F₁(g₁²+2g₁u₁+v₂),
    F₀·2lu₁+F₁(2g₁u₁+2v₂),
    F₁·4v₂.

Indeed terms containing l are exactly the terms outside (1,1) in the product longitudinal and single-flip sums, while double flips require both single sectors. The bilinear angular maximization of 1603 C still uses the same three corners. This proves a conditional signal bound S(u) given by linear interpolation of the two certified endpoint maxima, increasing either to at least .005 for the pilot comparison. The [interval check](checks/local.py) gives endpoints below .0050847 and .0054289.

## JS1610C · PROVED · Joint lower risk for adaptive allocations
In coordinates (y,φ), conditional signal scores have no phase component and pilot scores have no y component. First-side pilot single-charge mass is p=t+2h−2h(t+h)≥t by the empty-dot version of 1603 A. Its unnormalized Bloch vector has length t and rotates with φ. Other flags and the independent second side are phase blind. The perpendicular derivative argument of [1608 B](../phase-1608-loss-frontier/FINAL-MEMO.md) bounds arbitrary pilot information by t²/p≤t.

Use the four-dimensional ball r<R with density proportional to (1−r²/R²)^a, a=5, times uniform φ. Let β=1/4, J the common positive quarter-turn generator, and take the four-by-five field

    H = [O W, −β J O y/r].

Assign any bounded value to the last column at zero. For a data score s define D as the rowwise divergence of prior times H divided by prior. Integration by parts gives

    E[(estimate−g)·(H s+D)] = E[4−c r²+βr].

Indeed the right side contracts H with the derivative of g. The outer boundary vanishes, φ is periodic and the internal radius-ε surface term vanishes as ε³. Projection bounds the estimator. For arbitrary POVMs one can use conditional trace measures; on the prior support affine signal likelihoods dominate (1−R)p₀, and pilot scores have bounded second moment. Finite products justify score differentiation by conditioning. Policy kernels at fixed histories are independent of the unknown parameters.

The divergence is −O y/r times

    5cr + 2ar(1−cr²)/(R²−r²) + β.

Here div(yyᵀ)=5y and differentiating the phase column contributes −β O y/r. At each shot the weighted score energy is ≤S(r²) by B or by β²t≤.005 for a pilot. Conditional scores are martingale differences, so their energies add and cross terms with D vanish. Thus every allocation has worst risk at least

    [E(4−cr²+βr)]² / [100000 E S(r²)+E||D||²] > .02436.

No unbiasedness, predetermined pilot count or independence between allocation and past outcomes is needed. The standard must be the stated one. A different calibration input or an additional coherent reference changes the comparison.

## JS1610D · NUMERICAL · Scope
[Output](experiments/local.txt) uses the exact radial density of r²/R², proportional to u(1−u)^5. Polynomial expansion after removing up to two powers of (1−u) integrates every term by rational arithmetic. With phase column removed this same method gives only .023350 rounded down, insufficient for A. The paid comparison matters to the certificate. The gap is for a common retuned channel, not an optimization over detector transmission or a claim that reducing transmission improves absolute precision. Next test whether the separation survives general reference choices and nonideal analysis in a single device. Priority and all four gates remain OPEN.
