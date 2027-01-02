# A different terminal plane under physical attenuation
## Record check
[Screen](bibliography/), [loss readout](../phase-2830-loss-readout/LAW.md), [weight identity](../phase-2829-terminal-loss/LAW.md), [tail](../phase-2812-tail-design/LAW.md), [pilots](../phase-2810-selective-storage/LAW.md). Reopen 2830-7 by varying the pair in the full clamped polynomial family. The 2830 bound covers only the previous two-row span.

## LP2831A · CONDITIONAL · Fixed resources
Keep LR2830A's 23601-slot bank, static carrier 11.8, port, independent .8 transmission, two counters, exterior guard cap 6.5 ppm, thermal interval and paid 43000/47000/10000 split. Allow a different terminal contraction. Test sharp midpoint Fisher information in incident coherence before calibration and worst squared displacement risk after calibration separately.

## LP2831B · PROVED · Best response for one fixed column
In real coefficients of the reflection-symmetric clamped basis let H be the full terminal cost metric .8(ΛG+J)/D from LR2830B before the tiny design pad. Write M for the .64-scaled midpoint compression before normalization and W for the two source overlap columns. For an H-orthonormal pair x,y, put m=xᵀMx and ℓ(y)=det([x,y]ᵀW). Then ideal midpoint information is

    .64² ℓ(y)² / [m+(1−2m)yᵀMy+2(xᵀMy)²+.64²ℓ(y)²/2].

This is LR2830D expanded in the pair. Let a=Hx and b=Mx. On x's H-orthogonal complement the denominator without the last term is the quadratic form of

    R=mH+(1−2m)M−abᵀ−baᵀ+2bbᵀ+aaᵀ.

The last three corrections involving a implement Rx=a. The restricted form is positive since 0<M<H: the sea is strictly positive on compactly supported nonzero profiles by Fourier analyticity, the midpoint covariance is a contraction before scaling and H≥.83G. The restricted expression includes m(1−yᵀMy)+(1−m)yᵀMy for unit y. Thus R is positive definite by splitting off x. For nonzero ℓ the optimizer is the normalized R inverse applied to its coefficient vector, by Cauchy and monotonicity of the ratio. It already lies in the required complement since ℓ(x)=0. This is a conditional optimizer, with no global convergence assertion.

## LP2831C · NUMERICAL · Search and rounding
[Solver](checks/search.py) starts with the H inverse applied to the first overlap vector, normalizes, updates twelve times, then takes one further best response as partner. Binary64 exploration at lengths 10,16,22,28,32 gave approximate ideal midpoint information .02720,.03026,.03141,.03197,.03219. The last failed the sufficient guard calculation (8.872 ppm). Select 28 after inspection. Multiply by 1.01 before rounding at 10⁻¹⁰ to give convenient Gram slack. The [integer lists](experiments/search.txt) are input to a separate [rational replay](checks/control.py). Append four coefficients to each by the two parity equations of TD2812B. The resulting plane is defined by these numbers, not by trusting the optimizer.

## LP2831D · PROVED · Physical feasibility
Normalize the two new raw columns by the positive inverse square root of H+10⁻⁹G restricted to their span, denoted H₊. The replay verifies H₊>I by row sums and G<2I. By TL2829B the actual terminal cost is at most H/τ. The derivative trace and G<2I give H<3I. To justify the pad use the raw Gram lower bound G>.1I checked below, so H≤30G. The exponential estimate 1−τ≤2 exp(−2aL)<10⁻¹² follows by the eighth Taylor term at 600. Consequently free row synthesis is passive before transmission. No condition H≤G is required.

The effective amplitude on raw normalized columns is .8. In the aperture metric the map relative to unit orthonormal columns has norm ≤.8/√.83<√.8. In raw coordinates it has norm ≤.8. Thus TD2812E's thermal sea bound with the actual raw moments applies, using the raw bound for the linear term and the aperture bound for the remainder. The same aperture bound prices the injection perturbation.

## LP2831E · NUMERICAL · Finite bank residual
Value, slope and curvature vanish at both ends before rotation. The derivative trace after rotation is below 100 and the unrotated raw column norm in direct sum is below 1.56. The second derivative direct-sum norm after rotation is below 772+2ω(10+1.56ω)+1.56ω²<1700 by the checked curvature form. Normalization cannot increase these joint bounds since H₊>I. The effective joint norm is at most .8·1.56<√2, so TD2812D's image allowances remain valid. Applying TD2812C–F gives combined error below 5.320 ppm, also bounding the exterior transfer. Endpoint state trace distance is below 4 ppm using the checked low occupation bound.

## LP2831F · PROVED · Separation
With d the squared determinant and p the sharp single mass, the signed count Fisher information at the sharp midpoint is at least

    (.64√(d−10⁻⁹)−2h)²/(p+10⁻⁹+h),   h=4·10⁻⁶.

This uses LR2830E's slope versus second moment inequality. LR2830D's profile rounding estimates remain valid by the raw coefficient and Gram checks. The [certificate](experiments/control.txt) exceeds .0319524, more than 1.05 times the .0302629 upper bound for arbitrary passive analysis in the old span. This proves a change of terminal subspace and strict local gain at the same physical transmission.

## LP2831G · NUMERICAL · Paid comparison
Apply LR2830F with the recomputed thermal allowance and mass below .062 before transfer. The replay verifies the paired pilot smoothing bound .014, signed replacement feasibility and a worst squared risk below .002330558. The earlier guarantee was .002462292. Ordering these upper bounds does not order actual minimax risks. The .002028031 target remains OPEN. Next test a global relaxation of the two-column problem to distinguish insufficient optimization from a limitation of the terminal family.
