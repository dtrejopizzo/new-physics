# A shifted positive functional cannot be similar to an indefinite Hermitian functional
## Record check
[Design](DESIGN.md), [sources](bibliography/), [regular optimum](../phase-1875-centered-response/LAW.md), [bidual equations](../phase-1874-modular-test/LAW.md), [faithful corner](../phase-1877-shifted-range/LAW.md), [bounded metric](../phase-1881-reverse-flow/LAW.md). The crossed product below implements the supplied flow. It is distinct from the continuous core used to obtain the metric.

## FT1882A · PROVED · Strip factorization
Let N be a von Neumann algebra with an ultraweakly continuous real action α, spatially implemented by a strongly continuous unitary group V in a faithful normal representation (as in the invariant GNS setting). Fix an arbitrary bounded invertible T in N. We construct another action β on N and two bounded weakly continuous operator functions L,R on 0≤Im z≤1/2, holomorphic inside, such that for real t

    α_t(T⁻¹ x T) = L(t) β_t(x) R(t),
    L(i/2)=U,     R(i/2)=U*,

with U unitary in N. No analyticity of T is imposed.

In the regular crossed product represent N by π(x)f(s)=α_{−s}(x)f(s), and let A be the injective positive self-adjoint operator whose powers A^(−it) are the left translations f(s−t). Suppress π. The dual action by multiplication unitaries exp(ius) fixes N and scales A by exp(−u). Its fixed algebra is exactly N. Indeed a fixed operator commutes with scalar multiplication operators and also with constant elements of N' and the shifts f(s) ↦ V_{−a} f(s−a), the latter two families commuting with the crossed product generators. Untwist by multiplication by V_s. Now it commutes with scalar multiplications and ordinary translations, hence is constant (scalar matrix coefficients are translation-invariant multipliers). The constant belongs to N since it commutes with the conjugated N' fields: equivalently the original operator lies in L∞(ℝ) tensor N by commutation with constant N' and scalar multipliers, and untwisting preserves this algebra by pointwise implementation. For the latter assertion approximate V_s by step unitaries V_{s_k} converging strongly with their adjoints; each step preserves the algebra. Undoing the twist gives π(N).

Set B=A^(1/2) T⁻¹ on its natural domain. This is a closed densely defined operator with zero kernel and dense range because T is bounded invertible. Write B=U W^(1/2) by polar decomposition, W=B*B. Both are affiliated with the crossed product and U is unitary. The dual action scales W exactly as A and fixes U by uniqueness. Put

    β_t(x)=W^(−it) x W^(it),
    L(t)=A^(−it) T⁻¹ W^(it),     R(t)=W^(−it) T A^(it).

All three expressions are fixed under the dual action for x in N, so β restricts to an action on N and the real factorization follows by cancellation.

To justify imaginary powers on the strip, first test L between vectors with compact log A spectrum on the left and compact log W spectrum on the right. Move the outside powers onto these vectors. The scalar function is entire, bounded on the strip with a cutoff-dependent bound. On its lower boundary the operator bound is ||T⁻¹||. On the upper boundary the matrix elements are those of A^(−it) U W^(it), since A^(1/2) T⁻¹ W^(−1/2)=U on the cutoff domain. For R interchange the two cutoffs. Its upper boundary uses W^(1/2) T A^(−1/2)=U* on the log A cutoff domain, directly from B=U W^(1/2). Three lines now gives cutoff-independent bounds. Density gives bounded weakly continuous extensions, analytic inside, including the stated boundary values. Normal functionals are covered by approximation by sums of vector functionals. The extensions take values in N since any normal functional annihilating N vanishes there by boundary uniqueness from the real axis. The explicit boundary operators are strongly continuous with strongly continuous adjoints along each horizontal edge.

## FT1882B · PROVED · Positivity under similarity
Let F be normal and ψ positive normal on N. Assume F(x)=ψ(α_{i/2}x) for Gaussian smoothings of elements of N. If the normal functional H(x)=F(T⁻¹ x T) is Hermitian, then H is positive.

