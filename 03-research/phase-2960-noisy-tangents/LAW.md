# Singular readout on an attempted calibration block
## Record check
[Design](DESIGN.md), [screen](bibliography/), [heralds](../phase-2959-herald-tangents/LAW.md), [attempts](../phase-2957-attempted-records/LAW.md), [earlier triangular frame](../phase-2900-attempt-frame/LAW.md). Reopen 2959-7. The three-standard geometry discussed in 2957 already appears in AF2900B. Here four standards allow direct comparison with the strict ideal bound.

## NT2960A · CONDITIONAL · Interface
Use HT2959A,D on the faithful SF2764 aperture, interior target x in [−a,a]² and its four known corners, one independent attempted pair per label. Record the herald, uniform independent X/Y axes on success and a finite classical output. Allow an unknown fixed stochastic kernel on the occupation patterns for each axis pair. The kernel is common across labels, downstream of ideal counts, with no independent parameter input. Include independent detector nuisance variations as well as the original physical nuisance variations. Work on fixed support with positive recorded probabilities, removing structural zeros. No adaptive drift. The Holevo comparison grants access to the state before classical detection.

## NT2960B · PROVED · Exact rank and information
Let P(x)=b+Ax be the full attempted probability vector including the blank atom. This is affine by unnormalized injection and common linear readout. With X=x₁/a,Y=x₂/a and signed corners (i,j), let λ_ij=(1+iX+jY)/4. These weights reproduce the target and sum to one. In particular A is observed at population level by the signed corner sums Σ iP_ij/(4a) and Σ jP_ij/(4a). The exact fibres at fixed standards are intersections with x+ker A even when the kernel itself is unidentified: identical standard laws fix the entire affine map.

For componentwise squared norms weighted by reciprocal probabilities, the efficient Fisher quadratic form on h is

    min_U ‖Ah+Σ λ_j U_j‖²_{1/P(x)} + Σ ‖U_j‖²_{1/P_j},

where j now enumerates the four corners and U ranges over attainable joint nuisance variations of their probability vectors. This follows by differentiating the interpolation with fixed target for the nuisance part and adding independent centered score norms. A zero minimum forces each U_j=0 then Ah=0, and conversely. The minimum exists in the finite tangent image. Thus efficient rank equals rank A even for singular confusion. Invertibility of the detector on all patterns is unnecessary.

## NT2960C · PROVED · Quantitative bound
For a vector statistic R with mean slope B and covariance bounded above by cI on every label, write its centered empirical residual Z=R_target−Σ λ_j R_j, which already has zero mean. Its nuisance derivative with weights held fixed is zero and its target derivative is B. Its covariance is at most c(1+Σ λ_j²)I by independence. Pair any unit linear combination of Z with the efficient score along h. Cauchy–Schwarz and optimization of the combination give

    hᵀJ h ≥ ‖Bh‖²/[c(1+Σ λ_j²)] ≥ 4‖Bh‖²/(7c),

since Σ λ_j²=(1+X²+Y²)/4. This is per five attempts. The statistic at the true weights is a local certificate, not an estimator supplied with the target.

## NT2960D · PROVED · Continuum realization
Use [SS2734](../phase-2734-shared-sea/LAW.md) with reference +X, aligned incident axes, vacancy v≥1/64, matched window error e≤10⁻⁹ and actual injection herald. Use AR2957B swaps with contrasts κ_XX and κ_YX of absolute value ≥k. Construct R with first component four times the corrected product on XX, second four times that product on YX and zeros otherwise. Each component second moment is ≤4 since its axis pair has probability ≤1/4, and their product is zero. Take c=4.

Before the contrast factors the ideal unnormalized means are v(x₁,x₂): the two bilinear products vanish outside single occupancy on each arm, hence pull back through the additions to the vacuum sector. For truncated columns each local axis is a sum or difference of two creation-annihilation products with coefficients of unit modulus, changing by at most 4e in norm by CAR. The joint product changes by at most 8e, using unit operator norms. Each coordinate derivative of the injected state has trace norm ≤1 by diagonalizing the signed input derivative with trace norm one and using the trace-nonincreasing addition map. Thus the two by two slope perturbation has norm ≤16e, also bounded by 32e conservatively. Left multiplication by the two contrasts gives σ_min(B)≥k(v−32e). Therefore J≥k²(v−32e)² I/7. This uses the aligned reference and the two specified contrasts only.

## NT2960E · PROVED · Strictness under garbling
For every target direction, freeze the detector at its true value on the ideal least-favourable physical tangent. The noisy score along this allowed tangent is the conditional expectation of the ideal score given the retained record, by differentiating the parameter-independent channel on that tangent. Its squared norm cannot increase. Further minimization over detector variations can only decrease it. Thus J_noisy≤J_ideal. When B's rank test gives two, inversion reverses the ordering. The same attempted-state Holevo cost is unchanged by appending detector-only nuisance directions with zero state derivative and zero required response. [HT2959D](../phase-2959-herald-tangents/LAW.md) therefore gives

    C_H < tr(J_ideal⁻¹) ≤ tr(J_noisy⁻¹).

This is strict against the specified randomized count menu. If the detector itself senses a parameter or if only a coupled source-detector nuisance variation is allowed, the frozen-channel argument requires rechecking.

## NT2960F · NUMERICAL · One-bit example
Given local rail patterns a,b output a random sign of mean .98(a₁−a₂)(b₁−b₂), retaining the axes and herald separately. This is a two-row channel on sixteen patterns. It is swap covariant after sign correction and yields both required contrasts .98. [Rational replay](checks/control.py) and [output](experiments/control.txt) check all columns, interpolation identities on a finite grid and the analytic lower bound above .000033 per block. This centralized sign compression is not a locality test.

## NT2960G · NO-GO · Same output size, lost parameter
On the [ST2763F](../phase-2763-shared-tangents/LAW.md) isotropic continuum mixture use the same sign channel on XX alone and output fair signs otherwise. Joint success is independent of signal spinor by arm covariance. The XX mean is invariant under the incident X rotation by π acting simultaneously on the captured signal modes because U*P is scalar and the bath is invariant under joint rail rotations. This sends (x₁,x₂) to (x₁,−x₂). Affinity then removes x₂ entirely. The XX derivative in x₁ is nonzero by D. Thus the recorded law has exactly rank one despite the same alphabet and aperture. At x₁=0 the two endpoints ±a in x₂ give minimax squared risk at least a² at every sample size. This closes the fixed-channel rank question, not the calibration of contrast bounds or independent priority review.
