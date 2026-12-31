# CLOSED · Extensive exchange under non-dilute spectator noise

## Record check

Reopen [1141-2](../phase-1141-occupation-pattern-dual/FINAL-MEMO.md) with k/D bounded below. Combine [1139](../phase-1139-flagged-dual-stability/FINAL-MEMO.md) with [1133](../phase-1133-centered-odds-filter/FINAL-MEMO.md) and [1134](../phase-1134-centered-prefix-columns/FINAL-MEMO.md). [Checks](checks/) test likelihood and determinant coefficients. [Search](bibliography/) incomplete.

## ECE1142A · PROVED · Conditional experiment

Keep 1141A with k≥c₀D for fixed c₀>0. The k shared register modes B₁ may mix arbitrarily with the heads and selected tails in A. Only A is dilute. Assume either the 1133 scale count m log(2+D)=o(D) on its odds F, or the 1134 inverse budget on F with B₁ replacing B. Then linear matched contrast requires S=Ω(M), R_edge=Ω(log(1/δ)).

With 1141 notation put π_n=w_n+k v_n and θ_n=k v_n/π_n. Then Σπ_n=1, π_n≥w_n and π_n θ_n=(k/D)μ₀(n). Conditional on n the dephased experiment on A is exactly the mixture of no register input with weight 1−θ_n and one uniform B₁ input with weight θ_n. The optional head distribution and signed labels are unchanged. The common factor π_n is external to the experiment. No interpretation as conditioning the coherent arm is used.

Suppose linear contrast with R_edge=o(log(1/δ)). Write g=min spec G_A. As in 1141B, g=δ^{o(1)}, M=D²=O(log(1/δ)) and coherent near optimizers have truncated dephased deficit O(δ). For each particle count in A the sum of conditional deficits weighted by π_n is O(δ), by exact dephased block reduction.

## ECE1142B · PROVED · One A particle for every posterior

Use 1139A–C replacing l_j by 1−θ and f_j by θ/k, with θ=θ_n. The coefficient λ of the head update is now 1−θ+θ average_b t_b, between 1−p−o(1) and 1. The register update has operator norm O(1/k) and trace O(1). This trace need not vanish. The signed errors are still O(||F||) relative to the mean by the same cofactor bounds, since the mixed coefficients are proportional to θ/k and the mean contains a positive multiple of (θ/k) N P_{B₁} N. The determinant coefficient remains bounded below. Here N=I+F.

For precision, the dual trace upper bound in 1139C uses bounded mean trace for the error and vanishing operator norm of the extra mean in the test J*WJ. Both hold. On any sequence of patterns extract a subsequence with λ tending to a positive limit. The frame argument then uses κ=pa lim λ/3, with a the retained head mass. The limiting reduced matrix and Hessian are independent of κ. Thus the four-center estimate holds uniformly by subsequence contradiction, including θ=1.

For fixed ε>0 sufficiently small let E_high denote the effect of squared report norm ≥ε. On the one-particle compressions E_n there are projections P_n of rank ≤12 such that

    Σ π_n Tr [(I−P_n) E_n] = o(1).

Indeed use 1141B with s=√δ and the new weights. The B₀ tail density ρ₀ of 1141C obeys Tr E_high ρ₀=o(1) by its same domination and 12D/M marginal estimate, now with no discarded patterns. This argument retains off-diagonal coherences between B₀ output patterns.

## ECE1142C · PROVED · Two A particles for substantial posterior

Fix any τ>0 and consider θ≥τ. On the constrained product domain of 1133B the conditional mean column is J(F tensor L_θ) with

    L_θ=d[(a' (1−θ+θ t̄)−θ k') F + (θ p a'/k) N P_{B₁} N].

Here d=det(I−G_A), a'=⟨t_h⟩, k'=⟨p² ||P_{B₁}Nh||²/k⟩. Signed centering by z_i=a'_i/a' leaves dθ(z_i k'−k'_i) J(F tensor F). These identities follow by adding the absent-register column d a' J(F tensor F) to the uniform-register formula with the stated probabilities. On an unrestricted first factor the extra terms of 1134A have the same substitution 1/D→θ/k and t̄→1−θ+θ t̄: the single head update survives absence while every register-dependent minor requires presence.

Consequently L_θ=βF+(γ/D)N P_{B₁}N with β,γ bounded above and bounded away from zero uniformly for fixed τ. Under the scale count use 1133C unchanged with the contracted input V₁=(I tensor P_{B₁})V (only contraction is needed). Its two partial densities are bounded by P_T/D and P_{B₁}, so every discarded-mass upper bound there holds. Under the inverse budget use 1134B–C instead: the second band has rank O(D), discarded register trace o(D), and the additional column terms still have bounded constants since θ/k=O(1/D). In both tests the filter minimum α≥c_τ g/(D log(2+D)), and the centered attenuation improvement gives conditional deficit

    h_n ≥ αD [c_τ q_n²−o(1)],     q_n=Tr (JV₁)* Q_n (JV₁)/D,

where Q_n is the original conditional second moment. Passing from the retained centered q to q_n costs o(1) uniformly by the HS replacement bound, bounded reports and z=o(1). Uniformity holds for fixed τ, without a rate in τ. Thus Σ_{θ≥τ} π_n q_n²=o(1) by A. The remaining μ₀ mass is ≤τD/k. By Cauchy–Schwarz and then τ decreasing to zero, Σ μ₀(n) q_n=o(1).

## ECE1142D · PROVED · Coherent assembly

Replace only the A residual by vacuum in the normalized coherent cross, costing o(1) by trace dilution. In the loss dilation on A the head bra and selected tail ket must both retain their first particle: a lost head or tail occupies an environmental rail orthogonal to every possible loss on the opposite leg. Split the tail ket by incident register location. The B₀ piece after capture is controlled by B. For B₁ input the register is either captured, giving the two-particle density JV₁V₁*J*/D with independent B₀ output μ₀, or lost, giving the one-particle density Y=Tr_{B₁}(V₁V₁*)/D with the same independent output. Capture factors are ≤1. The former second moment vanishes by C. For the latter, Y≤P_T/M, Tr Y≤1 and μ₀≤π D/k. Hence the high-report mass is at most

    12/M + (D/k) Σ π_n Tr [(I−P_n) E_n] / M

by bounding Y by I/M and splitting the trace. It vanishes by B. Taking ε down to zero controls the one-particle second moments. The norm triangle inequality after applying the square root of the second moment on the dilation controls the sum of the tail pieces even if they interfere. Moment Cauchy–Schwarz against the bounded head bra now gives o(δ), contradicting linear contrast. This proves A.

## ECE1142E · PROVED · Stress

Take D even, k=D/2, collected occupation 1/8 on B₀, and distinct collected occupations D⁻³(1+j/dim A) on A with a full Fourier eigenbasis. Every exceptional register vector and head is cyclic on A, the scale count is bounded, Tr G_A=O(1/D), and Tr G_{B₀}=D/16. The [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) interval mixing argument applies as in 1141D. This family violates the trace condition of 1133 on the whole collector, cyclic separation of 1140 and sublinear exception of 1141.

## Next decision · OPEN

For a dense flat ladder inside A, can the two-particle conditional step avoid both spectral hypotheses? The one-particle estimate already does. General irreducible non-dilute noise, hardware and priority remain open.
