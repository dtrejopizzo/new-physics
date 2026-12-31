# A sharp slope law for an even phase pair
## Record check
[Design](DESIGN.md), [prior screen](bibliography/), [PQ2022](../phase-2022-partner-quadrature/LAW.md), [sea and gates](../phase-2020-equilibrium-capture/LAW.md). The vector extension, smooth approximation, stress margins and trial split were selected after the scalar construction. No priority claim.

## PS2023A · PROVED · Fixed experiment and exact decision variable
Use PQ2022's even signal fθ=(1−x²)(1+r exp(iθ)H(x))/√Z with H(x)=7x²−1, r=√3/2, Z=32/15. Consider ±θ with equal priors, 0<θ≤π/2. Keep the fixed sea, minimum-bandwidth gate, real converter and η=0.8. Its single signal click effect on the band is ηαI+γ|L〉〈L| with γ=0.72 and L real even strictly positive, as in PQ2022B. The retained record includes the click or no-click bit and any auxiliary quantum system, but no other signal mode.

Before the gate apply the energy-diagonal isometry f(x)↦f(x)v(x), where v is a common unit-vector path in a complex Hilbert space with norm Lipschitz constant ≤b, 0≤b≤π/2 in the scaled detuning. This includes a scalar phase exp(iφ(x)) with real b-Lipschitz φ, a controlled interaction with a fixed pure auxiliary, and purified mixed preparations satisfying the same speed promise. A scalar x-dependent phase counts toward speed, even when the auxiliary ray is constant. Operations after learning the bit can be arbitrary on the auxiliary. There is no assumption that all such isometries are realizable with local electronics.

Put dμ(t)=2L(t)(1−t²)dt on [0,1], m(t)=(v(t)+v(−t))/2 and
    A=∫m dμ,   B=∫H m dμ.
The unconditional auxiliary density is ∫|fθ(x)|² |v(x)〉〈v(x)| dx, identical for both signs. The unnormalized click block equals ηα times this density plus γ/Z times the outer product of A+r exp(iθ)B. Thus its difference between signs is
    Δ=(2γr sin θ/Z) i(BA*−AB*).
The no-click difference is −Δ. Here BA* denotes |B〉〈A|. The full record trace distance is ||Δ||₁, attained by measuring the positive difference projection in each block. Indeed the difference has trace zero across the two blocks, so its positive trace equals half its trace norm. Equal-prior success is (1+||Δ||₁)/2.

## PS2023B · PROVED · Sharp variational law with retained auxiliary
Define
    J_b=∫_{0≤u<t≤1} (H(t)−H(u)) sin(b(t−u)) dμ(u)dμ(t),
    G_b=2γr J_b/Z.
The maximum single-use record trace distance is exactly 2 G_b sin θ. It is attained with no auxiliary by φ(x)=b|x| or its negative. This also maximizes the absolute sine coefficient in a single signal count.

Proof. The unit path on the underlying real sphere travels through angle at most b|t−u|. To see this, the real angle satisfies the triangle inequality by decomposing two vectors along and perpendicular to a third and applying Cauchy–Schwarz. Subdivide into n equal intervals, each chord at most b|t−u|/n and angle at most twice the arcsine of half that chord. Let n tend to infinity. Apply separately on both half bands and average to obtain
    d=||m(t)−m(u)|| ≤ 2 sin(b(t−u)/2).
For a=m(t), h=m(u), the antisymmetric outer product ah*−ha* equals half the difference of the outer products of a−h and a+h in opposite orders. By the trace norm of rank-one operators and the parallelogram identity,
    ||ah*−ha*||₁ ≤ d ||a+h|| ≤ d√(4−d²) ≤ 2 sin(b(t−u)).
The last step uses monotonicity up to d=√2. Expand BA*−AB* on the ordered triangle. Its kernel is (H(t)−H(u))(ah*−ha*), with positive scalar weight inside. Integration proves the upper bound. For exp(ib|x|) every antisymmetric kernel equals 2i sin(b(t−u)) with the same orientation. This proves attainment. At b=0 every path is constant and the distance is zero.

## PS2023C · PROVED · All saturating paths
For b>0 and nonzero sine the optimizers in A are exactly
    v(x)=cos(b|x|)v₀+sin(b|x|)v₁,
where v₀,v₁ have unit norm and Re〈v₀,v₁〉=0. Necessity follows because the nonnegative scalar slack in B is continuous and its weighted integral must vanish. Thus the bounds on every interior pair saturate and extend by continuity to endpoints. For distinct points d is positive and saturation of the parallelogram step requires both averaged vectors to have norm one. Equality in averaging unit vectors forces v(t)=v(−t). Strict monotonicity up to √2 forces the real Gram kernel cos(b(t−u)). Set v₀=v(0), v₁=(v(1)−cos(b)v₀)/sin(b). The real Gram kernel gives orthonormality and zero residual after projection onto this real plane. Conversely the wedge kernel is sin(b(t−u)) times v₁v₀*−v₀v₁*. The latter has trace norm two: writing v₁=iλv₀+√(1−λ²)w for real λ and a complex orthogonal unit w, multiplication by i gives eigenvalues −λ±1 on the span, with the zero eigenvalue omitted in the collinear case. Thus the integral saturates. For scalar phases the only choices up to constant phase are the two signs of the folded ramp.

