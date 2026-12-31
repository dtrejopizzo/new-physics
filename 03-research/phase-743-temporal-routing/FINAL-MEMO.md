# CLOSED · Time-local vacuum routing cannot close the information gap

## Record check

[742-1](../phase-742-vacuum-split-information/FINAL-MEMO.md) used a constant split fraction. We replace that fraction by a weighted energy and tighten the coincidence estimate using both pure endpoints of the diameter. [Search limits](bibliography/README.md), [check](checks/router.py), [receipt](experiments/router.txt). The earlier absolute-value estimate alone failed the enlarged marginal range in exploratory scalar tests. Grid sizes and margins are post-exploration. Priority OPEN.

## TVR1 · PROVED · A common budget for time-local routing

In the [VSI1](../phase-742-vacuum-split-information/FINAL-MEMO.md) experiment let the splitter be any measurable two-port unitary at each time. Its first column has squared magnitudes ρ_i summing to one. Each arm has its own rested filter as in [740](../phase-740-trine-response/FINAL-MEMO.md), with arbitrary phase. Mixing is instantaneous on the incoming fields, with vacuum on the second input. There is no delay, recombination or signal-bearing return path. Both controls and the router may depend on earlier shots. This includes absolutely continuous mixing angles with any finite speed cap, even granting free reconfiguration. Charge one preparation, two parallel filters and two bit reads per slot.

Write c_*,w_*,L,J_* as in TRC1–2. For each arm put

    a_i = ∫ ρ_i L w_* / J_* .

These nonnegative numbers sum to one. An earlier attempt to include w_i²/w_* in this definition was abandoned: attenuation depends on the future, so summing weighted differences at the current time does not control later deficits. Instead separate the two factors by Cauchy–Schwarz:

    (∫ √ρ_i L w_i)² ≤ a_i J_* ∫ L w_i²/w_* ≤ a_i J_*².

For the second step put Δ=c_*²−c_i²≥0 by the command comparison, E=∫c_*²<.113. The exponential on negative arguments is one-Lipschitz, so

    w_*²−w_i² ≥ exp(−E) Δ − c_*² ∫_t^1 Δ.

Multiply by L/w_* and integrate. The positive coefficient of ∫Δ is at least exp(−.113)·.68/.633>.95. The negative coefficient has magnitude at most 1.52 exp(.113/2) ∫c_* <.55 by Cauchy–Schwarz. Ratios at the zero endpoint are interpreted almost everywhere.

Divide the effective input kernel of arm i by √a_i, dropping zero arms. Its determinant witness nuclear norm is at most J_* by the TRC2 triangle inequality and the preceding estimate. Its squared norm is at most

    J_* sup c_*²/(L w_*) < .173 = P.

Indeed integrate ρ_i w_i²≤ρ_i c_*². The [check](checks/router.py) reuses the TRC2 midpoint enclosures. The ratio is c_* exp(∫_t^1 c_*²/2)/L, with derivative magnitude at most exp(.113/2)[(1+.633³/2)/.68+.633·10/.68²]<17. The midpoint tail energy error is ≤2/N² by the aligned [736](../phase-736-fixed-detuning-band/FINAL-MEMO.md) estimate. The ratio's error from the exponential is below 2/N², using the canceled expression even at the earliest midpoint. At 48 digits the first nonzero ramp exceeds 1e−8 in the grid and division leaves rounding error below 1e−30. The sampled maximum is below .662 and J_*<.260. The actual sum of unscaled input kernel norms squared is ≤∫Σρ_i c_*²<.113=Q.

## TVR2 · PROVED · Coincidence control using both diameter endpoints

Use VSI1–2 notation on the normalized test kernels. Their covariance matrices are Gram forms, even though the normalized tests need not be joint output modes. The physical joint formula still holds with splitter factors a_i because the actual input columns equal √a_i times these kernels and every other input is vacuum. In particular the joint coefficient D is affine in y and 0≤D≤p₁p₂ on the whole diameter. Use the same tangent and thinning as in VSI2, α=.044, λ=η/(1−d). The sum m of thinned marginal probabilities is ≤Q. Each p_i≤P. The AIF1 envelope on the normalized kernels still holds: the lower endpoint proof is unchanged by TVR1 and the upper endpoint and large-r bounds remain below .01577 (for r≥3 use (U/(5/3−.09586)+2αU+α²P)/(1−P)<.01577). Here U=.016874. Thus the same slack L_i≥.008 w_i follows from the exact subtraction in VSI2, where w_i now denotes the sea fraction, not the capture envelope.

