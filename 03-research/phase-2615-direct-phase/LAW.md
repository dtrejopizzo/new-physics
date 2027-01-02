# Pricing a direct difference against a paid common standard
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CT2614](../phase-2614-calibrated-torus/LAW.md), [SR2598B](../phase-2598-shared-reset/LAW.md), [BE2594C](../phase-2594-bank-exchange/LAW.md). Reopen 2614-1 by adding a routing capability to both competitors. The contrast allocation argument is an application of optimal design, not a priority claim.

## DP2615A · CONDITIONAL · Extra setting
Keep the three monitored streams of CT2614 and write θ=(φ,φ+β₁,φ+β₂). Permit one fourth choice per preparation. The signal slots carry θ₁+ξ and θ₂+ξ with identical shot phase ξ. Route them to the two pulse roles of SR2598B and ignore slot zero. Conditional on the shared baseline, tracing the unused input costs no likelihood factor. The two angles enter BE2594C only through θ₁−θ₂; both φ and ξ cancel. Allow a controllable direct analyzer α with calibrated zero and retain the signed statistic. Its hit probability is q_d and conditional sign mean 2t_d cos(θ₁−θ₂+α). The phase monitor is ignored on this setting. Still charge six source electrons, a monitor and a storage allocation per use. This assumes simultaneous availability of the two signals, matched phase disturbance, switching and a separately tunable comparison basis. The original three settings retain their delayed fair axes. No additional storage from one setting can be transferred to another in the separate benchmark.

The direct conditional Fisher information per preparation is

    4 q_d t_d² sin²(θ₁−θ₂+α)/(1−4t_d² cos²(θ₁−θ₂+α)) ≤ I_d=4 q_d t_d².

Equality is at quadrature, where the angular score is orthogonal to both magnitude scores (the contrast derivative vanishes). All four rates and contrasts are unknown on the compact positive ranges of CT2614.

## DP2615B · PROVED · Exact separate-encoder coefficient
For streams 0,1,2 set I_i=q_i t_i² M_i as in CT2614. Use e₁,e₂ for coordinate unit vectors in the two-dimensional target. The asymptotic minimax coefficient for summed squared chord risk at fixed nuisance magnitudes is

    min_z [ √(2/I₀) + ‖e₁−z‖/√I₁ + ‖e₂+z‖/√I₂ + ‖z‖/√I_d ]²,   z in R².

In particular a direct comparison gives strict improvement iff I_d(1/I₁+1/I₂)>1. Indeed the gradient of the two smooth variable terms at zero is −e₁/√I₁+e₂/√I₂, while the final term contributes a ball of radius 1/√I_d. The convex sum is coercive and strictly convex because the three centers are not collinear.

For proof let A have rows (1,0,0),(0,1,0),(0,0,1),(0,1,−1) and B have rows (−1,1,0),(−1,0,1). Give the receiver the nuisance parameters for the converse. Under the uniform prior on θ let λ_i be expected fractions. The angular information matrix divided by N is bounded above by J=Aᵀ diag(λ_i I_i) A by CT2614B and the direct scalar bound. Periodic integration by parts for each target as in CT2614B gives N times prior risk at least (1−o(1)) Tr(B J⁻¹ Bᵀ) whenever scaled risk stays bounded. If J is singular, its null space contains a direction changing some target: its only possible harmless null direction is the all-ones vector, which requires observing solely differences and then the null space is larger. Thus singular designs cannot have small risk.

For positive definite J the trace equals the minimum of Σ ‖w_i‖²/(λ_i I_i) over matrices W of columns w_i satisfying WA=B, forcing zero columns at zero allocation. Indeed W₀=B J⁻¹ Aᵀ diag(λ_i I_i) is feasible and the cross term with every feasible difference vanishes by multiplication. The columns are necessarily −e₁−e₂,e₁−z,e₂+z,z. Minimizing over λ by Cauchy-Schwarz gives the displayed square and λ_i proportional to ‖w_i‖/√I_i. This proves the converse including adaptive selection and biased reports.

