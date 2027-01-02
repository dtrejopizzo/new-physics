# The price of remote phase speed
## Record check
[GS](bibliography/), [short capture](../phase-2661-slew-aperture/LAW.md), [calibration](../phase-2658-passive-contrast/LAW.md). Reopen 2661-6 with a phase budget between the two previous extremes. Priority open.

## PS2662A · CONDITIONAL · Contract
Keep SA2661A, including p≥2 fixed, independent mixed resets, known sharp blocking, two slots per copy, adaptive passive readout and the same continuous ball. Time is in inverse angular half-bandwidth units. On the remote interval J of length L use k=f exp(iφ) with signed real f and absolutely continuous real φ, |φ′|≤Ω everywhere a.e., including gaps. Keep the complex derivative cap S and peak P. Write w=F exp(iφ) for the damped row of SA2661B with F real. Use dimensionless λ=ΩL. Slopes and offsets need not be provided to the estimator. Assume stable control settings, available absolute standards and known lower transmission, positive lower D on J² and J times a neighborhood of zero, uniform Lipschitz and magnitude bounds. Such a smaller J exists under the screen hypotheses by continuity. Restrict to this J. The choice of controls below uses these bounds, not the actual calibrated slopes. N counts all trials. The constants may depend on fixed aperture, band, caps, dimension and floors.

## PS2662B · PROVED · First variation
For a unit parameter direction let K=iH be its remote one-body derivative before transmission, H real antisymmetric. The occupation response divided by η is

    ∫∫ B(t,s) sin(φ(t)−φ(s)) dt ds,   B(t,s)=F(t)H(t,s)F(s).

This follows by expanding the row quadratic form; the cosine integral vanishes. For a fixed f with strict uniform peak and derivative slack, small Ω admits all phase profiles since |k′|²=f′²+f²φ′². Put r(t)=∫ B(t,s)ds and R(t)=∫_{left}^t r(u)du. R vanishes at both ends. Replacing sine by its argument incurs error at most λ³ ∫∫|B|/6. The linear term is 2∫rφ=−2∫Rφ′. The absolute optimum therefore differs from 2Ω∫|R| by at most that error, using φ′=−Ω sign R. This is directional, not a simultaneous optimum. Without slack the upper bound remains. Uniformly, the absolute response is O(min(λ,1)) since ||F||₂≤1.

## PS2662C · PROVED · A common set of probes
Let U,V_j be the real aperture Fourier profiles of e₀,e_j. Put W_j(t,s)=V_j(t)U(s)−U(t)V_j(s). The vectors W(t,s) for distinct t,s in J span real p-space: any annihilator forces a combination of V_j proportional to U on an interval and hence on the band by analyticity. Pick p independent rows at such pairs. For each pair use two disjoint real smooth nonnegative bumps of unit integral closely around its points, and let g be their sum. With phase φ(t)=α(t−left)/L the derivative divided by α tends as α→0 to the row

    ∫∫ g(t)g(s) D(t,s) W(t,s) (t−s)/L dt ds.

As bump widths shrink, this approaches 2D(t_i,s_i)W(t_i,s_i)(t_i−s_i)/L uniformly by the assumed bounds. The resulting matrix has singular minimum bounded away from zero by row scaling of the independent evaluation matrix. Fix widths first, then choose a small constant α₀>0 so the same holds for 0<α≤α₀ by the cubic error. Use α=min(λ,α₀). Scale every g by a common small positive constant and synthesize its damped row by SA2661C, multiplying the coupling by the specified phase. Scaling guarantees both caps uniformly; damping is phase independent. Thus the remote occupation matrix has singular minimum at least c min(λ,1) for some c>0.

For the short-arm construction of SA2661C, choose localized single bumps at p points of J where W(t,0) has independent rows (U(0)≠0). The same uniform approximation and positive row scaling argument gives a lower singular bound c′h² for small h. Choose the stronger scale by comparing h² and min(λ,1). This yields σ_min(A)≥c₀ max(h²,min(λ,1)) for the resulting p scalar settings. Constants need not agree between arms.

## PS2662D · PROVED · Paid calibration and minimax crossover
Each scalar report lies in [−1,1] with mean c_i+A_i θ. Per row take n signals and m independent standards at each of ±b e_j for every j (coordinate vectors in parameter space). Estimate each slope by the signed difference divided by 2b and each intercept by the midpoint for the first coordinate. Fit θ by least residual over the closed ball using these estimates. Write ξ for the signal mean noise, ζ for intercept error and E for slope error. Comparing fitted and true residuals gives

    σ_min(A) ||θhat−θ|| ≤ 2(||ξ−ζ|| + b ||E||_F).

The signal and intercept errors are independent centered, so their difference has expected squared norm ≤p/n+p/(2m). Also E||E||_F²≤p²/(2mb²). For the least-residual estimator the safe bound by (x+y)²≤2(x²+y²) is

    E||θhat−θ||² ≤ 8 [p/n+(p+p²)/(2m)] / σ_min(A)².

Thus with proportional allocation and the zero alternative the upper rate is O(min(b²,1/[N(h⁴+min(λ²,1))])). Small N is covered by the zero estimate.

For the converse the uniform probability floor in SA2661D is unchanged. For parameter separation δ the remote mean difference is O(min(λ,1)δ) by B. Writing the joint occupation as (1−τ) times the short reset mean times the remote mean plus τ times a normalized joint occupation, its change is ≤|Δy|+τδ. Short mean and cross bounds are unchanged. Every word therefore changes by O((h²+min(λ,1))δ). Conditional relative entropies sum even under adaptive designs; standards with the same programming conditional on history contribute zero. Apply SA2661D's two-point argument to obtain matching minimax order

    Θ(min(b², 1/[N(h⁴+min(λ²,1))])).

The order crossover is λ of order h² in these scaled units. It is not a calibrated frequency threshold. No finite-shot optimal coefficient is claimed.

## PS2662E · NUMERICAL · Arithmetic
[Checks](checks/), [results](experiments/control.txt). Exhaustive slope vertices on two finite arrays check B. At p=2, n=14000, m=9000, the budget is 100000 and the safe risk coefficient is 2/525 divided by the squared singular minimum. This need not beat the zero estimate.

## PS2662F · NO-GO · Unpriced resets
If the speed cap applies only on nonzero lobes and the phase can reset freely at zero, use the two bumps of C with constant phases differing by π/2. The cross term converges to the same independent rows without the separation factor and the within-bump terms vanish. Small fixed amplitude respects complex slew because the supports are disjoint and smooth. This gives O(1/N) with zero on-lobe phase speed. The crossover requires a resource model for relative phase through dark intervals.
