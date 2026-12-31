# A forced negative tail from two commuting generators
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MR1874A–B](../phase-1874-modular-test/LAW.md), [SR1877A–B](../phase-1877-shifted-range/LAW.md), [VR1878A–B](../phase-1878-vector-range/LAW.md).

## NT1879A · PROVED · One-sided transport
Assume an approaching sequence at fixed interior error and M<T<T* with d≥3, general faithful normal stars and full regular success in a free ultralimit. Use the faithful corner N, invariant state ρ, cyclic separating Ω, flow α implemented by exp(itK), and decisions e_j of 1878. Write ξ_j=e_j Ω. Assume for contradiction that all χ_j=exp(−K/2)ξ_j exist. All tests y below are norm-entire for α. Call a linear functional on those tests right bounded here if its modulus is bounded by a constant times ||y*Ω||.

Use τ_j=e_j ρ e_j and C_j in the commutant representing ψ_j+uρ. The column calculation of VR1878A needs only χ_j on the first side. Specifically with x=α_{i/2}(y), smooth just the left e_j in (F_j*+uρ)(e_j x), then use the exact unsmoothed column after taking the limit. This gives

    −v τ_j(α_{i/2} y) = ⟨χ_j,C_j y Ω⟩.

By taking adjoints, τ_j(α_{−i/2} y) is right bounded with constant ||C_j|| ||χ_j||/v. Also (e_j ρ)(α_{−i/2} y)=⟨y*Ω,χ_j⟩. This follows by invariance using the vector complex shift on y*Ω, or by cutting ξ_j spectrally first.

Put q=(1−r)². Recall Y/b=(ρ+(q/β)Σ τ_i)/g and F_j=(zI−B_j)Y B_j/b. Hence

    g F_j = r(z−r)ρ + (z−r)(1−r)ρ e_j − r(1−r)e_j ρ − q τ_j
            + (q/β)[ r(z−r) Σ τ_i + (z−1−r)(1−r) τ_j ].

Evaluate at α_{−i/2} y. The left side becomes g ψ_j(y), right bounded by domination. The invariant term and every term on the right except ρ e_j are already right bounded. Since z>r, it follows that

    |⟨ξ_j, exp(K/2) yΩ⟩| ≤ B_j' ||y*Ω||                       (1)

for some finite constant B_j'. This is where control of all negative tails enters. No shifted decision operator is needed.

## NT1879B · PROVED · Opposite weights
Let Δ and J be the intrinsic Tomita modular operator and conjugation of (N,Ω), not the original edge operators. The implementing unitaries commute with the Tomita map on its defining core and preserve that core, so by closure and polar decomposition Δ strongly commutes with K and J K J=−K. Also ||y*Ω||=||Δ^(1/2)yΩ|| and J Δ^(1/2)ξ_j=ξ_j.

Write μ_j for the joint spectral measure in ξ_j of (K,Δ), with coordinates (λ,t), t>0. The negative moment assumption therefore gives

    ∫ exp(λ)t dμ_j = ||exp(−K/2)ξ_j||² < ∞.

On the other hand (1) implies ∫ exp(λ)/t dμ_j ≤ (B_j')². To justify the domain step, take any vector h in a joint spectral rectangle |λ|≤R, 1/R≤t≤R for R>1. Approximate h in the Δ^(1/2) graph norm by yΩ using the Tomita core. Apply a smooth compact K cutoff equal to one on [−R,R] to these approximants. They remain algebra vectors of norm-entire elements by the integrable Fourier kernel argument of SR1877C. Strong commutation preserves graph convergence, and the bounded frequency range gives convergence after exp(K/2). Thus (1) holds with yΩ replaced by h. Taking h equal to the rectangle cutoff of exp(K/2)Δ⁻¹ ξ_j (bounded joint multiplier on the rectangle) yields the claim by monotone convergence.

Schwarz between the two weights gives ∫ exp(λ) dμ_j<∞. Hence both half-power vectors exist for every j. This contradicts VR1878B on any positive-mass decision. At least one such decision exists since the projections sum to identity.

## NT1879C · PROVED · Multiplicity and limits
At least two decisions must satisfy

    ∫ exp(−λ) dσ_j(λ) = ∞,

where σ_j is the K marginal of μ_j. Indeed Σ ξ_j=Ω belongs to the linear domain of exp(−K/2), so a single exception is impossible. Zero-mass decisions never contribute. Even more, for any two decisions with finite negative moments the difference ξ_j−ξ_l has finite positive exponential moment in its vector law: subtract the two expansions in A to cancel Σ τ_i, then repeat B for the self-adjoint difference.

The sign uses exp(itK) and the common flow of MR1874. This is a necessary condition on limiting decision vectors, not a claim about physical negative electron energies or divergence of the exponential moment of the relative bottom score law. It neither proves existence of full regular success nor decides positive tails for the exceptional labels. No rate or universal fraction is asserted.
