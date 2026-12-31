# Uniform modular loss and a discontinuous observable error
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1839](../phase-1839-infinite-obstruction/INFINITE.md), [1828A,H](../phase-1828-entropy-curvature/CURVATURE.md). Reopen 1839-1 with curvature drop. The simultaneous supremum over order-bounded directions is a post-design strengthening.

## MO1840A · PROVED · Which budget
For faithful normal s on M take all normal Hermitian ℓ with ℓ(1)=0 and −s≤ℓ≤s. Put

    q(t)=sup_y {2 Re ℓ(y)−s(yy*)−t s(y*y)},   t>0,
    K(s,ℓ)=∫₀^∞ q(t) dt/(1+t).

By 1828A this is the relative entropy curvature of s+uℓ at zero. For storage adjoint L:B→M normal unital CP, use the supported output pair sL,ℓL. Schwarz gives pointwise q_out≤q_in. Set

    Δ(L)=sup_ℓ [K(s,ℓ)−K(sL,ℓL)].

This compares the same metric on both sides. K_input minus disclosed SLD information would include an intrinsic term even at identity storage. No such term is charged here. The supremum uses one common order bound, not arbitrary rescaling of the Fisher unit sphere.

## MO1840B · PROVED · A bounded optimizer
In standard form let ξ=H'Ω be the self-adjoint commutant contraction column for ℓ of [1766B](../phase-1766-modular-stability/FINAL-MEMO.md). With D the modular operator, J conjugation, a=JH'J, the commutant Tomita relation gives aΩ=D^(−1/2)ξ. Hence the optimizing form vector of 1828A is

    (D+t)⁻¹ξ = [√D/(D+t)] aΩ.

It is implemented by a bounded y_t in M of norm ≤1/(2√t). Indeed take the weak integral of D^(iu) a D^(−iu) against t^(−iu) sech(πu) du/(2√t). Modular invariance keeps the integrand in M. The scalar transform ∫ exp(iux) sech(πu) du = sech(x/2) follows by shifting the contour up by i, with pole at i/2 contributing 2 exp(−x/2) and vanishing vertical edges. At x=0 the mass is one. Spectral calculus gives the claimed vector. Also q(t)≤min(1,1/t) by testing the resolvent column against D⁻¹ and 1/t, using ||D^(−1/2)ξ||,||ξ||≤1.

## MO1840C · PROVED · A common bound for the entire order interval
Let L pinch a projection p as in 1839A, α=s(p), 0<α<1. For any bounded x,

    |(ℓ−ℓL)(x)| ≤ 2√α ||x||.

Indeed L averages identity and conjugation by U=1−2p. Compare the two vector pairings with Ω and UΩ using H' commuting with U, and ||(1−U)Ω||=2√α. The same estimate holds for s. Evaluate the output supremum at the input optimizer from B. Thus

    0 ≤ q_in(t)−q_out(t)
      ≤ min{1,1/t, 2√α [1/√t + (1+t)/(4t)]}.

Split the integral at b=√α and 1/b. The tails contribute at most 2b. In the middle use ∫₀^∞ dt/(√t(1+t))=π. Consequently

    Δ(L) ≤ √α [2+2π+log(1/√α)].

The bound is independent of the direction, the type and the modular spectrum. No uniform estimate for directions with diverging order bounds follows.

## MO1840D · PROVED · Exact zero and fixed operators
Take M itself as the target algebra. If Δ(L_n)→0 then the stored SLD loss tends to zero in each direction of A. Indeed q is continuous on positive t by the resolvent expression with uniformly bounded derivative on [1/2,2] (at most four for each curve). Nonnegative integral loss tending to zero forces pointwise loss at one to vanish. Twice q(1) is the symmetric Fisher information by 1828B. For the input SLD X, a centered self-adjoint contraction, this loss equals the infimum of squared dilation residuals in [1838A](../phase-1838-reference-transfer/TRANSFER.md), with H replaced by X. In fact the output SLD Y is already a contraction attaining the infimum by the real Riesz identity. Hence the argument on the dense commutant core in 1838B gives bounded intertwining convergence on every fixed vector.

These X together with 1 generate M. To see this in the real Hilbert closure of M_sa Ω, any vector orthogonal to Ω and all XΩ has zero real pairing with every self-adjoint commutant column. Indeed center and scale that column and use the SLD pairing, which extends by continuity. Imaginary pairings vanish too since self-adjoint elements of opposite algebras commute. Cyclicity for the commutant forces the vector to be zero. If N is the generated algebra and x=x* in M, take self-adjoint x_k in N with x_k Ω→xΩ. Then x_k→x on the dense core M'Ω. The bounded resolvents at ±i converge strongly by the resolvent identity on (x±i)M'Ω and uniform boundedness. Thus x belongs to N by spectral calculus.

Now [1839E](../phase-1839-infinite-obstruction/INFINITE.md) applies word by word, since each polynomial uses finitely many of these bounded intertwiners. Every fixed contraction admits pointwise approximation, uniformly over reference-norm totally bounded target sets. At Δ=0 the output SLDs are exact lifts by faithfulness of s applied to the residual. They lie in the multiplicative domain as in 1839D. Its supported normal inverse on M is a common stationary return. No separability or trace was required.

