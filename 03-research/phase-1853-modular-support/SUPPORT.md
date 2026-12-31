# When the shared port is lossless
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1852](../phase-1852-entropy-star/STAR.md). Change the label coupling, keeping all separate gains. Use the standard form of the input algebra A with natural vectors ξ_r. Modular action means the automorphism group of a faithful normal state, with no physical time identification.

## MS1853A · PROVED · Label coupling
Keep the faithful normal inputs and finite entropies of ES1852A. Allow any joint law of uniform labels u_j in (0,1). Put t_j=(1−u_j)/u_j, Z=1+Σ t_j. The classical label is available. Conditional on it use

    σ=diag(s,t₁r₁,…,t_d r_d)/Z,
    m_j=(e₀ⱼ+eⱼ₀)⊗(r_j−s)/(2u_j√Z).

Equal labels reproduce 1852. Use projectors on f₀/√Z−Σ θ_j f_j/(2u_j) paired with s and √(t_j/Z) f_j+θ_j f₀/(2u_j√t_j) paired with r_j, then normalize. The quadratic remainder mass is a=Σ θ_j²/[4u_j²(1−u_j)]. The normalization error relative to the affine tangent is bounded by min(a,1)(2+Σ 2|θ_j|/√u_j), which alone need not be little-oh of |θ|. Therefore use these projectors only where all u_j and 1−u_j exceed √|θ| and use σ elsewhere. The deleted derivative has norm o(|θ|) by dominated convergence since u_j^(-1/2) is integrable. On the retained region the integrated remainder is O(|θ|^(3/2)) by integrating each marginal. This gives a predual differentiable model.

For report block x=√Z y/u_j, the local objective is

    [2 Re(r_j−s)(y) − s(yy*) − t_j r_j(y*y)]/u_j²

Indeed The cost of x is [s(xx*)+t_j r_j(x*x)]/Z. Hence take x=√Z y/u_j throughout the optimization. The linear coefficient 2/(u_j√Z) then gives the displayed expression. By ES1852B the separate optimum equals D_A(r_j||s) for every coupling. The same compact exhaustion works on interior label cubes. TD1851B gives joint attainment. Call the sum of separate optima minus joint optimum C.

## MS1853B · PROVED · The input projection
For each r=r_j define p_r as the smallest projection in the centralizer of s supporting r−s, meaning (r−s)(x)=(r−s)(p_r x p_r) for all x. It exists by taking the join of the s-modular translates of the support of |r−s| (Jordan decomposition). Equivalently it is the smallest projection p with

    p η_r(t)=η_r(t) for all t>0,
    η_r(t)=[(1+t)(Δ_{s,r}+t)⁻¹−1]ξ_r.

Here is a proof of the equivalence. The latter projection is onto the closed span of A'η_r(t). The spectral functions (1−λ)/(λ+t) span densely the cyclic spectral space off λ=1. Indeed orthogonality gives a finite complex measure after multiplying the test density by (1−λ)/(1+λ). Its total mass vanishes at t=1 and its Stieltjes transform vanishes by subtraction and continuity. Derivatives at 1 give all moments in (1+λ)⁻¹, hence the measure vanishes by polynomial density. The same space is spanned by (λ^{ia}−1) for real a by Fourier uniqueness on log λ (a constant transform forces a mass at zero).

Write U_a=Δ_{s,r}^{ia} Δ_r^{-ia}. These unitaries belong to A and satisfy U_{a+b}=σ_a^s(U_b) U_a. Indeed in the standard matrix amplification with diagonal state (s,r)/2 the modular operator acts on block i,k by Δ_{i,k}, directly by closing the block Tomita maps xξ_k↦x*ξ_i. The modular image of matrix unit 12 has entry U_a by acting on column 2. Apply the modular group law to that entry. Since Δ_r^{ia}ξ_r=ξ_r and A'ξ_r is dense, the span projection above is the join of range projections of U_a−1. Denote it by p. Each U_a acts identically on 1−p. The group law shows σ_a^s(U_b)=U_{a+b}U_a* also does, so σ_a^s(p)≤p and inversion gives equality. The block action gives σ_a^s(x)U_a=U_a σ_a^r(x), hence p centralizes r too.

