# Least entropy curvature of a normal velocity

## Record check

[Design](DESIGN.md), [EC1828A–D](CURVATURE.md), [EC1828E–G](CLASSICAL-RECOVERY.md), [EC1828H–I](HYBRID.md), [Tomita conventions](../phase-064-local-decisions/FINAL-MEMO.md), [screen](bibliography/). Reopen the order bound in H. A two-sided affine segment would impose that bound automatically, so allow general paths. The classical spike and clipping test were added during analysis.

## EC1828J · PROVED · Exact domain without an order bound

Let s be faithful normal on a von Neumann algebra A and ℓ a centered Hermitian normal functional. Consider paths of faithful normal states r_u with r_0=s and (r_u−s)/u→ℓ in predual norm from both sides. No derivatives away from zero are required. Define K as the infimum over paths of liminf 2D(r_u||s)/u². Use natural logs and the real Hilbert space H₀ of H. If no vector C in H₀ represents ℓ(X)=Re⟨C,XΩ⟩ on self-adjoints, then K is infinite. Otherwise

    K = ||√w(Δ) C||²,     w(λ) = (1+λ) log λ / [2(λ−1)],   w(1)=1,

as an extended quadratic form. Its finite domain requires C in Dom √w(Δ), with no assumption that C is a bounded observable. Every finite value is attained by a path with an ordinary two-sided limit. The proof works without a trace, countability of the algebra or modular gap.

### Lower envelope

Write ℓ_u=(r_u−s)/u. In TAG1–2 substitute x=(1+uy)/(1+t) exactly as in A. These resolvent identities extend to infinite entropy by nonnegative integration of the Jensen difference and the bounded negative log part established in TAG2. For each fixed bounded y the shifted objective converges. Taking the supremum after the lower limit and applying Fatou gives

    liminf 2D/u² ≥ ∫₀^∞ 2 q_t/(1+t)² dt,
    q_t = sup_y [2 Re ℓ(y)−s(yy*)−t s(y*y)].

The supremum is lower semicontinuous in t. Finiteness at any t bounds ℓ on self-adjoints by √[(1+t)q_t] times their column norm, giving C by Riesz. Conversely for such C and z=yΩ,

    2 Re ℓ(y) = Re [⟨C,z⟩+⟨√Δ C,√Δ z⟩].

Indeed take the self-adjoint part of y and use SC=C for the closed Tomita involution S. Completing the square in the form domain using the core AΩ yields

    q_t = ∫ (1+λ)²/[4(λ+t)] dμ_C(λ),

where μ_C is the Δ spectral measure on C. The maximizing form vector is (1+Δ)(Δ+t)⁻¹C/2, which belongs to Dom √Δ since C does. Reflection gives ∫g(1/λ)dμ_C=∫λg(λ)dμ_C by J√Δ C=C. Thus the measure (1+λ)²dμ_C/4 has the reciprocal reflection used in A, even when its total mass is infinite. Tonelli and the same change of variable give the integral of log λ/(λ−1) against this measure. Applying reflection once more to the nonnegative integrand gives precisely ∫w dμ_C.

### Core and realization

For C in the finite domain truncate spectrally to [1/n,n]. This preserves the Tomita fixed space, centering and convergence in the weighted norm since the multiplier is reflection invariant. For a truncated vector c put ξ=(1+Δ)c/2. Then S*ξ=JΔ^(−1/2)ξ=ξ by reflection. Approximate ξ in the graph of S* by commutant columns HΩ, replacing H by its self-adjoint part (the commutant Tomita core). Subtract the scalar expectation to preserve centering. Such columns represent order-bounded normal functionals Y↦⟨Ω,YHΩ⟩. Their score columns are 2(1+Δ)⁻¹HΩ by 1766 B. They converge to c in the weighted norm since

    4w(λ)/(1+λ)² ≤ 1+λ⁻¹

by the reciprocal chord bound in A. Hence centered order-bounded velocities ℓ_n approximate ℓ in curvature norm and therefore also in predual norm, by testing self-adjoint contractions and w≥1.

Choose decreasing positive thresholds a_n→0 satisfying a_n b_n≤1/(n+1) where −b_n s≤ℓ_n≤b_n s. For a_{n+1}<|u|≤a_n set r_u=s+uℓ_n. These are faithful with the required derivative. The sandwich in A with |u|b_n in place of |u| proves convergence of 2D/u² to K. Paths continuous away from zero can also be obtained by imposing the threshold for both b_n and b_{n+1} and interpolating linearly between the two velocities on each annulus. For any fixed finite list use common thresholds for all coordinates and interpolate the same way using the parameter ℓ¹ radius. This gives a joint model with the prescribed differential and a uniform quadratic expansion by norm convergence on the finite list. Under any fixed normal channel the same construction attains the output curvature by the contraction proved below.

## EC1828K · PROVED · Hybrid identity on the closed domain

Keep H's fixed channel and references. Its action contracts curvature on the core by H and extends to the full domain by J. Indeed the domain is complete by closedness of √w and w≥1, and every weighted limit defines a normal functional by predual convergence. Its image agrees with predual composition by uniqueness of limits. The averaged recovery is fixed independently of the approximants. Thus its recovered error converges in predual norm and in score norm by H applied to differences.