## DP2615C · PROVED · Adaptive attainment and coding
Use the CT2614F preliminary design with ceil(N^(2/3)) trials per stream, including two fair quadratures on the direct stream to fit q_d and t_d from the complex sign mean. The initial three angles fix the phase chart, including for the predicted difference. With clipped estimates compute the minimizing weights and fractions. The minimizer is continuous on the compact nuisance range by uniqueness and uniform coercivity. More explicitly projection onto the triangle of centers decreases every distance outside it. Every center has positive distance to at least one of the others, and the sum of distances stays bounded below. Use complete uses or pairs according to the protocol, rounding counts down. A positive planned count lost entirely to rounding can instead be rounded up, by reserving eight uses before allocating. Unused preparations count toward N.

From the initial relative angle estimates add the sum over streams of w_i times the mean frozen angular score divided by its fitted per-use information (for pairs use the pair score divided by twice that information). Zero-weight streams require no correction. Direct settings use fitted quadrature. CT2614C,F apply to the monitored measurements. For the direct setting the Taylor argument holds because the angular score has zero first-order response to magnitude error at the fitted quadrature. In a lifted chart the linear correction cancels the pilot angular error by WA=B. The likelihoods are periodic so wrapping the predicted difference causes no branch error. Uniform fourth moments of pilot errors give squared bias O(N^(−4/3)) conditional-bias contribution after averaging.

Conditional independence of the main records makes the summed variance at most

    Σ ‖w_i‖² [1/I_i + O(pilot error)] / n_i,

with n_i actual uses. This is uniform even at a vanishing allocation because ‖w_i‖≤C λ_i and n_i≥(N−o(N))λ_i. The normalized variance bound converges in expectation to the displayed optimum using compact continuity, with zero terms interpreted by continuity. Chord loss is bounded by squared angular error. This proves attainment. For the coded alternative replace M_i by H_i from PR2613C on the three monitored streams only. The identical procedure gives the corresponding upper bound. Where all H_i>M_i this strictly improves even the optimized separate benchmark because the standard column can never vanish.

## DP2615D · NUMERICAL · Symmetric illustration
For I₀=I₁=I₂=I and r=I_d/I>1/2, uniqueness and exchange symmetry imply z=(s,−s). Differentiating the convex objective gives s=(1−1/√(4r−1))/2. Substitution gives coefficient

    [√2+(√(4r−1)+1)/√(2r)]²/I.

Without the direct edge it is (2+√2)²/I. At equal hit rates and all t_i=t_d=1/5, l=25/49, we have r=196/25. The [integer radical bounds](checks/control.py) enclose the relative reduction in (0.197656,0.197657). Switching the monitored streams to H=34275/67081 instead of M=25/49 and reoptimizing gives a further reduction in the design coefficient in (0.001360,0.001361), relative to the four-setting separate optimum. The first effect is a change in available phase comparisons, not evidence for a quantum memory gain. The second is a guaranteed asymptotic upper-bound comparison. Neither is a finite-budget prediction.

## DP2615E · NO-GO · Free edge phase
If the direct analyzer has its own unrestricted static offset γ, averaging γ independently uniformly in the converse removes any minimax advantage of this setting. In coordinates (θ,ζ=θ₁−θ₂+γ) its likelihood depends only on the independent nuisance ζ. Even granting ζ leaves the original three-stream lower bound with at most N uses. Ignoring the edge attains that bound. A shared calibrated phase convention is therefore substantive.

## DP2615F · PROVED · Identifiability
Under the stated four streams the standard and two signal complex first moments already separate all θ modulo 2π because their magnitudes are positive. The direct edge changes precision, not the equivalence classes. Without the standard, simultaneous translation of the three θ leaves the target unchanged but changing θ₀ alone moves both targets and leaves the other three streams invariant. No number of direct differences can reconstruct this missing origin. [Receipt](experiments/control.txt). Full-state optimality, finite budgets, hardware and priority remain open.