The off-one spectral space argument also gives (1−p)(ξ_s−ξ_r)=0 by Δ_{s,r}^{1/2}ξ_r=ξ_s. Thus r and s agree on the complementary corner and both kill cross terms. Conversely if q centralizes s and supports the difference it centralizes r too. In the relative form optimization of A replace y by qy. The linear term stays fixed, both quadratic costs split orthogonally by rows because q centralizes s. The unique maximizing vector in the form completion is η_r(t) by the centered square completion of ES1852B and TAG1. Therefore qη_r(t)=η_r(t), proving minimality.

## MS1853C · PROVED · Exact independent-label criterion
For independent uniforms,

    C=0  iff  p_{r_j} p_{r_k}=0 for every j≠k.

Sufficiency applies to every coupling. In each separate optimization use only qy as in B. The corresponding bounded Hermitian star reports commute since their shared-row ranges are orthogonal. Their joint spectral measurement approximates the sum arbitrarily well. Attainment follows from A.

For necessity take the attaining record with real posterior reports T_j and a normal Naimark dilation V with commuting multiplication operators T_j on the dilation space. More explicitly represent the input on the label L² space with fiber the direct sum of d+1 standard spaces. The dilation of the POVM is obtained by completing simple outcome functions with vector coefficients under the POVM inner product. The commutant acts on coefficients, bounded by its operator norm by positivity on disjoint pieces, intertwines V and commutes with all spectral projections. No fiber disintegration of the POVM is needed.

Represent σ by the sum of vector states on h₀=f₀ξ_s/√Z and h_i=f_i√(t_i/Z)ξ_{r_i}. For each j take bounded Hermitian single-edge approximants H_n from A with gains tending to its separate optimum. Then

    Σ_i ||T_j Vh_i − V H_n h_i||² → 0.

Indeed the tuple H_n h_i converges to the real Riesz score tuple by square completion. The squared norm of the first tuple is the same separate optimum by saturation. Its real pairing with the limiting score tuple equals that optimum too. To see this first truncate T_j to bounded reports. Compression is a bounded Hermitian input, so the pairing equals m_j of the compression by Riesz representation. Remove truncation by L² convergence and the posterior identity. This argument uses only vector domains, never products of unbounded reports.

Thus T_k Vh_j=0 for k distinct from j and

    T_j Vh_j = V [ f₀ √t_j η_{r_j}(t_j)/u_j ].

For the latter formula the integrated local square shortfall controls the squared bottom-column error by the t_j term in the relative form norm of B. Both identities extend by multiplication by arbitrary bounded label functions and any common commutant coefficient b' in A'. Consequently the displayed images for distinct j,k with independent coefficient choices are orthogonal. One belongs to the kernel of T_k by strong commutation and the other is in its range. Testing bounded label functions yields pointwise orthogonality almost everywhere for each fixed coefficient pair. Continuity of η on positive t and full product support imply orthogonality for every pair of positive arguments, without a common exceptional set assumption. Now apply B. In fact full pairwise support suffices. With synchronized labels this argument tests only equal arguments.

## MS1853D · PROVED · Raw support fails
In four dimensions take s=I/4+(e₁₃+e₃₁)/16 and perturb separately by (e₁₁−e₂₂)/16 and (e₃₃−e₄₄)/16. Each density is faithful by the norm bound 2/16<1/4. Raw supports are disjoint. Any projection commuting with s containing the first support must contain basis vector 3 by applying s to vector 1. The second contains vector 3 already. Hence C>0 for independent labels. With diagonal s=I/4 the same perturbations give C=0.

Combining C with ES1852C on N gives exact total saturation iff there is common recovery fixing s and the restricted modular supports are pairwise orthogonal. This concerns supplied registers. It does not prove necessity for synchronized labels or an intrinsic incompatibility of the bare input family.
