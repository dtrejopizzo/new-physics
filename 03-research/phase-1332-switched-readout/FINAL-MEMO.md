# CLOSED · Compact control and complete pointer records

## Record check

[Coverage](bibliography/). FB1331C conserved free energy asymptotically. We change the source geometry and explicitly supply external control work. SSS1 considered a joint quartet on another state. The present parameter is one continuous doublet phase. Constants selected during analysis. DERIVED, priority OPEN.

## SR1332A · PROVED · Finite switched preparation

Use ℏ=1 and dispersion p². Order orbitals first by excitation 0,m with m>0, then by lane a,b. One electron per excitation identifies the antisymmetric sector with two tensor factors L²(R)⊗C². The FB1331 doublet is now h=|a,b〉 and k=|b,a〉 in this order. Take two independent identical zero-mean spatial Gaussians of initial position variance 3, real positive wavefunction proportional to exp(−x²/12), initially on h. The occupied orbitals are orthogonal through internal labels. Free mean energy is m+1/6. Use two local zero-splitting pointer qubits initially in |0〉. The free generator is −∂₁²−∂₂²+m on H² with the finite internal factors.

Let g be smooth in [0,1] in value, equal to one on |x|≤15 and zero at |x|≥16. For instance interpolate using the normalized integral of exp(−1/[u(1−u)]) on 0<u<1. Use p(t)=2sin²(πt) on a unit slot, zero outside, translated for each operation. Its area is one. On the first slot apply

π p(t) g(x₁)g(x₂) P_θ,   P_θ=[I−(Z+X_θ)/√2]/2

on the doublet, zero on its complement, with Z h=h, Z k=−k and X_θ h=exp(iθ)k, X_θ k=exp(−iθ)h. This is a positive bounded two-electron exchange with unknown coupling phase θ. Its spatial range can reach 32. It is a separable spatial envelope multiplying an interacting internal projection, not a contact interaction. In the uniform comparison g=1 the pulse commutes with free evolution and sends h to (h+exp(iθ)k)/√2 by reflection. No knowledge of θ is used by the receiver.

## SR1332B · PROVED · Two local analyzers and work accounting

Choose independent fair settings after preparation. For the low excitation take A=0 or π/2 and for the high excitation B=π/4 or −π/4 in that order. Write M_α=cos α X+sin α Y on each lane qubit in basis a,b, with standard Pauli matrices here. During slot two drive each qubit with

(π/4) p(t−1) g(x) [sin α X−cos α Y].

For unit g the adjoint rotation sends Z to M_α by Pauli multiplication. During slot three couple each qubit to its own pointer by

(π/2) p(t−2) g(x) |b〉〈b| ⊗ X_pointer.

Read both pointer Z values at t=3 with +1 for no flip. No run is discarded. Pointer projections commute with the final free generator. This is a model of degenerate local records, with no claim about amplification or reset costs.

The bounded Hermitian controls have a common free domain. Smooth spatial multipliers with bounded first two derivatives act boundedly on H², so the interaction-picture ordered series converges also on bounded time intervals in the graph norm (free translations here are unitary groups preserving H²). This justifies strong evolution and the quadratic-form work identity d〈H〉/dt=〈∂_t H〉 by the equation and cancellation of the two state terms, or by difference quotients using graph continuity. The three integrated operator norm bounds sum to B₀=π+π/2+π=5π/2. Peak driven norm ≤2π, peak time derivative ≤2π², and the integral of absolute mean power is ≤4B₀=10π since each pulse rises to two and returns to zero. Thus the final energy is at most m+1/6+10π. These are dimensionless external work and rate bounds, not an autonomous conservation theorem.

## SR1332C · PROVED · Operational error and joint information

In the uniform comparison the packets remain freely evolving and independent of all internal factors. Fourier evolution gives position variance 3+t²/3≤6 up to time three (equivalently x(t)=x+2pt for the initial minimum Gaussian). Each tail beyond 15 is bounded by 2 exp(−225/12) by the Gaussian moment bound. Therefore on the comparison state the norm of any missing envelope, including the two-particle product, is at most 2 exp(−225/24) by the union bound. Duhamel with the actual propagator on the left gives a final vector difference ≤2B₀ exp(−225/24)<.0015. The same bound holds for record TV uniformly in θ and settings.

Let C be the product of reported signs and d=A−B. Ideally E[C|d]=cos(d−θ) by the two equatorial flips. Since E exp(2id)=0, the complex statistic U=2C exp(id) has expectation exp(iθ). For N independent repetitions with total conditional TV ≤ε per trial versus the uniform experiment, the bias norm is ≤4ε and the variance of the sample mean ≤4/N. Project the mean to a nearest unit complex number, with any fixed tie rule. Its distance to the truth is at most twice the unprojected error by the triangle inequality. Hence uniformly in the continuous phase the expected squared chord loss is at most

4(4/N+16ε²).

At N=96000 it is below .00032 for the modeled controls and below .03 allowing an additional .02 TV per setting. No fitted calibration parameters are assumed. An unknown fixed analyzer phase shift would confound θ and must be bounded separately.

## SR1332D · NO-GO · Product responses on the same record

Score a win when C is positive except at the second setting of both sides, where it must be negative. The ideal win probability is 1/2+cos θ/(2√2). At θ=0 it remains above .83 with the additional TV allowance. For a setting-independent common cause with conditionally product local response probabilities, pre-sample the four potential signs using local randomness. The four products multiply to +1, so at most three tests win. This gives a null ceiling .75 even conditional on arbitrary past history if the fresh settings are independent and no communication occurs after selection. A win fraction ≥.80 in 96000 trials has null probability below 10⁻⁵⁰. At θ=0 with independent alternative trials the probability of missing this threshold is also below 10⁻⁵⁰. Indeed a centered [0,1] variable has log moment bounded by t²/8 by tilted variance ≤1/4; iterate conditional expectations and optimize to obtain exp(−2N gap²). The [check](checks/local.py) verifies the stated numerical inequalities.

The violation also excludes mixtures of parity-invariant quasifree electron states with exact one-electron occupation in each excitation group, for trusted local measurements. To see this, any mixture with that support has each component supported there almost surely by positivity. Its anomalous contractions vanish by definite total number and its normal density is block diagonal by definite group charges. In each group the one-body matrix K is positive trace class of trace one. Wick gives factorial second moment (tr K)²−tr K²=0 by summing over finite orbital prefixes and taking limits. Thus K is rank one. The corresponding two orbitals are occupied with certainty, forcing their unique wedge in the two-electron sector. These states are products in the chosen group ordering and obey the null. This proof requires the sector promise. It does not exclude arbitrary classical communication, nor constitute a spacelike Bell experiment. Large phase offsets can remove the violation while leaving the estimator functional.

## OPEN

Implement energy-selective addressing and prevent analyzer cross-talk on a specified device. Relate the phase-dependent interaction to a microscopic Hamiltonian. The ideal control units, independent trials and uncharged reset prevent a hardware verdict. The single phase does not close multiparameter reconstruction.
