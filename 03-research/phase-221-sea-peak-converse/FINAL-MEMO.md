# CLOSED · The sea cannot supply an unpriced exponent

## Record check

[220](../phase-220-coded-sea/FINAL-MEMO.md) leaves a necessity question distinct from its exact endpoint. [214](../phase-214-adaptive-memory/FINAL-MEMO.md) uses a gapped kernel and truncation. We keep all amplitudes for fixed passive reference loading. [Search](bibliography/). Priority OPEN.

## SPC1 · PROVED · Purification cost without a gap

Take independent passive register banks on opposite sides of the cut as in [213](../phase-213-peak-memory-law/FINAL-MEMO.md), with initially independent gauge-invariant quasifree registers, no direct feedthrough and fixed capture columns u_i(x) at distance x∈(0,R), of Euclidean norm at most √Γ. Each capture map T_i from the stream to the finite register is contractive by CACT1. Put B=min(R,β) for thermal time β including infinity. The captured reference admits a purification with Schmidt amplitudes λ_j across sides satisfying

    (Σ λ_j)² ≤ exp(C [1+log⁺(ΓB)])

for an absolute finite C. Neither side's dimension enters.

**Proof.** Use the Laplace factor V of ACM1 for the reflected sea. Let A_i=V T_i*. On (0,h), h=min(B,1/Γ) for Γ>0, its nuclear norm contribution is bounded by integrating the norm of the rank-one kernel,

    ∫₀ʰ √Γ √k(2x) dx ≤ √(Γh/π).

This integral also defines the factor at the open endpoint. For the remainder use the ACM1 shell expansion on [r,2r] starting at h and doubling, with the last interval clipped. Each term for a whole shell costs at most 3√(r k(r)) by contractivity. Up to B there are at most 1+log₂(B/h) shells starting below B. Beyond B only the finite-temperature tail remains, summable geometrically as in ACM1. Thus ‖A_i‖₁≤c(1+log⁺(ΓB)). At Γ=0 the capture vanishes. The cross covariance F is A_1* A_2 up to phase, since the rank-one integrals converge and the reflected kernel is locally integrable across zero. By truncating the first j−1 singular directions of each factor, the product minus the product of the two tails has rank ≤2j−2. Therefore

    Σ √s_j(F) ≤ 2 Σ √(s_j(A_1)s_j(A_2)) ≤ ‖A_1‖₁+‖A_2‖₁.

Write K for the full captured covariance and K0 its block diagonal. For positive contractions X,Y, the resolvent argument of ACM1 at trace norm gives

    ‖√X−√Y‖₁ ≤ (1/π) Σ ∫₀^∞ t^(−1/2) min(1,s_j(X−Y)/t) dt
                = (4/π) Σ √s_j(X−Y).

Use it for K,K0 and their complements. For J=(√K,√(I−K)) vertically stacked, the off-diagonal block of JJ* has nuclear norm at most 2‖J−J0‖₁≤(32/π)Σ√s_j(F), since the two cross blocks of K−K0 duplicate the singular list. By the explicit Slater expansion of ACM1 its singular values are √(p_i(1−p_i)), and

    log(Σ λ_j)² = Σ log(1+2√(p_i(1−p_i))) ≤ 2 Σ √(p_i(1−p_i)).

This proves the claim. In using this purification for ordinary local protocols one may group modes by side and retain local auxiliaries. Even local observables on the original modes have unchanged expectations by CAR restriction. If a later protocol transfers a fermionic system, local discards may instead be performed before transmission, with the physical modes grouped together. In detail, order the modes auxiliary-early, physical-early, physical-late, auxiliary-late. The physical marginal in the middle is the ordinary occupation-basis reduction because it is even and all even physical operators have no outer strings. This ordering also groups the purification by side.

## SPC2 · PROVED · Calibrated small-error converse

Use the comparison input of [218](../phase-218-calibrated-phase/FINAL-MEMO.md) with any independent SPC1 reference and a noiseless one-way d-dimensional bridge. No other initial correlations. Allow arbitrary local operations. A uniform half trace embedding error ξ before processing is permitted. Then the uniform-prior probability of estimating θ within angular distance t∈[0,π] is at most

    ξ + (t/π) d min(d, exp(C[1+log⁺(ΓB)])).

Indeed give the late station α for free, fix it, and include all early processing and signal preparation in a trace-preserving encoder indexed by θ. The late pilot is independent of θ. For the purified reference expand in Schmidt vectors. For each j separately, use the corresponding product vector. Its late state after transmission is a d-dimensional density tensored with a fixed late state, dominated by identity on the message times that fixed state. Averaging the success effect over θ gives at most dt/π, since any fixed estimate covers that fraction of the circle. For the superposition, the average success effect pulled back to the initial reference is positive. Cauchy-Schwarz on its matrix elements bounds success by (Σ λ_j)² dt/π. The alternative d² bound follows by the marginal domination argument of CPF2. Trace distance adds at most ξ. The argument for a classical d-symbol message is stronger: each subnormalized conditional late state is dominated by its unchanged marginal since summing over messages recovers it. Thus dt/π+ξ holds even with the sea.

Write H for the displayed coefficient of t/π. At ξ≤1/4 take t=π/(4H). Failure probability is at least 1/2, hence minimax circular loss is at least 1/(16H²) by the chord bound. In particular if risk is O(d^(−2−δ)) with fixed δ>0 then

    ΓB ≥ c_δ d^(δ/(2C))

for all sufficiently large d, with prefactor depending also on the risk constant. This necessity applies to the decoupled comparison of CNS2 with ξ=ε, charging only the mirror capture. For every 0<δ<2 the matching polynomial class is sufficient there by taking ζ=2−δ and enough pilot and signal shots. The degrees are not matched. At fixed ΓB even unlimited independent pilots cannot improve the exponent above two.

## Scope and next dependency

This is a phase-estimation ceiling for a separately collected reference, not a bound on all possible common-stream encodings. The comparison error assumption prevents direct late signal leakage. The result leaves open a sharp degree, adaptive reference loading, and a realistic finite-shot gain. Next test whether a measured cross covariance can certify a useful resource with realistic losses rather than through a diverging worst-case constant.
