# CLOSED · A lossy causal propagation law with a gate penalty

## Record check

[258-1](../phase-258-causal-source/FINAL-MEMO.md) reopens by inserting a passive filter and output noise. Keep CSC1's retarded coordinates, two rails, initial Bell resource and unconditional central disturbance. [Search](bibliography/). Priority OPEN.

## DLG1 · PROVED · Sharp action-only support

Between emission and loading put the same fixed passive one-particle contraction K from the source aperture to the detector aperture on each rail. Loss ports complete the scattering and are independent of the initial dots. Allow identical independent gauge-invariant quasifree rail baths including vacuum on all field inputs. Retain no outgoing fields. After the ideal SDF3 operation, on charge one only, impose a local depolarizing channel with known visibility 0<ξ≤1, applied before both scoring and disturbance measurement. This does not describe arbitrary coherent gate errors.

Let η_j=1−exp(−M_j) for the action caps and τ*=η_s η_d ‖K‖². For any fixed terminal pulse pair τ=|〈g,K f〉|²≤τ*. The rest of the detector row is orthogonal to the source input and has field weight η_d(actual)−τ, including every loss port. The CSC1 proof gives p≥τ with equality in vacuum. Depolarization scales both Pauli observables by ξ. In the Bell-diagonal twirl the target weight becomes p/4+ξτ(3/4−e) since the output R marginal on pass is uniform. Thus

    δ=1−p/4−ξτ(3/4−e),      L=ξp L_SDF3(e).

The same twirl bounds arbitrary controls in vacuum since depolarization commutes with qubit rotations. The action-only robust floor is 1−τ*(1+3ξ)/4. Above it the optimal worst-case transfer supremum is

    ξτ* L_SDF3(min(3/4, 3/4−[(1−δ)/τ*−1/4]/ξ)).

Indeed vacuum gives the upper bound by monotonicity in τ at fixed e. Conversely use right and left singular pulses or a norm-approaching sequence. Arbitrary square-integrable shapes under only an action cap follow from CSC2 using absolute squares in the denominators and complex coupling phases chosen for the desired emission and absorption rows. Then the same post-capture channel works for every bath. At the floor a norm-attaining pair is required for positive τ*. At τ*=0 only unit budget works, with zero worst score. The formula assumes a calibrated fixed K, not an adversarial choice of its singular directions.

## DLG2 · PROVED · An exponential transmission line

In a carrier frame let K be convolution with √P λ exp(−λx) on x≥0, zero otherwise, followed by aperture restriction. Here 0<P≤1 is resonant power transmission and λ>0 the dimensionless decay rate. One passive realization uses a resonant orbital coupled to two ports with coefficients √λ each. Its amplitude solves z'=−λz+√λ(y₁+y₂), outputs y_i−√λz, conserving norm by differentiation. Drive from port one and retain port two up to a sign and a passive attenuator √P. The other input, initial orbital if started at finite time, and attenuator port supply the omitted noise rows. The model has frequency-dependent attenuation and phase, not a lossless phase-only disperser.

For synchronous unit windows the squared norm equals

    P λ²/(λ²+k²),    k cot k=−λ,    π/2<k<π.

With detection on the entire line the same formula holds with k tan(k/2)=λ, 0<k<π. Here is a proof. Ignore √P. On the unit interval the output y satisfies y(0)=0 and input y+y'/λ. Minimizing the input/output squared norm ratio gives one plus the minimum of (∫|y'|²+λ|y(1)|²)/(λ²∫|y|²). For φ=sin(kx) the quotient numerator minus k²∫|y|² equals ∫φ²|(y/φ)'|² by integration by parts and φ'(1)=−λφ(1). The zero endpoint term vanishes since |y(x)|²/x≤∫₀ˣ|y'|². Equality holds for y=φ. The root is unique by strict decrease of k cot k on that interval.

For the whole line, K* K without P has kernel λ exp(−λ|x−s|)/2 on the unit source interval by integrating the tail. Its output h for input f satisfies −h''+λ²h=λ²f with h'(0)=λh(0), h'(1)=−λh(1) by direct differentiation. The positive function cos(k(x−1/2)) obeys both conditions at the unique stated root. The same square identity now bounds ∫|h'|²+λ(|h(0)|²+|h(1)|²) below by k²∫|h|². Taking the real pairing with h and applying Cauchy proves the norm bound. Equality follows by using this cosine as input, since the differential equation has a unique solution by the energy identity.

## DLG3 · PROVED · Timing correction under finite slew

Use CSC3's unit sine shape q extended by zero, including its common carrier removed in the rotating frame. Shift the detector by d≥0 after the direct propagation delay. The normalized amplitude divided by √P is the average of the autocorrelation R_q(X−d) with X exponentially distributed at rate λ. This integral representation concerns the impulse response, without a stochastic flight assumption. Since q is real and ‖q'‖²=π²,

    R_q(h)=1−‖q(·−h)−q‖²/2 ≥ 1−π²h²/2.

Taking d=1/λ gives normalized amplitude at least 1−π²/(2λ²). More precisely R_q(h)=(1−|h|)cos(π|h|)+sin(π|h|)/π for |h|≤1, zero otherwise. Taylor's formula on [0,1] and a cubic bound outside give a uniform remainder O(|h|³) after the quadratic term. Thus as λ increases the leading amplitude loss halves relative to d=0 since the second moment changes from 2/λ² to 1/λ² and both third absolute moments are O(λ⁻³).

For the whole-line root k=π−2 arctan(k/λ)≥π/(1+2/λ). Consequently the normalized power of the delayed finite-slew pulse differs from the optimum over all detector delays and action-only pulse shapes by at most

    1/(1+π²/(λ+2)²) − (1−π²/(2λ²))² = O(λ⁻³)

for λ≥π. This compares powers after dividing by Pη_sη_d, not operational score gaps.

## DLG4 · CONDITIONAL · Finite example

Retain CSC3's η_s=η_d=1023/1024, T=400 ps and carrier 160 GHz. Set λ=32, dT=12.5 ps, P=0.98, ξ=0.98 and SDF3 parameter t=0.91. The [check](checks/link.py) gives τ>0.96867, absolute power gap to the whole-line ceiling below 0.0012, δ<0.098 and L>0.355 including charge failures for all modeled baths. These are design assumptions, not measured fidelities. The depolarizing penalty does not price gate time, source initialization or reset. No advantage over a classical comparator is asserted.

## OPEN

Test unequal rail responses, uncalibrated phases and non-isotropic gate noise. Operational comparison requires the same control, loss and resource budget on the benchmark.
