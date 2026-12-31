# CLOSED · Hidden temporal coherence and a phase randomization remedy

## Record check

[324-1](../phase-324-switch-budget/FINAL-MEMO.md) reopens on a continuum scattering space. [Search](bibliography/). Priority OPEN. The phase coin and geometric averaging across the block were adopted after identifying the linear leakage term. Grid choices optimize certificates only.

## ATM1 · NO-GO · Real compression does not ensure quadratic stability

Use H=L²([0,Δ])⊗ℂ² and a common unit envelope f in the two rails. Assume a prior ideal mode transfer has placed the JSL1 bright modes at f₁,f₂. This is an isometric identification extendible to a unitary by completing orthonormal bases. Its hardware cost is open. Allow any CAR state on H with the prescribed two-mode restriction. The switch acts by pointwise multiplication by exp(−iα(t)σ_x). Pull back the two output count modes. After undoing the intended permutation and constant phases these are exp(iδ(t)σ_x)fⱼ, where δ is the bounded real angular error. This follows because the target commutes with the error and acts by a permutation times a phase.

For a counterexample take f constant normalized, h(t)=t/Δ, w=√12(h−1/2)f on rail two. At t-intercept 1/2 and slope zero let the bright covariance be the real balanced rotation of diag(a,b). Add w with occupation 1/2 and entry ⟨f₁,Kw⟩=iγ, γ=b/2, otherwise uncoupled. The perturbation has norm γ below both spectral margins of this three-mode block by ESC1. Its gauge-invariant quasifree state exists by independently populating the eigenmodes with the specified probabilities, taking vacuum elsewhere. Restriction gives the original two-mode quasifree law.

With δ=λh the derivative at zero of the first occupation is twice the real part of ⟨f₁,K i h f₂⟩, equal to −2γ/√12. Thus even the marginal changes linearly. This disproves uniform quadratic stability given only a real bright covariance. It does not assert that every extension of the particular source has this coherence.

## ATM2 · PROVED · State-independent bounds and cancellation

Set d₀=‖δ‖∞ and interpolate the pulled-back modes by replacing δ with sδ, −1≤s≤1. These remain orthonormal. The one-particle multiplier generator is bounded on H. The first and second mode derivatives have norms at most d₀ and d₀². For each mode the component perpendicular to the original two-mode plane has norm at most d₀ at s=1 by integration. This amplitude bound alone does not bound the count error quadratically.

Let Nⱼ be its occupation projection. CAR gives ‖a(v)‖≤‖v‖. Differentiating the quadratic expression gives ‖Nⱼ″‖≤4d₀². Also ‖Nⱼ′‖≤d₀ because the derivative mode is orthogonal to the mode (the rail flip has zero diagonal before interpolation and commutes with it). On the two-mode algebra the derivative is the hopping operator between the normalized mode and normalized derivative, multiplied by the derivative norm. It vanishes at charges zero and two and acts by the exchange matrix at charge one. The zero derivative case is immediate.

Every event on two counts is trivial, a singleton or complement, a marginal, or a parity event. Singleton projections are products of two factors Nⱼ or I−Nⱼ. Parity projections are (I±(I−2N₁)(I−2N₂))/2. Product differentiation bounds the first derivative norm by 2d₀ and second by 12d₀² for all events. No trace or Wick expansion is needed. Hence total variation is at most 2d₀.

Apply an independent fair phase 0 or π to the entire second input rail before each signal. Conjugation by this sign flips σ_x while preserving both target count events. Moving the sign through the target changes at most output phases. Averaging the two experiments therefore averages s=±1 with the same input state. Taylor's integral remainder cancels the odd term and bounds the averaged total variation by 6d₀². The decoder ignores this coin. The bound requires that the angular response, input and readout do not adapt to the coin. It holds for mixed and non-Gaussian extensions. Subsequent common classical readout channels contract both bounds.

## ATM3 · CONDITIONAL · Paid continuum separation

Use SWB1's fresh copies, independent block assignments, deterministic guards d, stable control bypass and oblivious drift. Assume the SWB2 first-order angular law during the whole aperture, with no inter-slot memory in the packets. At active index j starting from zero the error sup norm is at most (π/2) exp(−(d+j)/T), where T=τ/Δ. The bound is uniform in past target choices. Set (p,C)=(1,2) without a phase coin or (2,6) with an independent ideal coin per signal. The average conditional discrepancy over the n=BL−2000 signal slots is at most

    ε = (B/n) C (π/2)^p exp(−pd/T) / (1−exp(−p/T)).

This sums over all active slots even when some are controls. Conditional on the planned schedule, sequential coupling as in SWB1 bounds the second moment of the mismatch fraction by ε²+ε/n by summing pairwise products of the individual deterministic bounds. Controls are unchanged. Thus the risk is bounded by

    [√U + √(ε²+ε/n)/(.78 c)]²

with U from SWB1. The [check](checks/mixer.py) lower bounds positive exponentials by their degree-23 series and rounds square roots upward. The [receipt](experiments/mixer.txt) lists T,p,d,L,B, average discrepancy ceiling in ppm and MSE ceiling in millionths. It tests guards 5–64 and lengths 100–300 in steps of 20 with B=floor(99999/(L+d)).

* Without phase changes, T≤5, d=44, L=240, B=352 give MSE below .002475.
* With ideal phase changes, T≤10, d=54, L=240, B=340 give MSE below .002542. There are 79600 signals, 2000 controls, 18360 guard slots, one flush and 39 padding slots.

Both are below the PRS2 fixed-wiring floor .002562. These sufficient time constants are not device limits or a proof that adding the phase coin improves the optimal risk. The extra phase control is assumed instantaneous and costless. The fixed-wiring comparison does not include alternative active mixers. No universal principle or experimental implementation follows.

## OPEN

Determine whether phase randomization can be held for a whole block with paid settling time. A shared phase coin can correlate leakage across the block, so a single-slot averaged bound cannot simply be reused conditionally.
