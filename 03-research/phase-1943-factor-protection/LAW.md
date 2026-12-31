# Exact protection against internal subeffects in factors
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1942 A,D](../phase-1942-infinite-refinement/LAW.md), [1941 A](../phase-1941-frame-criterion/LAW.md). Reopen 1942-1. Use the standard form theorem for von Neumann algebras (each positive normal functional has a vector representative in the natural cone, faithful states have cyclic representatives), the normal Jordan decomposition and spectral calculus. No finite trace, minimal projection or separability of the algebra is assumed.

### Statement
Let M be a von Neumann factor, X an effect, ρ a normal state with p=ρ(X)>0. A refinement is a positive ultraweakly countably additive measure F of total X. For every measurable B an attack satisfies 0≤D(B)≤F(B), with D itself a positive measure. The same F can enforce

    ρ(D(Ω)) ≤ p e whenever D(Ω) ≤ e I,  for every 0<e<1,

if and only if ‖X‖=1. Necessity holds even for a single interior e by scalar thinning as in 1942. The following proof constructs one record on a countable product of finite alphabets. The result uses unrestricted calibration on the factor and permits non-scalar internal attacks.

## FP1943A · PROVED · Balanced extraction
For a self-adjoint normal functional δ write

    bδ(E)=sup{|δ(Y)| : 0≤Y≤E}.

Suppose δ(1)=0 and μ is positive normal with −μ≤δ≤μ. For every η>0 and any effect R with δ(R)=0 and μ(R)>0, there is E≤R with μ(E)>0, δ(E)=0 and bδ(E)≤η μ(E).

First work on the support of R with functionals pulled back by Z↦√R Z √R. This is a factor corner. The map identifies its effect interval with [0,R] by the bounded-form proof of [1935 A](../phase-1935-merged-miss/LAW.md) and reflects order. The same argument for a rectangular factorization Y≤aa* gives Y=aZa* with 0≤Z≤1 in M: use the polar decomposition of a and the support interval for aa*. Thus it suffices to treat R=1 in the corner. If δ vanishes take the identity.

Otherwise both Jordan parts are nonzero with orthogonal support projections. Choose nonzero equivalent subprojections u,v of their respective supports. Indeed the off-diagonal corner between two nonzero projections in a factor cannot vanish, since the closed span of the algebra acting on either projection has central support one. Polar decomposition gives the desired partial isometry w with w*w=v and ww*=u. On uMu put α(Z)=δ₊(Z), β(Z)=δ₋(w*Zw). These are faithful positive normal functionals. In a common standard form write ξ,ζ for their unit vector representatives after normalization. By cyclicity of ζ choose b in uMu with b*ζ arbitrarily close to ξ and of norm one after scalar rescaling.

Set a=u+√(α(u)/β(u)) w*b. For Z in the unit effect interval of uMu, orthogonality of Jordan supports gives

    δ(aZa*)=α(u)[⟨ξ,Zξ⟩−⟨b*ζ,Z b*ζ⟩].

Hence δ(aa*)=0 and bδ(aa*)≤2α(u)‖ξ−b*ζ‖ (extend the definition to bounded positive arguments). To compare this with μ one must not assume μ≥|δ|. Instead au=a and a*u=u, so the u compression of aa* is u. Cross terms of μ can in principle cancel. Replace a by u−√(α(u)/β(u)) w*b if necessary. The two values of μ(aa*) average to at least μ(u)≥α(u), and the displayed difference is unchanged. Choose the larger sign and scale aa* down to an effect. This proves the assertion.

## FP1943B · PROVED · Finite partition lemma
For positive normal φ,ψ and effect R, every ε>0 permits a finite decomposition R=Σ E_j with

    Σ b_{φ−ψ}(E_j) ≤ |φ(R)−ψ(R)|+ε.

When the two masses agree use A with δ=φ−ψ, μ=φ+ψ. Repeatedly remove a balanced piece carrying at least half the supremal admissible μ mass of a piece in the current remainder. If a positive limiting μ mass remained, the decreasing remainder would converge strongly to a balanced remainder of that mass by normality. A would give a fixed positive-mass candidate throughout, impossible by summability. Stop with remainder mass ≤ε/2 and include it, using bδ≤μ on it. Take η μ(R)≤ε/2, treating zero mass trivially. For unequal masses scale down the larger functional to match on R. The discarded positive functional contributes at most its mass on R to the sum. This proves the estimate, including the case of one vanishing mass.

