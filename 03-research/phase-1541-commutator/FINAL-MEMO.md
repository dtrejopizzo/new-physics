# CLOSED · A sharp full-period theorem for the weighted comparison
## Record check
[Screen](bibliography/). DERIVED. Extend [1540](../phase-1540-signed-kernel/FINAL-MEMO.md) using a rank-two commutator instead of a trace estimate. The derivative saving and flat-pulse obstruction are post-design. Keep unit time I=[−1/2,1/2], b=BT, K_b(x,y)=sin(b(x−y))/(π(x−y)), and the [1539](../phase-1539-spectral-price/FINAL-MEMO.md) per-pulse price. All functions below use Lebesgue measure. X is bounded multiplication by x. Inner products in real notation suffice by complexification.

## CC1541A · PROVED · Positivity for decreasing profiles
Fix any bounded even f positive in the interior and nonincreasing on the right half, not almost everywhere constant. For 0<b≤2π its cosine integral C(b)=∫ f(y) cos(by) dy is strictly positive. Indeed by layer integration each centered interval of length d contributes d sinc(bd/2), positive for 0<d<1 and nonnegative at d=1. Nonconstancy gives a positive measure of proper levels. The same holds below b, hence K_b f is decreasing on the right by its cosine representation and sin(ωx)≥0 there for 0≤ω≤b.

Even the minimum K_b f(1/2) is positive. For each normalized centered interval the contribution divided by b/π is H(b/2,bd/2) of 1540 E. For fixed w=bd/2>0, H(y,w) decreases for y in [0,π] by its integral definition. At y=π it averages sinc over [π−w,π+w]. Pairing points at distances v on the two sides gives sin(v)[1/(π−v)−1/(π+v)]>0 for 0<v<π. This proves strict positivity including b=2π.

## CC1541B · PROVED · Principal eigenvalue without a trace threshold
For every such f set m=f/(K_b f), R=√m K_b √m and ψ=√m K_b f. The weight is bounded by A and ψ>0 almost everywhere with Rψ=ψ. R is positive compact and commutes with reflection. On the odd subspace its half-interval kernel is strictly positive in the interior, since the unweighted difference is

    K_b(x,y)−K_b(x,−y)=(2/π)∫₀ᵇ sin(ωx) sin(ωy) dω.

The commutator XR−RX has kernel
√m(x)√m(y)[sin(bx)cos(by)−cos(bx)sin(by)]/π.
Consequently

    (I−R)Xψ = √m sin(bx) C(b)/π.

The top odd eigenvalue is strictly below one. Its maximizing eigenfunction can be taken nonnegative on the right by replacing its restriction by its absolute value in the Rayleigh quotient and extending oddly. Taking its inner product with the last identity gives a positive right side and a strictly positive overlap with Xψ.

If there were two independent even eigenvectors at one, a nonzero combination h would be orthogonal to √m cos(bx). Parity kills the other commutator moment. Thus Xh would be a nonzero odd eigenvector at one, impossible. So one is simple. To exclude a higher even eigenvalue, vary the cutoff from zero with this same f fixed. The rescaled kernel πK_b/b extends uniformly to the constant one at zero. Its product with f stays bounded away from zero on the whole compact parameter interval by A and continuity. The corresponding normalization leaves R unchanged and yields norm continuity to the rank-one projection onto √f. The ordered second eigenvalue is continuous by the min-max principle. A higher eigenvalue would require this second eigenvalue to hit one, which at the first crossing forces degeneracy since the eigenvalue one persists and the top starts at one. More explicitly, the set where the top is one is closed and relatively open by simplicity and persistence. Therefore R≤I with strict complementary gap for each fixed f. No uniform gap at 2π is asserted.

## CC1541C · PROVED · Slew is preserved
Iterate the clipped map of 1540 A with positive λ starting at zero. Every iterate after the first is positive inside, symmetric decreasing and nonconstant by envelope contact, so A applies. For an S-Lipschitz such iterate vanishing at the endpoints, integration by parts gives (K_b f)'=K_b f'. Using oddness and the positive difference kernel, for x≥0 the absolute derivative is bounded by S times

    (2/π)∫₀^{b/2} sin(2xr)(1−cos r)/r dr
    ≤ (2/π)[∫₀^π (1−cos r)/r dr − ∫₀¹(1−r)(r/2−r³/24) dr] < 1

as a multiplier. For b/2<1 first extend the nonnegative integrand to π. On [0,1] use sin(2xr)≤r and the alternating cosine bound. The last strict inequality is certified in E. Clipping against the S-Lipschitz envelope preserves the cap. The contraction limit has the same Lipschitz representative by uniform compactness. Choose λ for area a as in 1540 A. It is positive since zero gives the zero fixed point. Envelope contact near the endpoints and positive interior follow immediately.

## CC1541D · PROVED · Same displacement, sharp boundary of the comparison
For 0<a<∫E, B and C supply exactly the hypotheses of 1540 C. In detail R≤I gives Q(u)≥∫(1−1/m)|u|². The coefficient is λ/f off envelope contact and at most λ/f on contact where |u|≤f. Subtract Q(f) to obtain a lower bound 2λ(∫|u|−a)+λ∫(|u|−f)²/f. Every pulse reaching angular displacement 2a≤π has area at least a. Equality requires constant axis by B and norm f by the square remainder. Fixed-axis saturation, the cost-eight rim construction and the minimum-time case follow as in 1539. Thus 5 was a certificate limitation. Private F, preparation, hardware losses and train interference remain outside this price.

The spectral statement B cannot extend uniformly over these profiles to any larger connected cutoff range. For f=1 at 2π, C vanishes and Xψ is an additional eigenvector by the same identity. K_b 1 is strictly positive at 2π by the interval argument in A, hence remains so just above. Also C(b)=2sin(b/2)/b<0 just above, while ∫ x sin(bx) dx remains strictly positive by continuity from 2π. At any sufficiently close fixed b>2π replace one by the idle trapezoids f_n=min(1,n(1/2−|x|)). L¹ convergence gives uniform convergence of K_b f_n and preserves both strict moment signs for large n. Then

    ⟨Xψ,(I−R)Xψ⟩=C(b)∫ x f_n(x)sin(bx) dx /π < 0

using the corresponding normalized weight. These are admissible finite-slew profiles, scalable to a specified area. This disproves the all-profile inequality beyond the boundary. They need not solve the slack pulse equation, and the negative test alone does not preserve the physical endpoint.

## CC1541E · NUMERICAL · Uniform derivative certificate
[Exact calculation](experiments/local.txt). The subtracted integral is 1/12−1/480. Integrate the alternating cosine expansion through index seven at the rational upper endpoint 3.1416 (the integral increases). The omitted terms start negative with decreasing magnitudes. Divide by the lower π bound 3.1415, both bounds checked with the arctangent identity of 1539 E. The normalized derivative multiplier is at most .997634. No eigenvalue sampling is involved.

## Decision
Test the physical constrained second variation beyond 2π, including the cost of restoring the target displacement and saturation of actuator caps. Failure for arbitrary profiles cannot settle that question. Priority and all four gates remain OPEN.