Write A=1/(1−Q), K=1.02 and c=.06. By the VSI2 expansion the joint information is at most λΣa_i F_i plus

    λ²a₁a₂ D [ A Σ(g_i−k)² − k² + c ].

Indeed J/m_i≤Q, J≤Q²/4, and the empty-event correction coefficient is ≤A[2(U+αQ)K+Q²K²/4]<c. Consequently one sufficient test is

    p₁p₂ [ A Σ(G(p_i)+K)² − K² + c ] ≤ .008.

This uses convexity in k at ±K, then the sea fraction bound and weighted square inequality of VSI2.

For a second test let h_i=b_i/p_i, s=h₁+h₂ and r=h₁h₂. At y=−t choose random displacement δ to either endpoint with mean zero, taking 1+t with probability (1−t)/2 and t−1 otherwise. Write V=Eδ²=1−t², m₁'=E(1/δ)=−2t/V and n=E(1/δ²)=1+4t²/V. Denote m₁' by μ below. Affineness gives E D_end=D and E[D_end/δ]=D'. Hence k is the D_end-weighted average of 1/δ−2α. By convexity of the bracket in k, multiply its endpoint values by D_end and average to upper-bound D times the bracket. The bracket can be negative, so replacing D_end by the endpoint product requires a sign check.

First calculate the signed product average divided by p₁p₂. Expanding (1+δs+δ²r) times the endpoint bracket with g_i=h_i−α gives

    (2A−1)n + (2A−4)α² + 4α(1−A)μ + c
    + [(4−2A)α−μ]s − A s² − r
    + V r [A Σ(h_i+α)² − 4α² + c].

The last square bracket is nonnegative. For r positive use r≤s²/4 and |h_i+α|≤1.151. For r negative drop the last term. Bounding |μ|≤.194 and n≤1.038 leaves a concave quadratic in |s| plus |r|. The rational check completes the square, giving an upper bound 1.50+|r|. Thus the signed product contribution is ≤1.50 p₁p₂+U².

If both p_i≥.07 then |g_i|≤.286 and the absolute endpoint score x is at least .824. The bracket is at least 2A(x−.286)²−x²+c, positive and increasing there. Otherwise charge K² times the entire expected endpoint product, bounded by K²(p₁p₂+U²), to cover the negative part. One can also use the original absolute bracket times p₁p₂ without the .008 test. An exploratory fallback to the original bound alone on smaller marginals left 1500 bin pairs inconclusive.

The [rational cover](checks/router.py) uses 326 equal bins per marginal and symmetry. The first test passes 11590 pairs. On every remaining pair the smaller applicable upper bound on D times the bracket is at most (√L₁+√L₂)². As in VSI2, bound G at left endpoints and p at right endpoints, lower-bound L_i by max(0,.01577−p_i G(p_i)²/(1−p_i)) with these outward choices, and square only a positive remaining difference. The sign test uses the smaller left endpoint. All 53301 pairs pass. Multiplying by λ²a₁a₂ and applying the weighted square inequality pays the correction from λΣa_i L_i. Null arms or zero joint mass follow directly by dropping zero outcomes.

## TVR3 · NO-GO · Any speed of instantaneous vacuum routing

The same nuisance direction works after each common history. The adaptive information ceiling is still 100000η·.01577/.999<1579η against the [paid ideal lower](../phase-741-adaptive-information/FINAL-MEMO.md) above 1610η. The bound already allows unbounded router speed, so no speed threshold closes this local gap. It does not order global risks or cover a filled spare input, detector memory, or a unitary mixing different times. Next test coherent delay before capture, where the pointwise partition of the incoming amplitudes used in TVR1 can fail.