For a Gaussian β-smoothing x the strip function

    Z(z)=L(z) β_z(x) R(z)

extends the α-orbit of T⁻¹ x T. It is bounded for this fixed smoothing and analytic in the interior by local norm analyticity of bounded weakly analytic operator functions. For clarity, weak continuity of separate factors alone need not give weak continuity of their product at the boundary. Here each factor has strong boundary convergence from inside. Indeed on a small half-disk the scalar maximum principle applied to every matrix coefficient of (L(z)−L(t₀))ξ bounds the norm by the supremum on the diameter plus a uniform bound times the harmonic measure of the arc. The latter tends to zero at an interior point t₀ of the diameter. Shrinking the diameter uses strong continuity along the edge. The same proof works at the upper edge and for R. Thus Z is weakly continuous on the closed strip.

Gaussian-average the real orbit with kernel G_s of variance 2s. The imaginary half shift of that average is the integral of G_s(t−i/2) Z(t). Moving the contour to the top gives the integral of G_s(t) Z(t+i/2), by boundedness and Gaussian decay. Apply the assumed identity and let s decrease to zero. Normality and boundary continuity give

    H(x)=ψ(U β_{i/2}(x) U*)=φ(β_{i/2}x),      φ(y)=ψ(U y U*).

Hermiticity gives the same identity with −i/2. Applied to all complex translates of a Gaussian smoothing (also Gaussian smoothings by splitting the variance), this makes z ↦ φ(β_z x) entire and i-periodic. It is bounded on a period strip by real isometry and boundedness on the imaginary segment. Liouville gives constancy. Hence H=φ on all Gaussian averages and by normality on N. In particular H≥0. For the identity action this reduces to positivity of a Hermitian similarity of a positive functional.

## FT1882C · PROVED · Exclusion throughout the strict low interval
Fix finite d=n+1≥3, m=M−L>0, 0<L<nm, r=√(L/(nm)), M<T_budget<m[2+(n−1)r]. Use faithful normal diagonal stars with unrestricted quadratic reports. Suppose the losses approach the harmonic upper bound of FB1857A. In every free ultralimit the optimal regular classifier success of CR1875A is strictly less than m.

Otherwise MR1874A and SR1877A give the faithful invariant corner, the shifted normal responses F_j with positive ψ_j, and a partition e_j. Choose a nonzero e=e_j. The first part of RF1881B uses only the pinching identity and the strict sign, independently of any proportional clock. In the Haagerup core it gives F_j=Dω and a bounded invertible T with

    √ω=√|H| T,    H=√ω D √ω,    T F_j=H T,

where D=zB_j⁻¹−I is strictly negative on e, and ω has full support. Here z is the budget coefficient of MR1874A. Crucially T belongs to the input corner itself: the dual action of the continuous core scales √ω and √|H| by the same factor since both have grade one half. Full support makes the bounded factor unique. Hence it is fixed, and fixed points are the original algebra by the regular representation argument in A applied to the modular action.

The Hermitian density H corresponds by cyclic pairing to x ↦ F_j(T⁻¹ x T). Part B makes it positive. But the spectral inverse cutoffs of √ω then give D≥0, contradicting e≠0 as in RF1881B. This uses no tail hypothesis, no proportionality and no lower spectral cutoff on the reference density.

## Consequences and limits
In particular no approaching subsequence admits uniformly norm-continuous bottom functional orbits, or tight relative log score laws, by MR1874A and RS1873A. These conclusions are insensitive to independent faithful spectators. The putative exceptional limiting classifiers of 1877–1881 are now excluded under the full regular success assumption, not realized examples of divergent physical spectra. No minimum positive loss of regular classification uniform over ultralimits is proved. The existence of approaching sequences for d≥3 below threshold remains open. The binary chain is consistent because it does not preserve full regular success. This result concerns one class of local estimation problems and does not identify a universal preparation uncertainty law.
