# CLOSED · A common modular average for arbitrary coherent extensions

## Record check

[950-1](../phase-950-encoded-slot-recovery/FINAL-MEMO.md) required an aligned decomposition. [947](../phase-947-modular-lift-angle/FINAL-MEMO.md) used one transpose lift. Here a distribution over output rotations eliminates the angle correction under an accessible centralizer condition. [Design](DESIGN.md), [search](bibliography/). No novelty claim.

## MSR1 · PROVED · Symmetric modular averaging

Let L ⊂ K be a unital von Neumann inclusion with faithful normal reference ω on K, ψ its restriction. Work in standard form with full reference unit vector ξ, modular conjugation J and modular operator Δ. Use inner products linear in the second argument. For normal ρ≤Cω put φ=ρ restricted to L. Assume φ(n)=ψ(D n) for bounded positive D in the centralizer of ψ. There is a single normal channel from L states to K states, depending only on the inclusion and ω, with root fidelity

    f(ρ,recovered φ) ≥ φ(√D)/√C.

No expectation, full centralizer, trace on K or spectral gap is required. If both algebras contain a common matrix factor tensored with a memory inclusion and the reference is tracial on that factor times a memory state, the channel acts on memory alone.

### Channel

Let V n ξψ=n ξ and W=J V J_L as in [MLA1](../phase-947-modular-lift-angle/FINAL-MEMO.md). Write α_s for the full reference modular automorphism implemented by Δ^(is). Use the Heisenberg map

    R(H)=∫ sech(πs) W* α_(−s)(H) W ds

over the real line. Compression lands in L by commutant intertwining as in MLA1. This ultraweak integral is unital completely positive and preserves the reference. Normality follows by testing the difference between the image of a bounded increasing positive supremum and the supremum of the images against faithful ψ. Tensor factorization follows as in MLA1 since the extra modular rotation is trivial on the tracial factor.

The Fourier integral of sech(πs) at frequency u is sech(u/2), including normalization at zero. Indeed integrate exp(iuz)/cosh(πz) over the rectangle with lower edge [−r,r] and height i. The upper integral adds exp(−u) times the lower, the vertical sides vanish as r grows and the pole at i/2 contributes 2 exp(−u/2) after multiplication by 2πi.

### Witness

Put Z=√D. Since Z centralizes ψ, Z ξψ represents φ and is fixed by J_L by the modular identity. The recovered branch vector is Δ^(is) W Z ξψ = J α_s(Z) ξ. Let η be the full cone vector for ρ. As in [MFC1](../phase-946-modular-fidelity/FINAL-MEMO.md) domination gives X in K with Xξ=η and norm at most √C by extending y′ξ ↦ y′η on the commutant orbit. Set H=X*X. The commutant contraction J X J /√C applied to the branch vector gives J X α_s(Z) ξ /√C. The real overlap with η is

    Re 〈Hξ, Δ^(is) Zξ〉 / √C,

using Jη=η. Every finite outcome affinity dominates this overlap by Cauchy–Schwarz on each effect since the contraction commutes with the effects. Concavity of the scalar square root gives the same bound averaged over branches for the recovered mixture, before taking the infimum over tests.

### Cancellation with domains

Put h=Hξ, z=Zξ. Both belong to Dom Δ^(1/2) and Δ^(1/2)h=Jh, Δ^(1/2)z=Jz by Tomita on bounded self-adjoint elements. By spectral calculus the average numerator is Re 〈h,g(Δ)z〉 with g(x)=2√x/(1+x). Since JΔJ=Δ^(-1) and g is reciprocal symmetric, this real part also equals

    Re 〈Δ^(1/2)h, g(Δ) Δ^(1/2)z〉.

Average these two expressions. The resulting spectral multiplier is (1+x)g(x)/2=√x. This is a form identity, justified by the stated half-power domains or by spectral truncation. The result is Re 〈h,Jz〉=ρ(Z), since JZJ commutes with X and η is J-real. This proves the bound. In particular no analytic continuation of an arbitrary signal observable is assumed.

## MSR2 · PROVED · Sharp common fidelity for a tracial visible qubit

Use trusted qubit A, arbitrary memory M and visible unital qubit subalgebra B. Fix faithful normal memory σ with tracial restriction to B. For any family with this marginal and tracial A take ω=τ_A tensor σ. Pauli averaging gives ρ≤4ω. The accessible reference is tracial so D=4γ for visible joint density γ. The same memory recovery for every member gives

    f ≥ Tr γ^(3/2) ≥ B(t)

at balanced orthogonal delayed bias at least t, by [SEF1](../phase-949-separable-extension-floor/FINAL-MEMO.md). This includes arbitrary coherences preserving the marginals. It requires no coding decomposition, reduction inequality or estimate of the hidden signal. The [CRF3](../phase-945-centralizer-fidelity/FINAL-MEMO.md) adversaries have tracial visible memory, proving sharp worst squared fidelity B(t)². The sharp nonexpected entangled tests of ECS2 also have tracial visible memory.

For 0<t<1 even requiring nonzero cross terms between unequal-weight hidden sectors does not raise the infimum. Start with CRF3 at rational bias b>t tending to t. Append an independent hidden bit with diagonal density d=(2/3,1/3). Mix each full target with weight ε=1−t/b of the common state

    (τ_A tensor d + X_A tensor X_bit /12) tensor σ_old,

where σ_old is the old memory marginal. Positivity follows from the minimum diagonal 1/6. This preserves full memory and trusted marginals, creates nonzero off-diagonal blocks between distinct memory eigenvalues and gives exactly t. To simulate a proposed recovery in the original game, first depolarize the visible qubit with probability ε (A is tracial), then apply the channel and discard the hidden bit. Each resulting target after discarding differs from the original by admixture ε, with root affinity at least √(1−ε) on every test. The chord comparison of MLA1 therefore bounds the proposed worst root by B(b)+√(2−2√(1−ε)). Take b down to t. No uniform coherence strength is asserted.

## Limits

MSR1 needs centrality only on the accessible side, complementary to the expectation assumption in 946. For biased visible memory γ generally fails this condition. The precise break is W Z ξψ=JZξ for a self-adjoint Z representing the restriction. Next test a noncentral accessible vector with both input and output modular rotations. The unrestricted frontier and physical gates remain open.