More explicitly the residual field e of H is linear with integrated squared norm at most K. The second defect also has a linear realization: in the direct sum of the input and output GNS notation of H use the graph isometry from the form norm of L+t to H_B given by (L+t)^(1/2). The map

    T_t=(D+t)^(1/2) V (L+t)^(−1/2)

is a contraction by Schwarz. The second field is

    b_t=√(I−T_t* T_t) (L+t)^(1/2) y_t.

Its squared norm is d_t. On compact positive t intervals T_t is norm continuous by factoring at a fixed t₀ with the two bounded square-root ratios, so these fields are measurable. Both fields extend by completion in L²(dt/(1+t)). No unbounded commutant column is needed in the limit. The precise identity is

    K_A(ℓ)−K_B(ℓΦ) = ||C(ℓ−ℓΦR)||² + ||(I−UU*)e||² + ||b||².

The same saturation tests hold in the completed field spaces. In particular zero drop is equivalent to exact reference and velocity recovery by one channel, with the converse by contraction. The predual constant remains sharp by the core examples.

## EC1828L · NO-GO · Arbitrary paths need not attain the envelope

On positive integers let s_n=(e−1) exp(−n). For 0<|u|<1/2 set n=ceil(1/|u|), a=|u|³ and r_u=(1−a)s+a δ_n. This faithful path has zero velocity since ||r_u−s||≤2a. Convexity gives D≤a log(1/s_n). Conversely the binary source label costs at most its Shannon entropy h(a), so D≥a log(1/s_n)−h(a): expand the mixture divergence, bounding each component-to-mixture divergence by minus the log of its mixing weight. Thus 2D/u²→2 although K(0)=0. Taking a product with an independent fair bit of probabilities (1±u)/2 gives the same excess at a nonzero velocity by entropy additivity. Accordingly K controls the least attainable curvature, not the curvature of every differentiable physical path.

## EC1828M · PROVED · Exact shared classical saturation

For finitely many finite-curvature velocities in A let F be the supremal shared trace over finite POVMs. General classical records give the same supremum by finite partitions: each derivative measure has an L² density by the uniform finite-partition squared norm bound below and density of simple functions. Then

    Σ K_i = F

iff all score columns belong to the real L² closure of one abelian subalgebra of the s-centralizer. This states a common spectral condition without forming products of unbounded score operators.

For each finite POVM the maps V of E are contractions and the Fisher trace is Σ||V*C_i||². Thus F≤Σ||C_i||²≤ΣK_i. Equality forces every C_i to be modular fixed since w>1 off one. Such vectors are in the real closure of bounded self-adjoint centralizer columns. Indeed average the modular translates of each bounded self-adjoint approximant over [−T,T]. Their columns converge to its fixed projection by spectral integration of the averaged phases. A bounded ultraweak cluster point lies in the centralizer by translation of the averaging intervals and has that column by vector tests. The same averaging on each finite POVM preserves the tangent pairings and probabilities, giving centralizer effects. The reference restricted there is a faithful finite trace by the modular centralizer identity.

Take a maximizing sequence of these finite POVMs and bounded self-adjoint centralizer approximants X_{i,n} to each C_i. Use the posterior reports a_{ij}=ℓ_i(E_j)/s(E_j) for the nth POVM. Then

    Σ_j s(E_j (X_{i,n}−a_{ij})²) → 0.

Indeed expanding gives the squared approximation norm plus the information deficit up to cross terms bounded by twice the approximation error times a bounded score norm. For any fixed clipping radius b>0 replace both X and a by their clips to [−b,b]. The sum can only decrease by scalar functional calculus and traciality. The clipped X converge in L² to a bounded centralizer element Z_{i,b}: clipping is contractive in tracial L², first for finite spectral sums by expanding the squared distance with nonnegative weights s(P_j Q_k) on pairs of spectral projections, then by uniform step approximation. Bounded ultraweak cluster points identify the limit.

For this fixed clip the first moments of the clipped reports converge to Z_{i,b} in L² and the traces of their second moments minus squared first moments go to zero, by completing the preceding square. The limiting Z elements commute pairwise even for different radii. In fact in a common POVM dilation with isometry W and diagonal reports D_i of bounds b_i, the difference between the product of first moments and W*D_i D_j W on Ω has norm at most b_i times the square root of the jth noise trace, by inserting I−WW*. Reverse i,j and use commutation of the reports. Products of bounded sequences pass to the limit in tracial L² and faithfulness finishes the claim. As b increases to infinity the clipped limits approach C_i by comparison with any fixed bounded approximant and clipping contractivity. The abelian algebra generated by integer clips therefore suffices. Conversely approximate all C_i in the indicated abelian space by real simple functions on a common finite partition. Reading that partition gives the squared projection norms and approaches ΣK_i.

Combining K and M, equality between total input curvature and optimal shared output trace requires and suffices for exact velocity recovery fixing the reference and the common abelian condition on the output. This need not give one finite attaining alphabet. No identification of the score observables with canonical laboratory coordinates is assumed.
