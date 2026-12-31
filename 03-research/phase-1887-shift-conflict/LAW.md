# A stationary two-point obstruction to scalar lifting
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FR1883A–B](../phase-1883-fixed-resolution/LAW.md), [OD1886A–C](../phase-1886-orbit-duality/LAW.md). Reopen 1886-1 with a necessary two-point condition absent from scalar convolution.

## SC1887A · PROVED · Equal-shift inequality
Keep the fixed strict binary budgets of OD1886A and let ε tend to zero through arbitrary faithful normal stars. Use any raw self-adjoint decision contractions X_i and any subsequential weak star limit f of their contrast orbits. Write A=m−L, c=(2g+q)/β with the constants of FR1883A, and D=m(1−r)/(3c²)>0. For any real probability density a on the line and step h put

    u_j = ∫ a(t) f(t+jh) dt,     j=0,1,2.

For signs σ_j in {−1,1} with σ₀=−σ₂ one has

    Σ_j (A−σ_j u_j) ≥ D.                                      (1)

In particular the two outer samples cannot have opposite saturated signs while the middle is saturated in either direction.

**Proof.** Take a free ultralimit along this subsequence. Use the full product representation and projective optimal partition of FR1883A (including its amplification if needed). Write E=e₊−e₋, J₀=J/m and R=(gY−qJ)/b. For a self-adjoint x put |x|₀²=J₀(x²). Since Y≤2J, Schwarz on each positive term gives

    |R(xy)| ≤ c |x|₀ |y|₀

for self-adjoint x,y. Here R(I)=1 and E²=I. No positivity of R on the full bidual is required.

Let Z_j have components ∫a(t) α_{t+jh}(X_i) dt as ultraweak averages, lifted diagonally if amplified. These contractions belong to the norm continuous part of the product action by L¹ translation continuity. There R is invariant: Gaussian averages of a regular element converge to it in product norm and are uniformly entire at each fixed width. Apply FR1883A to them and their real translates and pass in norm. This also applies to products of regular elements. In particular

    R(Z₀ Z₁)=R(Z₁ Z₂).

No translate of E is used. For the classifier (I±σ_j Z_j)/2 the success shortfall is (A−σ_j u_j)/2 by weak star convergence. The first estimate of FR1883B uses only positivity and pinching, so it applies to these effects, giving

    d_j² := |Z_j−σ_j E|₀² ≤ 2(A−σ_j u_j)/(m(1−r)).

Replacing each pair in the invariant equality by its signed E pair costs at most c(d_j+d_{j+1}) by the bilinear estimate and contraction bounds. Their target values are opposite units. Thus 2≤c(d₀+2d₁+d₂)≤c√(6 Σ d_j²), proving (1). This argument also allows a fixed shift and almost every starting point by shrinking the averaging interval at common Lebesgue points.

## SC1887B · PROVED · Dual penalty and strict separation
For any real finite signed measure μ let P=G−K*μ in OD1886B notation. Suppose three disjoint translates I+jh of an interval of length ℓ>0 have signs σ_j of P as above and |P|≥p>0 throughout. Then

    limsup [2m(w)−M] ≤ U ||μ||TV + A ||P||₁ − p ℓ D.           (2)

Take the subsequence and raw near-optimizers of OD1886A. Since ||K*f||∞≤U, the dual cost less ∫G f dominates ∫|P|(A−sign(P) f). Restrict to the intervals and apply (1) with a uniform on I. This proves (2) even without knowing an optimal measure.

Now fix any minimizing μ. OD1886C gives an isolated sign change t₀ of its real analytic residual. Choose h>0 small enough that there is no other zero within 2h. Center I at t₀−3h/2 with length h/2. All three closed intervals avoid zeros and the first two have the opposite sign to the third. Their minimum absolute residual p is positive. Hence

    limsup m(w) ≤ (M+V−p ℓ D)/2 < (M+V)/2.

The penalty depends on the fixed budgets, width and chosen scalar certificate, independently of the models. The result excludes approximation, including sequences changing algebra and decision at every step. The star assumptions are essential. No assertion about unrestricted comparisons outside this class follows.

## SC1887C · PROVED · Local control
At M=5, L=1, T=6 one has r=1/2, β=1/10, q=1/4, g=7/20, c=19/2 and D=8/1083. For every such triple at least one signed contrast misses its target by at least 8/3249. This is a local contrast penalty. The integrated classification penalty additionally needs pℓ and normalization by 2M. No experimental percentage is inferred.