## MO1840E · PROVED · Maximal jump
Define b,f,e,j as in 1839A with budget Δ and target M. If M has properly infinite unit, then

    b(0)=f(0)=e(0)=j(0)=0,
    b(t)=f(t)=e(t)=1,   j(t)=1/2   for every t>0.

Indeed for the very same pinching sequence of 1839C, α→0 and C bounds the entire supremum, whereas the partial-isometry witnesses have contraction error tending to one and projection error tending to one half. The constant returns give the reverse bounds. These are worst-channel suprema. The phenomenon is compatible with predual recovery of each tangent by [1828H](../phase-1828-entropy-curvature/HYBRID.md). The observables most damaged send typical input into sectors of negligible reference weight. The tested perturbations are unable to populate those sectors with order-one probability.

## MO1840F · PROVED · One stationary return and a target-dependent modulus
Post-design strengthening of D. Use the common stationary R of 1828H and T=LR. For each contraction x and b' in the commutant put ε=||xΩ−b'Ω|| and d=||x−T(x)||_s. Schwarz and stationarity give

    d² ≤ 2 Re ⟨xΩ,(x−T(x))Ω⟩ ≤ 2ε d + 8||b'||√Δ.

Indeed the functional y↦⟨b'Ω,yΩ⟩ splits into two Hermitian commutant columns (using the adjoint as appropriate). Each after centering has order bound 2||b'||s. The scalar terms cancel by stationarity and 1828H bounds each centered predual error by 2||b'||√Δ. Hence

    d ≤ 2ε + √(8||b'||) Δ^(1/4).

Take the infimum over b'. Cyclicity makes the right side tend to zero for each fixed x, with the same R for all x. Uniform convergence holds on any class admitting uniform finite commutant approximation cost at every positive tolerance. This includes all reference-norm totally bounded families by finite nets. In contrast, for the witnesses U_n of 1839C, projecting a putative approximation on the left by p_n gives

    ||U_n Ω−b'Ω|| ≥ √(1−α_n)−||b'||√α_n.

Thus for any fixed tolerance below one the required cost diverges. No optimal exponent claim.

## MO1840G · PROVED · Fixed families and actual state pairs
For a finite list of bounded self-adjoint generators with finite integrated q for their centered symmetric tangents, pinching still drives the sum of curvature drops to zero. For each fixed t the output variational expression at any fixed y converges to its input value by 1839A, normality and bounded strong convergence of the pinching maps on each argument. Take the supremum after the lower limit and use Schwarz for the reverse inequality. Dominated convergence with the finite input integral proves the claim. The same holds for countably many probes with summable weighted costs by domination. For directions outside the order interval this assertion concerns the integrated resolvent functional only, without assuming entropy differentiability.

For fixed faithful normal state pairs r,s with finite Araki entropy the actual entropy drop tends to zero as well. Use [401 TAG1](../phase-401-tagged-recovery/FINAL-MEMO.md) with the output pair. The supremum converges by the same fixed-test argument. Subtract 1/(1+t) from the input and output resolvents. Both differences are nonnegative by testing the scalar 1/(1+t), and the input difference integrates to D(r||s). Domination finishes. Hence even adding finitely many such drops to Δ cannot remove E's jump. No assertion for a supremum over all finite-entropy pairs.

## MO1840H · PROVED · Exact target-family criterion
Post-design converse to F. Let X be any nonempty subset of the contraction ball of M. Define

    a_X(u)=sup {||p xΩ|| : x∈X, p projection in M, s(p)≤u}.

Uniform stationary recovery on X as Δ→0 holds iff a_X(u)→0 as u↓0. The same criterion applies to free common returns and separate contraction approximants. No assumption of proper infiniteness is required.

Necessity. Pinch each such p. For any stored contraction y,

    ||x−L(y)||_s ≥ ||p xΩ||−√s(p).

C makes the budgets uniformly small (the bound increases with α on (0,1]). Thus even separate uniform recovery forces the condition.

Sufficiency. For K≥1 put ρ(y)=⟨xΩ,y xΩ⟩ and let ψ=(ρ−K s)_+ be the positive part in the normal Jordan decomposition. Its support p satisfies ψ(1)=ρ(p)−K s(p), hence s(p)≤1/K and ψ(1)≤a_X(1/K)². Since ρ≤K s+ψ, the assignment

    (√K yΩ, y Ω_ψ) ↦ y xΩ

is contractive on its linear domain, with Ω_ψ the standard positive representative. The closure of the domain reduces diagonal M. Extend by zero on its orthogonal complement. The resulting row contraction intertwines M, so its entries b₁',b₂' belong to the commutant. At y=1 we get

    ||xΩ−√K b₁'Ω|| ≤ ||Ω_ψ|| ≤ a_X(1/K).

Together with F this gives one stationary return with worst RMS on X bounded by

    inf over K≥1 of [2 a_X(1/K) + √8 (K Δ)^(1/4)].

Take K large first and then Δ small. Conversely a commutant approximant at tolerance ε and norm B gives ||p xΩ||≤ε+B√s(p), proving equivalence also with the approximation criterion in F. The condition is uniform absolute continuity of the displaced positive functionals ρ with respect to s on projections. For a tracial state a_X(u)≤√u on the entire ball by cyclicity. This does not contradict 1839F, which controls a finite list of directions rather than the supremum used here.
