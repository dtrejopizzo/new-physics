# A fixed-tuple RMS converse
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1835B–E](../phase-1835-recovery-rigidity/RIGIDITY.md), [1834E](../phase-1834-weighted-stability/STABILITY.md). Reopen 1835-5 with a localized test. Repeating a lazy channel alone would only give the earlier correlation estimate with a changed budget. We use additional admissible channels instead.

## RG1836A · PROVED · From recovery to an inner gap
Keep precisely 1835B's e, faithful reference, fixed finite centralizer tuple H of m centered symmetries, generated finite algebra A and induced trace τ. Assume e(t)≤C√t for all t (a local bound extends by e≤2). Write E(ξ)=Σ ||H_j ξ−ξ H_j||² in a normal Hilbert A-bimodule. Norms on A below are tracial L² unless indicated. Let Z be trace-preserving projection onto the center. Equivalently Zx is the L² projection onto conjugation invariants, in the closed convex hull of the unitary orbit by minimum norm. For bounded x this stays bounded by weak compactness, commutes with A and preserves all central pairings. These facts give the center-valued trace identity.

For any projection p store with the pinching map x↦pxp+(1−p)x(1−p) followed by inclusion in M. By 1835B's tracial score computation its loss is E(p), the sum of squared off-diagonal norms. Every return has diagonal range after storage, so for any unitary u,

    ||[p,u]||₂² ≤ C² E(p).

Averaging upu* towards Zp gives ||p−Zp||₂² ≤ C² E(p). This use of the best possible return requires no attainment.

Extend to bounded self-adjoint x with Zx=0. Put y=x|x| and p_t=1_(t,∞)(y). Conditional on the center draw independent copies a,b of the spectral variable of x. Concretely their joint law on continuous products f(a)g(b) is τ(Z(f(x))Z(g(x))), obtained first on finite spectral partitions and then by bounded approximation. Thus

    ∫ ||p_t−Zp_t||₂² dt = E_prob abs(a·abs(a)−b·abs(b)) /2 ≥ ||x||₂²/2.

Here the absolute value encloses the difference of the signed squares. Indeed |a·abs(a)−b·abs(b)|≥(a−b)²/2 and the mixed moment vanishes. For each j use instead the joint spectral law of left x and right x on the unit vector H_j in L²(A). Its marginals are both the law of x. Integrating squared differences of threshold indicators yields the absolute difference of signed squares, bounded by (abs(a)+abs(b)) abs(a−b). Cauchy–Schwarz gives

    ∫ E(p_t) dt ≤ 2√m ||x||₂ √E(x).

Consequently ||x−Zx||₂ ≤ 4C²√m √E(x) for all self-adjoint L² elements by centering and truncation. This is an inner estimate only.

## RG1836B · PROVED · A localized channel test
Let ζ have equal left and right vector densities h≤1/2 relative to τ, with h positive. Suppose a central projection p satisfies (1−p)ζ(1−p)=0. Write d for distance to central vectors. We claim

    d(ζ)² ≤ 16 C √(τ(p) E(ζ)).

Complete ζ to a bitracial unit vector ξ=ζ ⊕ √(1−h) using the standard bimodule. For a generator H, h−HhH is the density difference for ζ and HζH. Testing against a self-adjoint L²-unit bounded element and expanding the difference gives L² norm ≤√2 ||ζ−HζH|| since both densities are bounded by 1/2. On [0,1/2] the function √(1−t) has Lipschitz constant 1/√2. This also bounds L² differences by the joint left-right spectral law on the identity vector. Thus E(ξ)≤2E(ζ).

Use the lazy channel P of 1835B for ξ, with loss ≤E(ζ). Put u=1−p+v for any unitary v of pA. For any stationary return R, trace preservation cancels the identity term in the correlation deficit. As ||u−1||₂≤2√τ(p),

    ||uζ−ζu||²/8 ≤ 1−Re τ(u* P R(u))
                     ≤ 2√τ(p) ||u−P R(u)||₂.

The first inequality is the correlation step of 1835B before replacing the deficit by RMS. Take near-optimal returns. The projection of ζ onto invariants of this restricted group is exactly its central projection. Indeed the two off-diagonal corners have no invariants by the sign on p, the p,p corner requires centrality there and the remaining corner is zero. The convex hull argument proves the claim.

## RG1836C · PROVED · Necessity without a factor assumption
If the unrestricted 1834E gap fails, take unit vectors orthogonal to central vectors with E tending to zero, in possibly varying normal bimodules. Replace each by its direct sum with its conjugate divided by √2, giving equal left and right densities h in positive L¹ with τ(h)=1. The conjugate swaps actions with adjoints, preserving the orthogonality and cost. Suppress sequence indices. We show this is impossible.

First ||h−HhH||₁≤2||ζ−HζH|| by vector-state expansion for these unit vectors ζ. For positive L² elements a,b, ||a−b||₂²≤||a²−b²||₁. Indeed test a²−b²=a(a−b)+(a−b)b against sign(a−b) to get τ(|a−b|(a+b)), which dominates τ((a−b)²) by splitting into positive and negative parts and using positivity of a,b. Hence E(√h) tends to zero. By A, z=Z√h satisfies ||√h−z||₂→0 and ||z||₂≤1.

Let q be the projection where √h≤2z (commuting affiliated operators). Then τ(h(1−q))≤4||√h−z||₂². The vector η=qζq differs by o(1) in norm from ζ by the two marginal bounds. Thus d(η)→1 and E(η)→0 by boundedness of the finite commutator tuple. Both densities of η are equal by conjugate symmetry and bounded by qhq≤4z² (dropping the opposite projection increases each positive functional).

Decompose by central p_k=1_(2^(k−1),2^k] applied to z, k integral, and r_k=1_(0,2^(k−1)] applied to z. Put

    η_k=p_k η p_k + p_k η r_k + r_k η p_k.

These mutually orthogonal blocks exhaust η since its densities vanish on z=0. Each block projection commutes with left and right actions and reduces the central subspace. Consequently both E and squared distance add. The two marginal densities of η_k agree and are ≤4·4^k. Indeed for either action the block projection commutes with that action, so its functional is dominated by that of η and supported on p_k+r_k. Apply B to η_k / √(8·4^k) with p=p_k, then rescale. Summing gives

    d(η)² ≤ 16 C √8 Σ 2^k √τ(p_k) √E(η_k)
           ≤ 32 C √8 ||z||₂ √E(η) → 0,

since Σ 4^k τ(p_k)≤4||z||₂². Contradiction. The central weights, including pairs of different sizes, have disappeared from the bound.

## RG1836D · PROVED · Rate equivalence and boundary
Combining C with 1834E and 1835E gives equivalence for the fixed tuple of

1. e(t)=O(√t) as t decreases to zero,
2. a positive generator gap on all normal bimodules,
3. a positive generator gap restricted to unit vectors with both marginals τ,
4. e_dil(t)=O(√t).

Indeed 1 implies 2, 2 implies 3, 3 implies 4 by 1835E, and compression gives 4 implies 1. The theorem also applies inside type III ambient M for the stated centralizer tuple. Its algebra A is finite. This does not extend the theorem to arbitrary modular scores or identify a best constant.

Independent check on 1835D. Pinch only the nth block in the Z basis, leaving the other blocks unchanged (use the rank-one first-coordinate projection supported there). Loss is 2^(−n) sin²(1/n) and testing X supported there gives RMS at least 2^(−n/2). The ratio to square-root loss diverges although qualitative recovery holds. Conversely the Pauli tuple of 1834E has a gap and hence the rate. No general lower rate for every fixed tuple is inferred.