The actual xy² interaction of 2022 need not satisfy b=1 because y² can reach four. Its specific readout is compared separately in E. The theorem neither optimizes arbitrary multi-mode capture nor characterizes repeated coherent strategies.

## PS2023D · NUMERICAL · Certified slope-one value
[Exact arithmetic](checks/control.py) and [output](experiments/control.txt) give 0.0839<G₁<0.0841. Write K=√(2π)L and a+ib' and c+id for the integrals of K(x)(1−x²) exp(i|x|) times 1 and x², respectively. Then J₁=7(ad−b'c)/(2π). As in [PQ2022E](../phase-2022-partner-quadrature/LAW.md), the π interval and cosine integral give uniform K error below 10^(−13). Replace the final exponential by degree 23 with remainder ≤1/24!. All four real errors are below 10^(−12) by integrating over length two and |K|≤2. Since each center has modulus below three, the determinant including seven changes by less than 10^(−10). The script bounds √3 by rational squaring. The extra padding 10^(−8) covers determinant and π replacement. The target uses no fit to experimental samples.

## PS2023E · NO-GO · The coincidence advantage does not extend to this comparator
For either partner setting of PQ2022 both individual marginal laws coincide between signs. The four joint cell differences are therefore ±2G sin θ in a checkerboard with G<0.9·0.8²·0.011. The complete bit-pair total variation is 4G sin θ, even with optimal classical decoding. A recorded random partner setting averages these distances. By D the single folded ramp gives 2G₁ sin θ, strictly more than six times that total variation. The comparison uses one fresh signal per use. The ramp needs no partner, but requires a sign-sensitive spectral phase which the matched classical null did not have. It measures a different observable on the incident packet. It does not refute the earlier conditional-null test or establish hardware dominance. In particular 0.0839 is a half-contrast, not a 95 percent single-shot classification claim.

## PS2023F · PROVED · Sharp population drift threshold
For each setting let the actual click probability conditional on prior history differ from its nominal value by at most ε, independently selectable across hypotheses and settings. This adversarial probability ball is broader than common efficiency drift. For given θ the best guaranteed one-shot total variation over scalar masks is
    2 max(G_b sin θ−ε,0).
Indeed shrinking the two probabilities toward each other by ε or to their midpoint gives the exact minimum separation. Apply B. For the entire family |sin θ|≥a>0, a uniform asymptotically reliable sign decision with classical scalar-mask feedback is possible exactly when ε<aG_b. At or above this value fix the signs at the smallest allowed sine and use their midpoint at every history. Every adaptive transcript agrees. Below it balance opposite folded ramps. With ramp exp(−iτ b|x|), τ=±1, the nominal mean is an even-in-θ offset plus τ G_b sin θ by A. The balanced signed mean has predictable average within ε of G_b sin θ, so its sign converges uniformly by G. This proof handles unknown magnitude and constant offsets. The impossibility statement concerns scalar controls and a single click per trial.

## PS2023G · PROVED · Finite charged protocol
Use b=1, a=0.6 and ε=0.01 in absolute probability. After inspection choose 2000 reference trials evenly split over σ,τ=±1 with signal σπ/2, ramp −τ|x|. Require the average R of στ times the click to exceed 0.04. Use 2000 unknown trials evenly split over τ and report the sign of the average of τ times the click. Every attempt including no-click enters. No partner or additional background estimation is required. This is a reference check of contrast, not an independent estimate of the drift envelope.

For any signed bit the conditional range length is one. Subtract conditional means. The conditional log moment generating function is at most t²/8 since its second derivative is a tilted variance ≤1/4. Iteration and exponential optimization bound either one-sided average deviation u by exp(−2nu²). The nominal sign-blind reference null (equal probabilities for both reference signs within each mask, fixed nominal table) under the same ε drift passes with probability at most exp(−4000·0.03²)<0.05. Under the actual model the reference failure and unknown sign error including ties have exponents exceeding four and six respectively by D and the [rational margins](experiments/control.txt). Their sum is below 0.05. Thus 4000 preparations suffice under this envelope. The larger 2022 budget was sufficient there, not a proved minimum.

## PS2023H · CONDITIONAL · Smooth implementation tolerance
The folded phase has a cusp. Instead use ±(√(x²+h²)−h) with h=1/200. It is one-Lipschitz and smooth, with absolute second derivative at most 200. The uniform phase error is at most h. Multiplication changes any normalized packet by at most h in vector norm, hence its ray trace distance by at most h. The click change is bounded by γh since the constant effect cancels and ||L||₂≤1 by Plancherel. A further conditional click error at most 0.006 therefore fits G. In physical units the slope budget one is group delay magnitude at most T/2 about the chosen reference. The added rms duration is bounded by one scaled unit via the product rule on the band. No construction of a causal phase shaper, finite impulse response, or measurement of the assumed tolerances is supplied.
