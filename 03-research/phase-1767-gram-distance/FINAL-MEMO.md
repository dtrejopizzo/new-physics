# CLOSED · A separable distance for simultaneous estimation
## Record check
[Screen](bibliography/). Reopen [1766 E](../phase-1766-modular-stability/FINAL-MEMO.md) by testing the full matrix of commutant correlations. The finite scale bracket, subalgebra comparison and quantitative Tiles witness were developed during analysis. Priority OPEN.

## GD1767A · PROVED · Objects and law
Let N act as a von Neumann algebra on H, Ω any unit vector, x₁,…,x_m arbitrary vectors, and K a nonempty compact subset of real m-space of radius bound R about zero. No separating hypothesis. Define E_K as the infimum, over finite POVMs F_j in N and reports t_j in K, of
    Σ_{j,i} ‖√F_j (x_i−t_ji Ω)‖².
This is the joint pointer error for x_i=A_i Ω. It also makes sense for tangent vectors with no bounded representative. General K-valued POVMs give the same infimum by uniform finite quantization of first and second moments. In a Naimark dilation the expression is the sum of squared distances from dilated x_i to commuting reports acting on the dilated Ω, by expansion.

For λ>0 let G_λ be the normal positive functional of the vector tuple ξ=(λΩ,x₁,…,x_m) on M_{m+1}(N′), that is G_λ(T)=Σ〈ξ_i,T_ij ξ_j〉 with inner products linear in the second slot. Use the cone of finite sums
    Σ_j (r_j r_jᵀ) ⊗ ψ_j,     r_j=(λ,t_j), t_j∈K,
meaning evaluation by Σ_{j,i,k} r_ji r_jk ψ_j(T_ik) for positive normal ψ_j on N′, without trace normalization. This is a restricted real separable cone. Let D_λ be the infimum squared Bures distance from G_λ to the cone: minimize squared vector distance over common normal representations realizing the two functionals, and over the second functional. Zero summands are allowed. Replacing the cone by its Bures closure leaves the distance unchanged (the common-representation distance obeys the triangle inequality by identifying the middle cyclic subspaces via their vector functionals and adjoining both orthogonal complements).

Then
    D_λ ≤ E_K ≤ (1+R²/λ²) D_λ.
In fact D_λ is nondecreasing in λ, E_K=lim_{λ→∞} D_λ, and E_K=0 iff G_λ belongs to that closure for any one positive λ. No inverse state or dimension constant occurs. For arbitrary real reports the error equals inf_{R>0} lim_{λ→∞} D_λ for closed balls, by truncating finite-second-moment report functions at the state vector in dilation norm. This order of limits is intentional.

## GD1767B · PROVED · Purification and construction
For a POVM the column map h↦(√F_j h)_j is isometric and intertwines N′ with its diagonal copies. Applying it to every ξ_i preserves G_λ. On the same space choose the comparison tuple whose jth component in coordinate i is r_ji η_j, with arbitrary vectors η_j. Its functional lies in the cone. Choosing η_j=√F_j Ω proves the first inequality.

For the converse take any common representation and any finite cone sum. Realize the cone vector in a direct sum of product tuples r_j⊗η_j using the normal cyclic representations of ψ_j. Any two vector realizations of a functional are unitarily equivalent on the cyclic subspaces by sending Tξ to Tξ' and taking closures (inner products are given by the same functional on T*U). Hence we can move the pair to this direct sum plus an orthogonal remainder carrying zero cone vector. Likewise the realization of G_λ comes by an isometric intertwiner from its original cyclic subspace. Since the algebra contains all scalar matrix units, that subspace is ℂ^{m+1}⊗H₀ for H₀ the closed span of N′ξ_i. Each representation has matrix form by identifying its coordinate subspaces with the first via matrix units. The intertwiner therefore acts by the same column of maps V_j on each H₀ coordinate. Include the orthogonal remainder as another summand with η_j=0 and arbitrary t_j∈K. Extend by zero on H₀ perpendicular. The effects V_j*V_j commute with N′ by intertwining, sum to the projection onto H₀, and are completed by I−P_{H₀} in N, which costs zero.

The joint squared vector distance of the original pair is precisely
    Σ_j [ λ²‖V_jΩ−η_j‖² + Σ_i ‖V_j x_i−t_ji η_j‖² ].
