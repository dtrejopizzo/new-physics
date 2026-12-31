# CLOSED · A modular angle bound beyond expected inclusions

## Record check

[946](../phase-946-modular-fidelity/FINAL-MEMO.md) requires an expectation to identify the lifted state with one channel output. [071](../phase-071-recovery-risk/FINAL-MEMO.md) constructs the transpose channel. [Design](DESIGN.md), [sources](bibliography/). The comparison here is between two lifts of the same cone vector. No priority claim.

## MLA1 · PROVED · Arbitrary inclusions

Use the 944 setting with balanced X,Z threshold t, no expectation. Write L ⊂ K for the qubit-amplified inclusion and ψ,ω for the accessible and full product references as in 946. In their standard forms define

    V n ξψ = n ξω,     W = J_K V J_L,     δ(φ)=||(V−W) ξφ||,

where φ is the accessible joint state. V is an isometry by restriction, extended from the dense reference orbit. W is a linear isometry. Compression R(H)=W* H W belongs to L because W intertwines J_L n J_L with J_K n J_K for n in L, by the left intertwining of V. Hence R is normal unital completely positive. The tracial qubit tensor factor cancels in the two conjugations and V factors with its identity, so R acts on memory alone. It preserves the reference in the state direction. This single map works without knowledge of φ.

For any upper bound d≤2 on δ(φ), put α=2 asin(d/2). With B from [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md), the root fidelity satisfies

    f(ρ, φ composed with R) ≥ cos(min(π/2, acos B(t) + α)).

One can always take d=||V−W||. On a family take the norm restricted to the closed span of its cone vectors. Both are independent of which family member arrives.

Proof. Let η=ξφ=Xξψ with ||X||≤2 as in MFC1. The state χ represented by Vη=Xξω satisfies ρ(X* H X)≤4χ(H) for all effects. The Cauchy–Schwarz step and both moment comparisons of MFC1–2 therefore give f(ρ,χ)≥B(t). No expectation enters these steps. χ need not be produced by a channel common to the family. In contrast Wη represents the actual common output. For every finite POVM its classical affinity between the two lifts is at least Re〈Vη,Wη〉=1−δ²/2 by effectwise Cauchy–Schwarz. The vectors of square roots of outcome probabilities are unit vectors. Their spherical triangle inequality (project both endpoint vectors perpendicular to the middle one and use Cauchy–Schwarz) gives the displayed bound upon taking the infimum. In particular root fidelity is also at least B(t)−d by the triangle inequality for these vectors and their chord distance. No unbounded modular generator estimate is needed.

For a family with bound d choose the better guaranteed channel between this one and [944](../phase-944-fixed-memory-entropy/FINAL-MEMO.md) at the common threshold. This compares lower bounds before observing the input. It does not assert that one channel achieves both statewise estimates.

## MLA2 · PROVED · Exact correlated-register control

Let visible memory be B(C^n) and full memory B(C^n) tensor a classical hidden register j. Include the visible matrix identically in every block. Use faithful diagonal weights p_i q(j|i), all positive and normalized. Any preserving conditional expectation would map every hidden indicator to a scalar by bimodularity and the trivial visible center, forcing q independent of i. Allow distinct rows.

In Hilbert–Schmidt standard form, with trusted qubit indices suppressed, V sends matrix unit e_ik to blocks e_ik √q(j|k) by right multiplication of the reference square roots. W sends it to e_ik √q(j|i) by taking adjoints twice. Thus with η_ik the trusted matrix blocks of the accessible square root,

    δ² = Σ_ik ||η_ik||_HS² Σ_j (√q(j|k)−√q(j|i))².

The operator norm squared is the largest row-pair sum by orthogonality. This is a directly calibratable bound in this model given the classical conditional distributions. For two rows (1/2±ε,1/2∓ε), 0<ε<1/2, it equals 2−2√(1−4ε²), tending to zero. Thus even uniformly over all inputs the certificate approaches B at nonexpected inclusions. For t=2/3 this strictly improves the entropy guarantee for sufficiently small nonzero ε by the strict gap in CRF3 and continuity. For signals block diagonal across distinct rows the defect vanishes exactly. Conversely a nonzero square-root block across distinct rows makes it positive. This tests a certificate, not necessity for optimal recovery.

## MLA3 · PROVED · Sharpness with no expectation and zero signal defect

Take the hidden Bell-slot families of CRF3 and append an independent copy of the preceding correlated register with distinct rows, retaining its visible matrix and hiding its classical label. The full reference is the product over these two experiments. A preserving expectation on the combined memory would again have to send the register indicator to a scalar since the combined visible algebra is a factor. This contradicts the distinct rows. Yet each accessible cone vector factors into the Bell experiment vector and the visible register reference vector. In the Bell experiment V=W by uniform slot replication with coefficient 1/√m. The register reference vector has identical lifts. Hence δ=0 for every family member. The CRF3 upper bound survives since any channel can simulate the fixed visible register input and its extra output can be discarded before the Bell tests. Rational approximation as there proves exact worst squared fidelity B(t)² in the zero-signal-defect class even if expected inclusions are forbidden. Tensoring a common faithful type III factor preserves the construction, the factor center argument and all tests.

## Limits

The corrected bound need not be optimal when δ>0. For example the entropy guarantee already gives one at perfect prediction. The unrestricted intermediate minimax value is still between exp(J(t))/4 and B(t)². Next test whether nonzero lift angle can force strict loss against every recovery by introducing coherent off-diagonal signals across distinct rows. Do not infer a physical detector from the abstract channel.
