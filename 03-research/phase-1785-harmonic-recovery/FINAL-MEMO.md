# CLOSED · One recovery channel across phase harmonics
## Record check
[Screen and prior result](bibliography/). The finite-state symmetric inverse metric estimate is due to Gao et al. This derivation works directly with the [1784](../phase-1784-modular-split/) variational curves and standard forms. Priority for extensions remains OPEN.

## HR1785A · NO-GO · Both endpoints can miss loss at every frequency
Use a uniform phase θ and states σ_θ=S+D cos θ. On a qubit define P± as projectors on (2,±1)/√5. Append a classical bit whose conditional distributions f± are (.95,.05) and (.05,.95). Put S=(P+⊗f+ + P−⊗f−)/2 and D=(P+⊗f+ − P−⊗f−)/2, viewing distributions as diagonal matrices. Restrict to the qubit. Both averages are faithful. In each classical block S=F F*, D=F diag(1,−1) F*, with F the two independent columns scaled by the square roots of their block probabilities divided by two. Hence D S⁻¹ D=S blockwise and also after restriction by the same factorization with unit probabilities.

For integer k use t_k(X)=∫ exp(ikθ) σ_θ(X) dθ/(2π). Only the mean and ±1 survive. Each nonconstant surviving moment has density D/2 and both endpoint gains equal Tr(D S⁻¹ D)/4=1/4 before and after restriction. Yet the opposite phases have full predual distance at least 1.8 by reading the bit and restricted distance 1.6 by diagonalizing P+−P−. No channel restores both, nor almost every phase by continuity. Indeed any reconstruction errors e(θ) satisfy e(θ)+e(θ+π)≥.2 |cos θ| by contractivity. Mean squared error is at least .005. The full example has no invisible higher modes.

## HR1785B · PROVED · A common transpose channel
Take a unital inclusion N⊂M and a Bochner measurable family of normal states on the circle with faithful mean s. In each cyclic separating representation use Ω, modular conjugation J and Δ as in 1784 A. Set i_A(X)=Δ_A^(1/4) XΩ_A for A=M,N. This has dense range by spectral cutoffs away from zero and infinity and approximation on the Tomita graph core. Its norm is at most ‖X‖ by Cauchy between XΩ and Δ^(1/2)XΩ.

Let V map YΩ_N to YΩ_M for Y in N. The map U sending i_N(Y) to i_M(Y) is contractive. Indeed V intertwines the Tomita involutions on the small graph core, hence preserves the square-root form norm by closure. For a>0 the resolvent quadratic form of (a+Δ)⁻¹ is the supremum of 2 Re⟨x,y⟩−a‖y‖²−‖Δ^(1/2)y‖² over form vectors y. Restricting to the image of V proves V*(a+Δ_M)⁻¹V≥(a+Δ_N)⁻¹. Subtract a times this inequality from identity and integrate with weight da/(π√a), using √d=∫ d/(a+d) da/(π√a). This gives the claimed contraction.

Define E(X)=J_N V* J_M X J_M V J_N. Compression of the commutant lands in N′ because V intertwines N. By the modular commutant identity E takes values in N, is normal unital completely positive (compression by the linear isometry J_M V J_N), and preserves s. Also U* i_M(X)=i_N(E(X)): pair against i_N(Y) and use ⟨i_M(Y),i_M(X)⟩=⟨YΩ_M,J_M X* Ω_M⟩. The predual E_* is one recovery channel, independent of k. E is not assumed to be a projection.

## HR1785C · PROVED · Which spectral weights suffice
Let G_{A,k} denote the 1784 curve for t_k. Define
    δ_k = ∫₀¹ (G_{M,k}(u)−G_{N,k}(u)) du/(π√(u(1−u))).
The integrand is nonnegative by restriction. The scalar weighted resolvent integral is d^(−1/2) by substitution u=t²/(1+t²). Thus the integrated gain on A equals ‖h_A‖² with h_A=Δ_A^(−1/4) ξ_{A,k}, using the Riesz vector of 1784. Finiteness follows from the unit endpoint bounds. Spectral calculus gives t_k(X)=⟨h_A,i_A(X)⟩. Therefore h_N=U*h_M and
    δ_k=⟨h_M,(I−UU*)h_M⟩ ≥ ‖(I−UU*)h_M‖².
The vector on the right represents t_k−t_k|_N ∘ E in the symmetric embedding, so δ_k bounds its squared predual norm. For matrices the integrated gain is the squared Hilbert–Schmidt norm of S^(−1/4) T_k S^(−1/4) for moment density T_k. This is the symmetric metric behind the cited finite-state result.

## HR1785D · PROVED · Ensemble recovery
For Δσ_θ=σ_θ−σ_θ|_N ∘ E, convolve with the Fejér kernel of order m, whose coefficients are b_k=(1−|k|/(m+1))_+. The resulting finite sum is represented in the symmetric embedding by the sum of residual vectors with conjugated Fourier coefficients (inner product linear in its second argument). Its pointwise predual norm is bounded by that vector norm. Hilbert Parseval bounds its mean squared predual norm by Σ b_k² δ_k. The kernels are positive with unit mass and concentrate at zero by the squared geometric sum formula. Translation continuity in Bochner L² follows by approximation by continuous functions, hence convolution converges in L². Consequently
    ∫ ‖Δσ_θ‖² dθ/(2π) ≤ Σ_{k∈ℤ} δ_k.
The right side may diverge. For a band-limited state family use only its frequencies by ordinary finite Parseval. More generally add twice the L² predual approximation error of the smoothed input to the square root of the finite bound by contractivity.

All δ_k vanish iff a single normal channel restores almost every state. Sufficiency follows above. For necessity let F:M→N be the recovering unital CP map in Heisenberg picture. Then s_N F=s_M and t_{N,k} F=t_{M,k}. Schwarz in both orders transfers every candidate X to F(X) with no smaller objective, reversing restriction. Thus all curves agree. A fixed finite frequency list cannot certify universal recovery: take a classical bit with probabilities (1±cos(Kθ))/2 at a missed positive K and restrict to scalars. Every tested moment outside ±K is preserved. No constant output recovers this varying family.

## HR1785E · NUMERICAL · Checks
[Replay](experiments/local.txt) verifies the block endpoint identity and distance constants. For the example the full integrated gain for D is ≥.9² by restricting to the bit, versus .8 on the qubit by its diagonal average and off-diagonal contrast. The ±1 sum therefore exceeds or equals .005. OPEN — derive a physically priced way to infer interior curve losses and a Fourier tail budget from electronic controls. This identity alone is not a measurement protocol.
