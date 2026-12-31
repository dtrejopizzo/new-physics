# A vector obstruction beyond bounded analytic elements
## Record check
[Design](DESIGN.md), [screen](bibliography/), [support and column](../phase-1877-shifted-range/LAW.md), [paired laws](../phase-1876-paired-response/LAW.md).

## VR1878A · PROVED · Transporting the decision column
Keep the assumptions of SR1877A: an approaching sequence of faithful normal stars with d≥3, interior error and M<T<T*, and full regular classifier success in a free ultralimit. Work in the faithful invariant corner, on its cyclic GNS space with invariant unit vector Ω. Write N for the represented von Neumann algebra, V_t=exp(itK) for the implementing group and α for conjugation by V. The same conjugation preserves the commutant. Use inner products linear on the right.

For e=e_j of positive ρ-mass put ξ=eΩ. Suppose its spectral measure σ satisfies ∫ exp(|λ|) dσ(λ)<∞. Thus η=exp(K/2)ξ and χ=exp(−K/2)ξ both exist. No imaginary translate of the operator e is assumed. Let C in N' represent ψ_j+uρ, where u,v>0 are the column constants of SR1877B. Indeed domination by (1+u)ρ gives the bounded positive form on NΩ and hence uI≤C≤(1+u)I. We claim

    ⟨χ, C y Ω⟩ = −v ⟨χ, y η⟩                 (y in N).

For norm-entire x set y=α_{−i/2}(x). Replace e by its Gaussian smoothing e_s of variance 2s. The adjoint shift identity in SR1877A gives

    (F_j*+uρ)(e_s x) = ⟨E_s* Ω, C y Ω⟩,    E_s=α_{−i/2}(e_s).

Invariance and multiplication on entire elements give ρ(e_s x e_s)=⟨E_s* Ω,y E_s Ω⟩. These are separate identities: the column equation is used only after taking limits. In fact E_s Ω=exp(−sK²)η and E_s* Ω=exp(−sK²)χ by spectral calculus. The two converge in norm, while e_s converges strongly to e with norm at most one. Apply the unsmoothed column equation (F_j*+uρ)(e x)=−vρ(e x e). Normality extends the result from entire y to N.

## VR1878B · PROVED · The projection is recovered from vectors
For any norm-entire b in N' we have

    ⟨χ,b η⟩ = ⟨ξ,α_{i/2}(b) ξ⟩
             = ⟨Ω,α_{i/2}(b) ξ⟩ = ⟨Ω,b η⟩.

For the first equality replace ξ in both slots by its cutoff to [−L,L]. The real conjugation identity continues by entire scalar functions, moving the group to the cutoff vectors, and yields the opposite half powers. Send L to infinity in their graph norms. The middle equality uses e²=e and commutation with α_{i/2}(b), which belongs to N' by analytic continuation. The last equality follows by the same cutoff with the invariant vector in the first slot. Gaussian approximation extends the equality of the outer expressions to all b in N'.

Let p project onto the closure of N'η. This subspace reduces N', so p belongs to N. We have pη=η and pχ=pΩ. Testing A with y=p gives

    0 ≤ ⟨pΩ,C pΩ⟩ = −v ⟨χ,η⟩ = −v ρ(e) < 0.

The last equality uses the cancelling spectral multipliers. Hence every positive-mass limiting decision must have infinite absolute exponential moment of order one. At least one of the two one-sided moments diverges. The proof does not specify which, nor does it assert divergence at every smaller order. The measure is that of the classifier vector under the limiting common flow, not the relative bottom score law of phase 1873.

## VR1878C · PROVED · Scope checks
The vector assumption is strictly weaker than bounded operator continuation in general invariant systems. Take the product von Neumann algebra of countably many two by two matrix blocks with normalized tracial states weighted proportionally to exp(−2k), k≥1. Act on block k by conjugation with diag(1,exp(itk)). Use the rank-one projection onto the equal superposition in every block. Its vector frequencies are 0 and ±k, with respective conditional masses 1/2 and 1/4 each. The order-one moment converges. Yet one off-diagonal entry at the negative imaginary half shift grows as exp(k/2)/2 by the unique scalar continuation on each block. No bounded shifted element exists. This is a domain example, not an approaching star.

Even requiring unbounded support in the scalar relaxation PR1876B does not imply this moment obstruction. For fixed 0<A<D(c), take an example there with objective above A. Mix it with the zero-response-density choice x=y=0 on a symmetric measure of mass V with weights proportional to exp(−k²) on ±k, k≥1, avoiding the first example's nonzero pair by choosing that pair off the integers. The latter objective is −a. Choose the mixture weight (A+a)/(A_high+a) on the first example. Disjoint support preserves the integrated cost by linearity, and the response probabilities mix. The aggregate centered measure now has unbounded support and every finite exponential moment. Since centering affects only frequency zero, the same finiteness would hold for every σ_j in any realization. B rules this out.

The argument excludes a class of operator lifts throughout the strict low interval. It does not settle full regular success for heavier tails or prove harmonic sharpness.
