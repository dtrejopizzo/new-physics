# CLOSED · Finite quantum pointers for collision records
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1516-4. The dimension, dilation, constants and converse are post-design. The sine profile and adjacent-coherence method have precedents in [007](../phase-007-finite-reference/FINAL-MEMO.md). Keep [1516](../phase-1516-pilot-free/FINAL-MEMO.md) iid apertures, private two-electron disk, frame-averaged continuum collection, rate mass Λ=3.2, independent candidate detection η=.85 and arbitrary unknown unit marks w. No pilot. The proposed transducer is a physical hypothesis. No accessible classical copy of w is assumed.

## QP1517A · PROVED · A bounded coupling
Let G have eigenvalues j=0,...,D−1 on D orthogonal paths of a fixed-charge register, and n the occupation projection on the signal orbital unique to word A selected in 1510. Set the pointer seed amplitudes s_j=sqrt(2/(D+1)) sin((j+1)π/(D+1)). For an event of phase φ use exp(iφ(n+G)), with tensor identities understood. The readable pointer is ψ(φ)=Σ s_j exp(ijφ)|j>. At missed events trace the pointer out. This is a common drive: it does not copy an unknown signal state. For a quantum dilation take a fresh inaccessible register L² of the circle with the mark law as probability measure, initial vector one and bounded self-adjoint multiplication Φ by the principal angle. Use exp(iΦ⊗(n+G)) and trace the angle register. All generators here are bounded on their full spaces. Conditional on the angle the state factors, and tracing gives precisely the common classical mixture by integration. Continuous phases do not yield orthogonal records: the inner product is the continuous trigonometric polynomial Σ s_j² exp(ijΔ), equal to one at zero.

For a prescribed isolated pulse of duration τ a Hamiltonian −ℏ(1−cos(2πt/τ))Φ⊗(n+G)/τ generates this unitary by integration, with norm at most 2πℏD/τ. This prices an ideal generator, without deriving a microscopic scattering mechanism. The model grants imprinting the same angle with generator range D−1, independent registration of clicks and supplies of fresh pointers. The detection dead time below is a readout model, not a demonstration of how overlapping physical pulses can be separated.

## QP1517B · PROVED · Finite readout
For L>D let θ_k=2πk/L. Use effects |v_k><v_k|/L with v_k=Σ exp(ijθ_k)|j>. Roots of unity give normalization and E exp(−iθ_k)=v exp(−iφ), v=Σ s_j s_{j+1}=cos(π/(D+1)). Indeed only adjacent indices survive because L>D. The last identity follows from the sine recursion with zero endpoint extensions and normalization by the finite cosine sum. This POVM is a discrete Fourier measurement after padding with L−D empty paths.

Write q=1−η and a=2η−1. With probability a/η use exp(−iθ_k) as the correction on each registered event, otherwise use −1. The net mean per actual event including misses is q w + a v − q w = a v. Thus the ideal corrected harmonic is c z with c=exp(−Λ(1−a v)) by Poisson averaging, uniformly over mark laws. For D=16 take L=32. Only a five-bit phase accumulator is required in addition to the counter, overflow flag and random choices. The corrections can be applied to the destructive quadrature data of 1516 D without retaining the signal.

## QP1517C · PROVED · A strict cost for uniform single-event response
Consider any seed, including mixed states and idle ancillas, with integer generator spectrum in [0,D−1]. Allow any detected-event POVM with complex correction of modulus at most one. For fixed efficiency η>1/2 require real nonnegative constant mean response t at every φ including misses, with no correction on a miss. The detected mean must be g(φ)=(t exp(−iφ)−q)/η. Its first coefficient is bounded by cos(π/(D+1)): purify the seed, split into generator components of norms x_j and take the POVM first moment operator. It is a contraction by Cauchy–Schwarz on the positive effects (or compress multiplication by the correction on a measurement dilation). The coefficient is bounded by Σ x_j x_{j+1}. The tridiagonal matrix with off-diagonals 1/2 has the D sine vectors at frequencies lπ/(D+1) as eigenvectors with distinct eigenvalues cos(lπ/(D+1)), l=1,...,D. Hence t≤η cos(π/(D+1)).

There is a stronger obstruction near the classical optimum. In the measurement dilation let ξ denote the moving purified vector and B the multiplication contraction. Subtract a global phase velocity to center its generator. Then ξ' is orthogonal to ξ and has norm ΔG≤(D−1)/2 by the midpoint squared distance bound. Differentiating g=<ξ,Bξ> and subtracting its scalar component on each side gives

    |g'| ≤ 2 ΔG sqrt(1−|g|²).

Both residual vectors for B and its adjoint have squared norms at most 1−|g|². At φ=π this implies

    t² ≤ (D−1)² [η²−(t+q)²].

Consequently t<a for every finite D since t≤a by |g(π)|≤1. For D≥2, a−t≥t²/[2η(D−1)²] by factoring the bracket. Together with B and 1−cos x≤x²/2 this gives a sharp inverse-square order for the optimal uniform response deficit at fixed η>1/2 (if t<a/2 the deficit is already ≥a/2). This is not an optimality assertion for collective pointer measurements or arbitrary disk loss.

## QP1517D · PROVED · Finite risk
Take the 1516 D nonparalyzable detector starting live, dead time T/1000, saturation after 15 candidates, and fresh independent measurement randomness. Couple to the unrestricted candidate stream of mean d=2.72. A close candidate pair or overflow has probability at most

    f=d²/1000+exp(−d)d^16/[16!(1−d/17)].

This follows from expected close pairs of uniform times and the Poisson tail ratio as in 1516. Outside this event the two corrections agree, including pointer outcomes. Inside it their difference in modulus is at most two. Conditional independence of the signal readout given the field makes the normalized bias at most 2f/c. No extra rounding term occurs because the 32 discrete outcomes are already included in v. The classical score of 1516 D has squared modulus expectation ≤112. Therefore at N=100000, projecting the mean corrected score divided by c gives risk ≤(112/N+4f²)/c² < .0100. The perfect timing comparator of 1516 C has worst disk risk >.011383 even with collective processing and the earlier pilot. This comparison prices different sensors and does not assert equal hardware cost.

There are 200000 signal electrons. The ideal candidate stream has 272000 expected events; at most 1500000 pointers need be read before overflow over all trials. If implemented with one extra electron per registered pointer, those preparations must be counted in addition to the signal. This cap concerns read registers, not the number of source events or unobserved drives. No device or nonclassicality witness is certified.

## Decision
Finite nonorthogonal records suffice given a shared phase generator. Next test whether the common-phase imprint and its asymmetry resource can be produced by local charge-conserving scattering rather than supplied by a latent angle drive. Priority and all gates OPEN.