## FP1943C · PROVED · Nested protection
Work in the support corner of X, writing 1 for its identity and φ(Z)=ρ(√X Z √X)/p. We construct a POVM G there such that

    φ(Z) ≤ ‖√X Z √X‖

for every total Z of a positive submeasure of G. Then F(B)=√X G(B) √X works: pull any D back through the support order isomorphism. Uniqueness gives finite additivity and preservation of increasing suprema gives countable additivity. In fact the construction controls any such Z that decomposes below the cells at each level, even without consistency between these decompositions.

If the spectral projection at one is nonzero choose a normal state ψ supported there. Start with the root 1. At each level apply B within each parent to φ,ψ with total errors across all parents less than η_k for a summable sequence of positive numbers. **A refinement alone need not remove previously accumulated mass mismatch.** In this equal-mass case use specifically the balanced construction of B including its balanced remainder, so every child has exactly equal masses. Then for Z decomposed below the cells |φ(Z)−ψ(Z)|≤η_k at each level, and ψ(Z)=ψ(√X Z √X). Let k tend to infinity.

Otherwise let q_k be decreasing nonzero spectral tails above 1−δ_k with δ_k↓0, chosen so q_k−q_{k+1} is nonzero and t_k=φ(q_k)→0, t_1<1. Such choices follow by strong decrease to zero and norm one. Maintain each level-k cell E in the form

    E=R_E+c_E q_k,   R_E supported outside q_k,   c_E=φ(E).

This holds at the root. Choose any normal ψ_k supported on q_k−q_{k+1}. For each parent put H_E=E−c_E q_{k+1}. Then φ(H_E)=c_E(1−t_{k+1}) and ψ_k(H_E)=c_E. Use B to split all H_E into children pieces R_j with total b_{φ−ψ_k} cost ≤t_{k+1}+η_k. Restore the reserved tail by setting

    E_j=R_j+c_j q_{k+1},   c_j=φ(R_j)/(1−t_{k+1}).

Coefficients sum to c_E in each parent and the invariant propagates. For any decomposition Z=Σ Y_j with 0≤Y_j≤E_j, write q=q_{k+1}. The sum of the outside blocks (1−q)Y_j(1−q) has φ and ψ_k values differing by at most t_{k+1}+η_k. The ψ_k value is unchanged by this cut. For φ, the omitted diagonal and cross terms in Z cost at most t_{k+1}+2√t_{k+1} by Schwarz since 0≤Z≤1. Thus

    φ(Z) ≤ ψ_k(Z)+2t_{k+1}+2√t_{k+1}+η_k
         ≤ ‖√X Z √X‖/(1−δ_k)+2t_{k+1}+2√t_{k+1}+η_k.

The last inequality follows by bounded inversion of √X on q_k, testing the compression there. Let k tend to infinity. No normal maximizing state is used.

In either case, pad each finite level's branching by zero effects to use common finite alphabets. The consistent cell effects define G: for each positive normal functional the cylinder masses extend to a finite measure by countable product extension. Uniqueness gives additivity in the functional. For each event the resulting positive linear map on the predual is bounded by the identity on positive functionals, hence represented by an effect in the algebra by predual duality. This gives the required ultraweak additivity. Only the countably many levels enter the bound.

## FP1943D · PROVED · Consequences and failure outside factors
For the 1941 finite tight-frame game with arbitrary ancillary factor A, full accessible M_d tensor A, normal τ and the same small budget, exact attainment of the local optimum under total calibration is equivalent to existence of n effects summing to I with norm one and correct expectation p each. Necessity is the equality argument of 1942 B using the finite matrix slice. Sufficiency follows by C on each effect separately and uniform fallback. This concerns attainment, not equality of suprema. In particular the faithful properly infinite trine nonattainment in 1940 persists.

Central support matters. On the two-point algebra take X=(1,1/2) and ρ the second coordinate. For every refinement delete only on that coordinate by fraction min(1,2e). This satisfies the global operator constraint but exceeds ep. Thus the unrestricted norm-one statement fails for general algebras with center. The factor proof uses equivalence of nonzero subprojections in A, not the existence of rank-one projections. It applies in types II and III.

## FP1943E · NUMERICAL · Boundaries
[Script](checks/control.py), [output](experiments/control.txt). Scalar consistency checks only. No numerical approximation of the standard form or continuum measure is claimed. The argument requires normal inputs and calibration over all states, and gives no small physical alphabet or rate for the partition lemma.
