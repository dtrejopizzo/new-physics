# CLOSED · A recycled orientation estimate doubles the certified width

## Record check

Reopen [1176-1](../phase-1176-joint-oracle-risk/FINAL-MEMO.md) and [1177-2](../phase-1177-simultaneous-wide-limit/FINAL-MEMO.md). The former used identical attenuation for both quadratures. The latter discarded its first batch. Here the first batch contributes to risk at the order under test. [Checks](checks/) and [screen](bibliography/).

## ROC1178A · PROVED · Statement

In the same independent one-way vacuum model take fixed P=p²s>0, k=4t²=3/4, B=√(NP), v∈[l,1], l=1−ε. Assume limsup Bε < 6√2. Then both unknown-visibility minimax risk R_N and disclosed risk O_N satisfy

    NPt² R_N, NPt² O_N = 1 + 4ε/3 − 2√2/B + O(B⁻²).

In particular R_N/O_N−1=O(B⁻²). Constants may depend on P and the strict margin. The matching lower bound is [1176B–C](../phase-1176-joint-oracle-risk/FINAL-MEMO.md) at v=l: the integrated lower expansion only needs bounded Bε. The previous smaller threshold came from the upper construction. Neither sufficient threshold proves a converse at the endpoint.

## ROC1178B · PROVED · Two batches

Use the [1169B](../phase-1169-radial-nuisance-law/FINAL-MEMO.md) opposite phase rows and matched Bob measurements, with equal head shares on the three Pauli axes throughout. Conditional on coincidence the axis is uniform. The product bit in direction e has mean √k times e·x multiplied by v on X,Y and by one on Z. Denote by g_d(v)=1−d(1−v) the factor for a quadrature with transverse probability d.

Use m=ceil(12N/B) initial shots (for sufficiently large N), λ=m/N, n=N−m. Pick either laboratory quadrature fairly independently of the axis, so d=2/3 for both. Divide each quadrature's sample bit mean by √k g_d(l), giving vector U. Do not project it yet. Let Q be the orthogonal projector perpendicular to U, using any fixed rank-one choice at zero.

In the second batch orient along U and perpendicular to it, using the same convention at zero. Assign all Z outcomes to the radial quadrature and a quarter of each transverse group to it, leaving the remainder for the tangent. These phase choices are implemented in Alice's row isometry by splitting each opposite-sign pair with square-root probability weights. No outcome-dependent change of Alice's setting within a shot is needed. Each quadrature has conditional probability 1/2 with d_R=1/3 and d_T=1. Divide the two bit means by their respective √k g_d(l), and rotate back to form V. Both batches can ignore the individual axis after forming signed bits.

With s₀=1/(1+√2/B) report the disk projection of

    s₀ [λ U+(1−λ)V].

Use zero if any required count is empty. For the proof fill each empty mean by its conditional expectation, then pay ≤16 exp(−Pm/2) in projected risk for the substitution by union bound when n≥m. This coupling also covers a changed second frame on an empty first count.

## ROC1178C · PROVED · Signed reuse term

Write a_d=g_d(v)/g_d(l), and use subscripts 0,R,T for d=2/3,1/3,1. Then E U=a₀x and E[V|U]=a_R x+(a_T−a_R)Qx. Put W=U−a₀x, Δ=(1−λ)(a_T−a_R)≥0 and a=λa₀+(1−λ)a_R. Conditional centering eliminates the second batch noise cross terms. Before projection, the remaining squared error in expectation is exactly

    s₀² λ² E||W||² + (s₀a−1)²||x||²
    + s₀Δ [2(s₀a−1)+s₀Δ−2s₀λa₀] E||Qx||².

Indeed W·Qx=−a₀||Qx||² identically. The bracket equals s₀(1−λ)(a_R+a_T)−2 and is nonpositive for large B: a_R+a_T≤2+(4/3)ε+O(B⁻²), λ≥12/B and ε≤9/B eventually. This is uniform even at x=0. Dropping this term gives an upper bound without a direction-estimation remainder.

## ROC1178D · PROVED · Variance and radial bias

In a batch of size j each quadrature count is binomial (j,P/2). By the reciprocal estimate of 1177D its mean reciprocal on nonempty counts is at most 2/(jP)+O(j⁻²). In its own frame the conditional coordinate variance before shrinkage given the count K>0 is

    [1/(k g_d(l)²) − a_d² x_i²]/K.

The two squared errors add by orthogonality. For either batch the sum of the bracketed factors is at most

    (2/k)[1+4ε/3+O(B⁻²)] − ||x||²

since both transverse probabilities sum to 4/3 and a_d≥1. Combining with squared batch weights costs O(N⁻²) for both reciprocal remainders, and the common leading multiplier is 2s₀²/B². Thus it suffices to have |s₀a−1|≤√2 s₀/B.

At v=l this follows from s₀(1+√2/B)≥1. At v=1, a=1+ε/3+O(B⁻²), so s₀a−1≤√2 s₀/B eventually by the strict margin Bε<6√2. Monotonicity covers the interval. After cancellation the normalized upper bound is s₀²(1+4ε/3)+O(B⁻²), proving A.

## Check correction

A preliminary second-order shrinkage choice failed an upper endpoint test at B=1000 on a grid extending to scaled width 8.4. The exact lower endpoint choice above avoids unnecessary second-order slack. The endpoint stress grid starts at B=10000 and makes no assertion at B=1000.

## Next decision · OPEN

Is there a positive first-order penalty above the doubled width? A sharp impossibility result must cover reuse of preliminary counts, adaptive phase alignment and rare calibration flags. No finite-shot cutoff, device guarantee or priority claim follows from the large-B estimate.
