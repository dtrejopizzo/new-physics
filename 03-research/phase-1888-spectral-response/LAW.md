# A spectral resolution law for stationary responses
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FR1883A](../phase-1883-fixed-resolution/LAW.md), [DR1885A–B](../phase-1885-direct-response/LAW.md), [SC1887A](../phase-1887-shift-conflict/LAW.md). Extend the two-point test by representing the common responses, avoiding any assumption of positivity of the raw signed R.

## SR1888A · PROVED · Stationary spectrum
Keep all fixed strict budgets and notation of FR1883A, d≥2 and C approaching kH. For any sequence of raw decision POVMs x_j write

    q_i(t)=Σ ψ_{i,j}(α_t x_{i,j}).

Every weak star limit q in L∞(ℝ) has a continuous representative

    q(t)=1/d + ∫ exp(itξ) dμ(ξ),    ||μ||TV ≤ 1−1/d,    0≤q≤1.

Indeed pass to a free ultralimit along a convergent subsequence. First average the raw effects componentwise by a real Gaussian of variance 2v>0. These effects X_j lie in the norm continuous product algebra by L¹ translation continuity. The state ρ=Σψ_j there is invariant by FR1883A and Gaussian approximation. Its GNS space with cyclic unit vector Ω carries the strongly continuous unitary group V_t implementing α, first on the dense vectors xΩ and then by continuity. Each ψ_j gives a positive commutant contraction D_j by the bounded form ψ_j(x* y) on xΩ,yΩ, dominated on the diagonal by ρ. Moving algebra factors across this form proves commutation and ΣD_j=I.

The v-smoothed q minus 1/d is the matrix coefficient of the direct sum of d copies of V_t between the lists (D_j−I/d)Ω and (X_j−I/d)Ω. Both squared norms are at most 1−1/d by summing the effect-square inequalities. The spectral theorem gives a complex measure of variation at most this bound by Schwarz on every spectral partition. Let v decrease to zero and take a weak star subsequence of measures against C₀. Testing against L¹ functions passes to the limit because their Fourier transforms vanish at infinity. The Gaussian approximate identity recovers q weak star. This proves the representation even if mass escapes. Continuity now extends the pointwise bounds from almost everywhere.

## SR1888B · PROVED · Gaussian law and change of maximizing frequency
For w>0 put

    Λ(w)=max_ξ exp(−wξ²) cosh(ξ/2).

This equals one for w≥1/8. Otherwise the maximizing frequencies are ±2x where tanh(x)/x=8w, x>0. Indeed the logarithmic derivative in x is tanh(x)−8wx, and tanh(x)/x decreases strictly from one to zero by strict concavity. This is a threshold for the multiplier only.

Let H_w(t)=G_w(t)exp(1/(16w))cos(t/(4w)) for the Gaussian density of variance 2w. Its transform is the multiplier above. Hence

    ∫ H_w q ≥ 1/d − Λ/2.

In fact subtract Λ/2 from the multiplier. The remaining integral against μ is bounded below by −(1−1/d)Λ/2 in real part, while the constant contributes (Λ/2)(q(0)−1/d)≥−Λ/(2d).

Choose a subsequence realizing limsup m(w) and asymptotically optimal raw decisions before smoothing. Extract q as in A. The real shifted sum in DR1885A converges to ∫H_w q by (2) of SM1884B at fixed w. The surrogate success S differs from actual success by a vanishing error. Thus for s₀=limsup m(w),

    s₀−z√(m s₀) ≤ b (Λ/2−1/d).

One can take the smaller right side with b(||H_w||₁−1)/2 by positivity of q. For d=2 the complementary identity of DR1885B gives the stronger direct contrast formula

    2s₀−M = U(1−2∫ H_w q) ≤ U Λ(w).

Here the signed common contrast is 2q−1 before shifting. The estimates require no trace or dimensional cutoff on the input. They concern the approaching regime, not a finite-defect rate.

## SR1888C · PROVED · Exact stationary relaxation
The binary multiplier bound is sharp for stationary common responses alone. In a two-dimensional algebra let ρ be normalized trace, ψ_±(x)=Tr(P_± x)/2 with P_± the two projections onto (1,±1)/√2. Take x_±=P_∓ and conjugate by diag(1,exp(itξ)) at any maximizing frequency. Then q(t)=(1−cos(tξ))/2, attaining the bound. This system implements a state-preserving action. It does not establish compatibility with the relative graph, bottom scores or the specified modular dynamics of a star. Indeed when UΛ>A the contrast bound exceeds the raw maximum and cannot be attained there.

For w≥1/8 equality in the stationary binary upper bound requires q identically zero: the measure of A must have mass in variation 1/2 supported at the unique maximizer zero with negative sign. For w<1/8 the same argument forces negative real measure on the two maximizing frequencies, equally split by reality. Thus the only candidate is the displayed cosine. This reduces star saturation to a precise response test.

## SR1888D · NUMERICAL · Rational scale certificate
At w=1/(16 log 2) write x=ξ/2. The [script](checks/control.py) verifies log 2 < 25/36 by the positive Taylor sum of exp. Hence 4w>9/25=a. For b₀=11/10, the terms through degree four of b₀ exp(a x²)−cosh(x) form a strictly positive quadratic in x² by its negative discriminant. Subsequent coefficient ratios of exponential to cosh increase since the ratio multiplies by 2a(2n+1) from index n to n+1 for n≥2. Thus Λ<11/10 by attainment. At M=5,L=1,T=6 the [output](experiments/control.txt) certifies limsup m(w)/M < 0.61 and liminf (m−m(w))/M > 0.19. These are normalized classifier quantities only.
