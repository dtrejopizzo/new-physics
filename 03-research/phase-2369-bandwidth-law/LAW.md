# Bandwidth and low-energy excitation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LL](../phase-2368-log-law/LAW.md). Routes, context and project searched for RMS bandwidth and absolute slew. [713-1](../phase-713-slew-noise-transition/FINAL-MEMO.md) concerns dot estimation noise. Here price excitation by a local channel. Constants and fixed-band variational refinement selected after design.

## BW2369A · CONDITIONAL · Contract
Use LL's dimensionless interval and u=TE/ℏ, fixed s lines, q=1 for homogeneous columns or 2 for even columns. Define B=TΩ_rms relative to the Fermi edge. Each channel uses CAR(V) with V a complex subspace of H¹₀((0,1);C^s) satisfying ‖f′‖≤B‖f‖ for every f in V. Such V is finite dimensional by the sine expansion (projection onto frequencies ≤B is injective). Optimize m over V and all LC columns at cost ≤u, denoting the supremum by M_q(u,B). This allows arbitrary nonlinear processing of admitted modes. It is a span constraint, stronger than testing a list of generators. It is not strict Fourier support.

## BW2369B · PROVED · One-body floor
For B≥π define r(B) as the infimum over scalar unit f with that derivative bound of
    ∫₀^∞ x |f̂(x)|² dx / ∫₀^∞ |f̂(x)|² dx.
The denominator is positive by entire continuation. Identical lower bounds hold for negative frequencies by conjugation. To handle vector modes without assuming each component satisfies the bound, the scalar infimum also bounds vectors: compress the three forms derivative squared, positive mass and positive energy to the finite span of the components. The normalized mixture of component projectors has derivative expectation ≤B². Minimize energy minus r(B) times mass over density matrices with that constraint. An extreme minimizer has rank one, since in any support of rank ≥2 a nonzero Hermitian perturbation preserving trace and derivative exists and both small signs preserve positivity. Thus the minimum is nonnegative.

For an explicit floor use LL2368D's unitary logistic coordinate change. Its derivative in the new variable corresponds to t(1−t) f′+(1−2t)f/2, of norm ≤B/4+1/2. Hence positive mass N is at least
    (1/2) exp(−2π(B/4+1/2))
by λ(s)≥exp(−2π|s|)/2, Jensen and Plancherel. Apply LL2368B–C directly to the scalar transform after midpoint rephasing. Its Taylor remainder on [0,k/2] is at most (3/4)^k/√(2π) by ‖f‖₁≤1. With k=ceil(8(B+2)) the additive term (4k²+2)(9/16)^k/(16πk) is at most N/2: log(16/9)>1/2 and (4k²+2)/(16πk)≤k/8, while N/2≥exp(−πk/16)/4 and k/2≤exp(k/4) for k≥8. Therefore
    r(B) ≥ 1/(64k).
Conversely LL2368D's normalized g has derivative ≤C n and positive mean energy ≤C/n by Cauchy–Schwarz. Taking n proportional to B gives r(B)=Θ(1/B) at large B.

## BW2369C · PROVED · Many-body upper bound
Every vector K_j Ω belongs to Fock space over P₊V plus the conjugate negative image of V: expand local polynomials into creation and annihilation terms, and use finite dimensionality. The compressed one-body excitation form is bounded below by r(B) by Section B, so on each l-particle sector its sum is at least l r(B). Therefore
    M_q(u,B) ≤ u/(q r(B)).
Together with LL2368C this gives O(u min(B,log(1/u))) for B≥π and small u uniformly in controller size. Below π only the zero control span is allowed.

## BW2369D · PROVED · Exact fixed-band slope
For s≥q at fixed B≥π the limit of M_q(u,B)/u is 1/(q r(B)). Use q copies of the same scalar test f on distinct lines. Their span satisfies A. Let J be the product of their creation operators. As in LL2368E use √p J and 1−(1−√(1−p))J*J. The jump has nonzero squared norm b on vacuum and conditional mean energy q times the quotient R(f). The second outcome adds O_f(p²) to both nonvacuum weight and energy since its nonconstant vector has finite energy and vacuum cross terms vanish. Thus m=p b+O_f(p²), cost=p b q R(f)+O_f(p²). Take p=(1−√u)u/(b q R(f)) for sufficiently small u, then take the infimum over f after the small-u limit. For one line with even operations the exact slope is the reciprocal of the infimum over nonzero admissible V of the sum of the two smallest eigenvalues of the one-body excitation form compressed to the particle plus hole image in C. Both images are nonzero by analyticity. The upper bound follows by antisymmetry on every even nonvacuum sector. For the converse choose orthonormal eigenmodes v,w for those two levels. Each is created on Ω by a linear combination of fields and adjoints from V, say X,Y. Then J=XY−⟨Ω,XYΩ⟩1 creates v wedge w because the contraction is scalar. Use √p J and the positive square root of 1−pJ*J for sufficiently small p. The latter differs from identity by O_V(p) in operator norm and its output lies in the fixed finite Fock space of C where the compressed energy form is bounded. The same limiting argument gives the asserted slope, including B=π.

## BW2369E · PROVED · Uniform crossover even on one line
For B large choose n=floor(min(B/C,log(1/u)/(8π))) with C large enough for LL2368D's whole two-plane derivative bound. For large B and small u this is above the fixed asymptotic threshold. LL2368E supplies even channels with m≥c exp(−4πn)n¹⁰ and energy ≤U_n=C₀ exp(−4πn)n⁹. Here U_n≥u for small u since exp(−4πn)≥√u. Mix with identity at active probability u/U_n. This preserves the span and gives m≥c u n/C₀. Hence uniformly for sufficiently large B and sufficiently small u,
    M_q(u,B) = Θ(u min(B,log(1/u))).
For bounded B≥π and s≥q, using the first sine mode in D gives the same order by monotonicity over a bounded range. No uniform optimal coefficient is claimed.

## BW2369F · NO-GO · Absolute kernel slope alone
Instead constrain only the absolute first partial derivatives of the dimensionless pair rotation kernel θ(f₁⊗f₂−f₂⊗f₁), with θ=arcsin √p. Its unitary is the exponential of θ times the skew block matrix with lower-left J and upper-right −J*, diagonal zero, as follows by squaring and using the partial isometry. This convention uses the antisymmetric kernel with factor 1/2 in the field integral. LL's orthonormalized profiles have bounded sup norms and first derivatives O(n) by their explicit formulas. For p=a²/n² with fixed 0<a≤1, kernel slopes are O(a) uniformly. Choose a small enough for any fixed positive slope cap. LL's proof retains the logarithmic order with constants depending on a (jump weight scales by a² and no-jump energy by at most a⁴ up to fixed factors). Thus this cap alone cannot force linearity. A bilocal kernel is a mathematical control model. No causal dot synthesis or bound on normalized mode slopes follows.

## BW2369G · NUMERICAL · Controls
[Checks](checks/control.py) verify auxiliary rational margins. Optimal constants, hardware implementation and priority remain open.