Replacing V_j by √(V_j*V_j) and optimizing η_j gives the same minimum by polar decomposition: components outside the closed range of V_j only add cost. The same variational formula thus holds using arbitrary finite POVMs and arbitrary η_j in H by the first construction. It proves monotonicity. For each j subtract the column t_j(V_jΩ−η_j) from the error column in the second term. The resulting norm squared is bounded by 1+‖t_j‖²/λ² times the bracket by Cauchy. This yields the claimed decoder and the upper inequality. The construction needs no trace or tensor factorization of N with N′.

## GD1767C · PROVED · Frame and restriction consequences
For [1765](../phase-1765-quantum-frame/FINAL-MEMO.md) take K the unit disk and x_i the two full scores applied to Ω. With full access E_K=W−S=4(J−P)/v². In particular at λ=1 the squared distance estimates the gain deficit to a factor two, and every λ gives the same exact zero test. For restricted N⊂M keep the full vectors in the common representation and replace M′ by N′. The error is now W_M−S_N by expanding the linear payoff on N. Its increase equals S_M−S_N; the enlarged commutant records the lost information. At each fixed λ restriction of the larger commutant functionals to the smaller algebra preserves the cone inclusion and can only reduce Bures distance by retaining the same vector pair. The difference of limits, not necessarily a finite-scale difference, gives the exact loss. This is a decision-dependent result.

For the tracial rail hit in 1765 D, x₁=aXΩ, x₂=aYΩ. Here D_λ=a² for every λ>0. Indeed minimizing over η_j subtracts from λ²+2a² the sum of
    ‖√F_j (λ²Ω+a(t_j1 X+t_j2 Y)Ω)‖²/(λ²+‖t_j‖²).
Each term is at most ω(F_j)(λ²+a²) by the operator norm bound λ²+a‖t_j‖ and scalar Cauchy. The X spectral signs with reports (±a,0) attain equality. Thus the bound sees a nonzero obstruction even with zero scalar mean commutator.

## GD1767D · PROVED · Quantitative obstruction outside domination
Reuse [1766 E](../phase-1766-modular-stability/FINAL-MEMO.md), with both nonzero-index maps scaled by 1/2. The integer Gram check below gives λ_min(V₀*V₀)≥4 det/(Tr)²>1 before scaling the others, since the other two eigenvalues have product at most (Tr/2)². The prescribed columns before scaling have norm ≤1, and the zero-corner Hermitian extension has norm ≤2 by splitting its diagonal and off-diagonal parts. Thus the scaled scores are contractions.

Every normalized product vector in ℂ³⊗ℂ³ has squared projection at least δ=1/81² onto the five excluded Tiles rays. Indeed any three normalized local vectors have squared determinant ≥1/12 by the enumeration below, hence smallest squared singular value ≥1/27 by the same trace bound. For each local unit vector at least three of the five squared overlaps are ≥1/81, since otherwise the three smaller ones would sum to less than 1/27. The two sets of three intersect under the Tiles pairing. The projection bound extends by linearity to all positive separable operators.

At ρ₀ represent Ω by V₀/√19 in the space of four-by-three matrices with Hilbert–Schmidt inner product, N acting on the left. For λ=1, undo the real congruence of the three coordinates by (Rᵀ)⁻¹ where R has columns (1,2,3)ᵀ, e₁/2, e₂/2. Its squared operator norm is ≤61 by the Frobenius check. The filtered tuple has density P/19 on the coordinate and right matrix factors, since its columns are precisely the three block columns of the real projection P divided by √19. In any common representation the same density holds by restriction of vector expectations (the algebra here is a full nine-dimensional matrix action, with possible multiplicity). The filtered cone vector still has separable density. Thus the filtered first vector has squared norm 4/19 and lies in the P subspace, while the filtered comparison vector has at most fraction 1−δ of its squared norm there. Cauchy and minimization over the latter norm give squared distance at least 4δ/19. Undoing the filter cost gives, uniformly over report radii,
    E ≥ D₁ ≥ 4/(19·61·81²).
By the same state mixture argument as in 1766 E the unbounded-report error for faithful ρ_s=(1−s)ρ₀+s I/4 is at least (1−s) times this constant even as c→0. This family is not an example of the order-dominated Bayesian case.

## GD1767E · NUMERICAL · Decision
[Exact replay](experiments/local.txt) checks orthogonality, all ten local triples, Gram trace and determinant, inverse filter and the rational floor. The abstract proof is analytic. OPEN — computational witnesses in infinite algebras, independent novelty and physical access. No pillar closed.
