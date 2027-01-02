# Uniform phase risk with an unobserved reference orientation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SS2512](../phase-2512-shared-standard/LAW.md), [SR2511](../phase-2511-sharp-reference/LAW.md). Replace SS2512F's revealed noise label by a density comparison on the actually observed states.

## LF2513A · CONDITIONAL · Class and claim
Use SS2512A's n independent eight-rail trials with known common survival 0<η≤1, ideal counters and arbitrary unknown relative rotation law. Write m_k=E exp(ikτ), λ=|m₁| and d=1−λ. The two-species input jitter is unknown with 39/40≤z≤1. The risk is worst expected squared shortest-arc error on the mean angle modulo π over the phases and both noise laws at each λ, including all allowed z. Define
    A=1/(nη⁶),  B=1/(nη⁸).
The result below is uniform in n, η and λ. It is not a matching lower bound for every individually fixed pure input. The estimator need not know z or λ.

## LF2513B · PROVED · Two observation scales
The internal eight-particle design of SS2512B has risk ≤C min(1,B). For λ≥.9 use two six-particle cross pairs and one four-particle A pair as in SS2512F. These need six of the eight rails and are jointly measurable. Their moment directions are φ_i+arg m₁ for the two species and arg m₂ for the A pair. The latter follows by averaging the deterministic exchange over τ. The magnitudes before normalization are 2w²η⁶ zλ and 2w²η⁴ |a|² |m₂| respectively, where w=1/6 and |a|≥.95.

The centered second moment gives |m₂−m₁²|≤1−λ². Thus |m₂|≥.62 and the mismatch between arg m₂ and twice arg m₁ is at most arcsin((1−λ²)/λ²)≤4d by the tangent bound and arcsin x≤πx/2. Use half the sum of the two estimated directions minus half the A direction, interpreted modulo π. The normalized-vector variance argument of SR2511D gives risk ≤C min(1,A+d²): each raw vector has squared norm at most four times its acceptance indicator, whose expectation is O(η⁶) or O(η⁴). This proof uses only marginal variances. It does not assume independent outcomes on the same trial.

## LF2513C · PROVED · Choosing without knowing λ
Split into three disjoint batches of comparable sizes for selection, internal measurement and cross measurement. With fewer than six trials bounded loss suffices. In the selection batch use a sixfold signal/reference exchange of the same species and an internal sixfold exchange of the same species on two other signal rails. Normalize each empirical quadrature vector by 2w²η⁶. The two expected vectors have lengths zλ and z. The exchange acceptance bound in SS2512B gives squared vector errors in expectation ≤C A. Divide empirical lengths with the denominator floored at .9 and clip the ratio to [0,1]. The resulting estimate of d by one minus this ratio has mean squared error ≤C A by the norm triangle inequality and z≥.975.

When B≥1 use any bounded estimate if needed as follows: for A≥1 bounded loss suffices, otherwise use the same selection rule below with B replaced by 1. In all cases put B₀=min(1,B) and T=√B₀/20. Use the cross estimate if the estimated d is at most T and the internal one otherwise. For d≤T/2 the internal selection probability is at most C A/B₀ by Markov. Its contribution to risk is O(A) by batch independence. For T/2<d≤2T both designs cost at most C(A+d²) since B₀≤1600d² and d≤.1. For d>2T the probability of choosing cross is ≤C A/d². If d≤.1 its contribution is bounded by C(A+d²) min(1,C A/d²)≤C' A. For d>.1 bounded loss times that probability also costs O(A). Since in this last regime d>2T implies B₀≤100d², all cases yield
    risk ≤ C min(1, A + min(d²,B)).
Here and below C may change between inequalities. If B≥1 and d is small the cross estimate remains essential.

## LF2513D · PROVED · Uniform lower bound with hidden noise
SS2512D already forces order min(1,A) by common phase shifts at fixed rotation law since η⁶λ²+η⁸≤2η⁶. For a second comparison select a fixed allowed input jitter law: mass 99/100 at unit phase one and the remainder uniform. Then z=.9801. Each thinned rail density dominates .01 times its diagonal by convex mixing with the uniformly rotated density. Tensoring, twirling and averaging rotations preserve the bound
    ρ(t) ≥ c D,   c=(.01)^8,
where D is the fixed diagonal on its positive support. This remains true in every total-number sector after normalization.

For d>0 vary both signal phases by t with |t|≤d/4. As in SS2512F take atom λ at zero and continuous density
    [d+2 Re(λ(exp(−it)−1) exp(−iτ))]/(2π).
It is nonnegative, preserves the prescribed magnitude, and changes only m₁ and its conjugate. Every sector below eight particles is exactly invariant by SS2512F. In higher sectors, each entry before averaging rotations has t dependence exp(iℓt), |ℓ|≤4, times a fixed matrix entry of modulus ≤√(D_x D_y). Averaging adds a single Fourier moment of the rotation distribution, of modulus ≤1 and derivative bounded by one. Therefore
    |ρ'_xy|≤5√(D_x D_y)
even as d tends to zero. Revealing the classical rotation instead would lose this uniformity.

Within a normalized sector the symmetric score information is at most
    c⁻¹ Σ_xy 2|ρ'_xy|²/(D_x+D_y) ≤ 50 K/c,
where K≤2^128 is the finite occupation dimension of eight rails with sixteen active orbitals each. Indeed symmetrized multiplication dominates c times its diagonal counterpart in Hilbert-Schmidt form, and inversion reverses order by completing the square. Sum the information with fixed sector probabilities. At most 32 incident particles imply the mass above or at eight is ≤binom(32,8)η⁸. Thus the information is bounded by C₁η⁸ uniformly. The very large C₁ is only an order certificate.

Compare zero to t=min(d/4,1/(4√(n C₁η⁸))). Integrating the joint effect derivative as in SS2512D gives variation at most 1/4, so the nearest-point test forces squared risk at least 3t²/32. This proves the term min(d²,B) uniformly, including the trivial d=0 endpoint. Taking the larger lower bound proves the sum up to absolute constants, also for collective readout.

## LF2513E · PROVED · Crossover
The minimax risk has order
    Θ(min(1, 1/(nη⁶) + min((1−λ)², 1/(nη⁸)))).
Where the two sampling scales are separated and informative, the sixth-power regime persists for d at most of order 1/(√n η³). Between that scale and 1/(√n η⁴), the squared orientation ambiguity dominates. Above the latter the eighth-power internal measurement governs. These are order comparisons, not exact finite thresholds. At fixed η there is no claim of a discontinuous physical transition.

## LF2513F · NO-GO · A uniform sixth-power claim
Take η=1/k, n=k¹⁰ and d=1/k for integer k≥2. Then λ tends to one, yet risk has order k⁻² while A=k⁻⁴. Near-perfect locking by itself cannot justify a uniform sixth-power guarantee. Conversely d=k⁻³ yields the sixth-power order on the same sequence. Neither comparison requires exposing the random rotations.

## LF2513G · NUMERICAL · Controls
[Exact checks](checks/control.py) enumerate low sectors and verify the cancellation of all changing Fourier factors, the source floor and scale examples. No hardware, sharp constant or novelty claim.
