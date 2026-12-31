# An analytic modular test for the harmonic endpoint
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SA1856B](../phase-1856-star-allocation/ALLOCATION.md), [PG1862A](../phase-1862-purity-gap/PURITY.md). Reopen 1862-4 without an ambient trace. All numerical constants below are analytic bounds.

## MD1863A · PROVED · A graph estimate on any von Neumann input
Let B be the input algebra of a faithful normal two-edge diagonal star with finite separate Fisher gains. Use the unrestricted quadratic record of SA1856B. Keep M=5, L=1, T=6 exactly. Work in standard form with inner product linear on the right. Let c,b_j be natural vectors of the common and bottom functionals, with their actual masses. Let α be the modular group of the common functional. Write Δ_j for the relative modular operator with closed relative Tomita map x b_j ↦ x* c and Z_j=Δ_j^(1/2). The polar antiunitary preserves norm. Thus the common coordinate of an ideal score is represented after removing this antiunitary by Z_j a_j, where a_j is the bottom score vector. Indeed bounded trials form a graph core by the definition of the relative Tomita closure. For a fixed invertible allocation, the objective of SA1856B (2) in graph coordinates u_j is

    Σ [ ||u_j−a_j||² + ||Z_j(u_j−a_j)||² + ⟨u_j,(E_j⁻¹−1)u_j⟩ ].

The core gives the same infimum by graph continuity. Put ω_j(x)=⟨a_j,x a_j⟩, ν_j(x)=⟨Z_j a_j,x Z_j a_j⟩, so Σω_j(1)=5 and Σν_j(1)=1. Take S=2p−1 with p the support of the positive part of ω₁−ω₂ (ties go to edge two). Set

    B_j=3I±S,  E_j=B_j/6,  D_j=(7I∓9S)/8,  k=3/5,
    Y_j(x)=ω_j(B_j⁻¹ x B_j⁻¹),   Y=(Y₁+Y₂)/2,
    K_j(x)=Y(B_j x D_j B_j),      e=√(12/5−C).

The upper bound follows by evaluating at k a_j exactly as in RL1861C. For e≤1/100 the allocation variation of PG1862A applies verbatim with the Jordan sign of Y₁−Y₂ in B. In detail the inverse remainder is bounded by 36t² for t≤1/12, so 36k²t||Y₁−Y₂||≤e²+36k²Mt². Taking t=e/12 (or sending t to zero for e=0) gives ||Y₁−Y₂||≤1.5e and

    |K_j(x)−ω_j(x D_j)| ≤ 24e ||x||.

For a graph direction v on edge j, optimize the complex scalar step from k a_j in the displayed quadratic. Since improvement is at most e²,

    |⟨v,D_j a_j⟩−⟨Z_j v,Z_j a_j⟩|
       ≤ (5e/2) (||E_j^(−1/2)v||²+||Z_j v||²)^(1/2).

Take x entire analytic for α with norm-entire orbit and v=x* a_j. Then Z_j v=α_{−i/2}(x*) Z_j a_j. Indeed Δ_j^{it} implements α on the left by the standard relative block action [1853B](../phase-1853-modular-support/SUPPORT.md). To continue the identity test Δ_j^{it}x* a_j=x*(t) Δ_j^{it} a_j against vectors spectrally cut off for log Δ_j, where x*(t)=α_t(x*). The left scalar continues by moving the power to the cutoff vector. The right is holomorphic in the lower half strip of depth 1/2 and continuous to its edges by the domain of a_j. Equality continues by reflection of the zero difference across the real boundary. At the lower edge the bounded representing vector on the right proves domain membership by the cutoff core. This uses no product of two unbounded scores.

Define the test number

    δ = max_j sup_x |K_j(x)−ν_j(α_{i/2}(x))|,
    ||x||≤1,  ||α_{i/2}(x)||≤1,  x norm-entire.

The graph estimate and M=5 give δ≤(24+2.5√16)e=34e for e≤1/100. Therefore always

    12/5−C ≥ min(1/100,δ/34)².

## MD1863B · PROVED · The test number cannot vanish
Suppose δ=0. By scaling, K_j(x)=ν_j(α_{i/2}(x)) for every entire test. For notation only, write a functional as a density with multiplication defined by (aYb)(x)=Y(bxa). No trace is presumed. Algebraic expansion as in RL1861C gives

    H=K₁+K₂=9Y−5SYS,     G=K₁−K₂=−(15SH+6HS)/7.

In particular H is Hermitian. Put ν=ν₁+ν₂ and ψ=ν₁−ν₂. Hermiticity forces ν(α_{i/2}x)=ν(α_{−i/2}x) on entire elements. Thus z↦ν(α_z x) is entire and i-periodic by applying the identity to translates. It is bounded on a horizontal period strip by real isometry and continuity on the imaginary segment. Liouville gives constancy. Consequently H=ν is an invariant state. Extension from entire elements uses normality and Gaussian averages of arbitrary elements, which are norm-entire and converge ultraweakly to the original element as the width shrinks.

The function t↦H(S α_t(S)) is the Fourier transform ∫exp(itλ)dμ(λ) of a probability measure. In the GNS space of the invariant state the action is unitary on the cyclic domain, strongly continuous by normality and modular continuity, with unit vector SΩ. The reversed product gives the reflected transform. For τ>0 put

    S_τ=∫ (4πτ)^(−1/2) exp(−t²/(4τ)) α_t(S) dt.

This ultraweak integral is a contraction. Translating the Gaussian kernel by complex z gives α_z(S_τ), norm-entire by L¹ analyticity. Evaluate G at x=α_{−i/2}(S_τ). Its absolute value must be |ψ(S_τ)|≤1. But the two product transforms and the Gaussian integral give

    |G(x)| = ∫ exp(−τλ²) [15 exp(−λ/2)+6 exp(λ/2)]/7 dμ(λ)
           ≥ (2√90/7) ∫ exp(−τλ²) dμ(λ).

Indeed SH evaluates H(xS), the reversed product. The scalar transforms extend after Gaussian smoothing by dominated convergence on compact complex sets. The lower bound tends to 2√90/7>1, a contradiction. Hence δ>0, including for type III inputs.

## MD1863C · PROVED · Spectator invariance and scope
Tensor the model with any independent faithful normal state θ on a spectator algebra, keeping the same derivative on the original system. The ideal graph columns tensor with the natural vector of θ. This follows either from the relative tensor product modular powers for product states (the spectator vector is fixed) or by graph approximation with trials tensored by the identity. For the latter argument, the lifted sequence has unchanged quadratic gains, and the single-direction optima are unchanged by slicing every extended measurement with θ. Hence the sequence converges to the extended ideal scores. Both ω_j and ν_j tensor with θ, using standard product conjugation for the common column. The positive and negative parts tensor too by orthogonal supports, so the specified S lifts to S⊗1. Thus K_j lifts as well.

The normal unital slice by θ intertwines the extended product modular flow with α since θ is invariant. On norm-entire elements this continues by analyticity. The slice contracts both test norms and leaves the tested scalar unchanged after reduction. Lifting x to x⊗1 gives the reverse inequality. Therefore δ is unchanged, unlike the purity in 1862.

Every fixed faithful normal model in this star class has C<12/5. This does not give a universal margin. The lower bound from the two-scale family and the possibility of a sequence with δ tending to zero remain. In particular the shifted Gaussian test used in B can cost exp(1/(16τ)) in norm. The result concerns the tagged decision model and makes no assertion of physical realization or novelty.
