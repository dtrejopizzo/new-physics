# A sharp tracial-reference envelope
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1840A,F,H](../phase-1840-modular-obstruction/MODULAR.md), [1833F](../phase-1833-correctable-scores/CORRECTION.md), [1828H](../phase-1828-entropy-curvature/HYBRID.md). Reopen 1840-6,8 with a trace. All errors below are reference RMS, without ancillary amplification.

## TF1841A · PROVED · One simultaneous operator estimate
Let s be faithful normal tracial on M, L:B→M normal unital CP, σ=sL faithful on support. No tracial condition on σ. Use Δ of 1840A, the supremum of the entropy-curvature drop over centered Hermitian directions between ±s. Write R₀ for the unrotated stationary reference dual of 1828H and T=LR₀. For every centered self-adjoint h in M, set ℓ_h(x)=s(hx). Then

    ||h−T(h)||_s² ≤ s(h²)−s(h T(h))
                  ≤ K(s,ℓ_h)−K(σ,ℓ_h L) ≤ ||h||∞² Δ.

Use homogeneity beyond the unit interval. To prove this, identify the tracial standard Hilbert space with L²(M,s). For the contraction V(yΩ_σ)=L(y)Ω_s, put ξ_h=V* hΩ_s, the commutant column of the stored functional by testing y. Denote the output modular operator by D. The commutant Tomita identity and tracial input give

    R₀(h)Ω_σ = J_B ξ_h = D^(−1/2) ξ_h,
    s(h T(k)) = ⟨ξ_h,D^(−1/2) ξ_k⟩

for self-adjoint h,k, also without centering. The first identity gives the domain explicitly. The second form is real by traciality, symmetric and positive. Thus T on the real self-adjoint L² space is a positive self-adjoint contraction, the norm bound following from Schwarz and stationarity. Therefore (I−T)²≤I−T. Finally the input curvature equals s(h²) because the input modular operator is identity. The output spectral kernel log λ/(λ−1) is ≤λ^(−1/2) since |sinh u|≥|u| for u=(log λ)/2, with equality only at λ=1. Integrate against the spectral measure of ξ_h to finish.

Equality in the first comparison requires and suffices that h have T-spectral support in {0,1}. Equality in the second requires and suffices that ξ_h be modular fixed. For nonzero h the final comparison is equality exactly when its normalized direction attains the budget.

## TF1841B · PROVED · Sharp universal stationary law
Define E(t) by taking the supremum over tracial reference experiments and normal storage with Δ≤t, of the infimum over stationary normal unital CP returns of the worst error on all self-adjoint contractions. For centered targets write E₀(t). These are envelopes over experiments, not exact curves for each fixed algebra. Then

    E(t)=2√t/(1+t) for 0≤t≤1,     E(t)=1 for t≥1,
    E₀(t)=min(√t,1).

For x=x* in the unit ball put m=|s(x)|. Apply A to h=x−s(x)1 and use positivity of T on real L² to get

    ||x−T(x)||_s² ≤ min{1−m², (1+m)² t}.

For t≤1 the decreasing and increasing terms meet at m=(1−t)/(1+t), giving the asserted upper bound. For t>1 the variance suffices. At 0<t<1 equality in this optimized bound requires that mean magnitude, x²=1 by faithfulness, and T(h)=0 by positivity and equality with the full variance. These conditions also suffice. At t≥1 equality requires and suffices that x be a centered symmetry killed by T. At zero every error vanishes. For the centered estimate at 0<t<1 equality requires the three conditions in A and ||x||∞=1, which together suffice.

For the unrestricted lower bound take a classical bit of probability p=t/(1+t) for 0<t≤1 and discard it entirely. Every stationary return must return the mean. Centered scores have values a and −pa/(1−p) with |a|≤1, so Δ=p/(1−p)=t. The sign symmetry has error 2√(p(1−p)). At larger budgets use the fair bit. For the centered lower bound see C. The zero endpoint follows from A. A two-point example witnesses sharpness, while A applies without a dimension bound.

## TF1841C · PROVED · One fixed infinite noncommutative example
Take M=L∞([0,1]) tensor M₂ with Lebesgue times normalized trace. On the interval [0,t] for 0<t≤1 pinch the qubit in the Z basis and elsewhere leave it unchanged. This stationary storage P is the tracial orthogonal projection onto its range. Every admissible centered tangent is represented by a self-adjoint contraction h via tracial duality (positive dominated functionals have bounded densities). Hence its curvature loss is ||h−Ph||²_s≤t by fiberwise orthogonality. The centered target 1_[0,t] X with Pauli X has norm one and realizes t. Every decoded version lies in the range of P, orthogonal to this target. This proves the centered lower bound with the same ambient algebra at every budget, including against nonstationary or separate decoders.

For t<1 the target has a T-kernel component only, and its stored column is zero. By contrast, the uncentered sharp example in B exploits stationarity. A fixed diffuse classical realization of B cannot be inferred simply by adding an independent continuous label to the erased bit. For example, if the label is retained and the bit independent, multiply the sign by a balanced sign of the label. This is centered and its loss is 4p(1−p), strictly larger than p/(1−p) when 0<p<1/2. The curvature budget changes.

## TF1841D · PROVED · Scope outside a trace
For a general faithful s and a centered self-adjoint h centralizing s, its input column is modular fixed. The correlation computation of A still holds on these columns, so s(h²)−s(hT(h))≤||h||∞² Δ. The whole real L² operator argument cannot simply be used because T need not preserve the centralizer. Schwarz and stationarity give instead

    ||h−T(h)||_s² ≤ 2 ||h||∞² Δ.

Thus the centered centralizer rate has optimal exponent by C even on a type III ambient extension: tensor that example with an untouched type III factor with faithful normal state. To avoid assuming that Δ is unchanged under an ancillary extension, the following check is needed.

The interval projection z stays central and has mass t. The variational supremum of 1840A splits additively over z and 1−z, including for directions not centered on either summand, and the second part is unchanged. On the first part ξ=H' zΩ has norm at most √t and ||D^(−1/2)ξ||=||ξ|| by the commutant Tomita relation for the normalized corner (scale the vector back by √t). Thus its input integral is ≤t by log λ/(λ−1)≤(1+λ⁻¹)/2. The stored integral is nonnegative. The target in C tensored with identity is centralizing and killed, with input curvature t, so Δ=t. Its error floor is unchanged by orthogonality to the diagonal qubit range. This extension is a direct integral of type III factors, with nontrivial center.

For a target family within ε in reference RMS of centered self-adjoint centralizer contractions, the same stationary return gives error ≤2ε+√(2Δ) by its L² contractivity. For arbitrary complex contractions under a tracial state, splitting real and imaginary parts and using vanishing trace of commutators gives an upper bound √2 E(t) for the same return, also capped by one via A's real contraction argument applied to both parts. The exact complex envelope remains open.
