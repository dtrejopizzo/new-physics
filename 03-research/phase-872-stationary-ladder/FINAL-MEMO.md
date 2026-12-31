# CLOSED · Recycling the incoming charge distribution

## Record check

[871](../phase-871-soft-ladder-reset/FINAL-MEMO.md) loses a logarithmic factor by protecting against a block exit. Here all total-charge sectors are accepted. [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) supplies the sine inputs and internal covariance convention. [Search limits](bibliography/) include laser coherence scaling as a priority risk. [Exact check](checks/recycle.py), [receipt](experiments/recycle.txt). The one-step lower bound below concerns the analytic debit of this recycling method, not all covariant instruments.

## SCRL1 · PROVED · Stationary populations with controlled coherence loss

For a finite probability vector q on consecutive integers define F(q)=sum_n √(q_n q_(n+1)), zero extending throughout. Let r_j=a_j² be the D-level incoming sine populations. Assume initial memory populations q positive on 0,...,P−1 with real nonnegative adjacent entries and let z denote their sum. Use the 870 Fourier instrument with the two offset grids on the incoming signal and memory. Ignoring the classical report for control, the intermediate memory is a mixture of translations by j with weights r_j for every fixed incoming phase. Thus its populations are p=q*r and its adjacent sum is unchanged. The current report has expected cosine C_D z.

For each total l apply the following hidden shift channels, with one Kraus operator per outgoing charge k:

    B_k |l> = sqrt(r_k q_(l−k)/p_l) |l−k>,    0≤k<D.

Zero coefficients outside the support mean zero vectors. Columns normalize by convolution and distinct l stay orthogonal for fixed k. The output populations are q exactly by summing p_(n+k) times the conditional weight. A conserving isometry sends k to an outgoing dump of D levels. Equivalently combine this step with the Fourier instrument, so no P+D−1 register survives between uses. For a fixed total l the map only needs a blank invariant outcome register and the input and output charge spaces. The discarded rail can carry k. Its marginal law is r, so its mean charge equals the incoming mean, without a fresh energy injection at each step. No assertion of a free pointer reset follows.

For nonnegative incoming adjacent entries e_l at the intermediate stage, the coherence loss is sum_l e_l(1−h_l), where h_l is the affinity of the conditional k distributions at l and l+1. Since 0≤h_l≤1 and e_l≤√(p_l p_(l+1)) by positivity, this is at most

    Δ(q,r)=F(q*r)−F(q).

Indeed summing the affinities weighted by √(p_l p_(l+1)) gives F(q). Adjacent entries remain nonnegative. This proof uses unconditional states at each step and no assumption of independent output errors.

## SCRL2 · PROVED · Fourth-order smoothing bound

Let L≥3, θ=π/(L+1) and u_i=A sin²(iθ) on 1,...,L with A²=8/[3(L+1)], zero elsewhere. The normalization follows by summing the cosine expansion of sin⁴. Put w_i=u_i². For any probability law h supported on 0,...,R,

    0 ≤ F(w*h)−F(w) ≤ 2(L+R) A² R² θ⁴.

For each l use vectors X_k=√h_k u_(l−k), Y_k=√h_k u_(l+1−k). The difference is the sum of ‖X‖‖Y‖−X·Y. For nonzero norms divide the sum of squared two-by-two minors by ‖X‖‖Y‖+X·Y. For i=l−k and j=l−k' both in [0,L], the unsquared sine determinant has magnitude |sin θ sin((i−j)θ)|≤Rθ² by the addition formulas. Factoring the difference of squares and applying (a+b)²≤2(a²+b²) gives

    (u_i u_(j+1)−u_j u_(i+1))² ≤ 2 A² R² θ⁴ (u_i u_(j+1)+u_j u_(i+1)).

Outside that index interval one column vanishes. Sum over unordered pairs with weights h_k h_k'. The parenthesis sums to at most (sum h_k u_(l−k))(sum h_k u_(l+1−k)), at most ‖X‖‖Y‖. Zero-norm terms contribute zero. There are fewer than L+R contributing l. This proves the bound including the boundaries.

Initialize by translating the original M-level sine reference by a random offset of law w (subtract one from its indexing), forgetting the offset. This requires an invariant supply of up to L−1 charge units once, with complementary charge discarded, and no extra phase standard. Then q=w*b² with b the initial sine amplitudes, P=L+M−1 and z=C_M exactly. Applying the nonnegative part of the bound to b² and the upper part to b²*r yields

    Δ(q,r) ≤ (16/3) (L+R) R² π⁴/(L+1)^5,    R=M+D−2.

The initial distribution is broad but mixed. Its coherence has not been set equal to F(q).

## SCRL3 · PROVED · Uniform fourth-root sufficient capacity

Let S=C_D C_M and report radius S. From SCRL1 the ith expected cosine is at least S−C_D(i−1)Δ. Thus

    risk_i ≤ 1−S² + 2(N−1)Δ,    1≤i≤N.

The bound holds at each fixed vector of phases. For additive tolerance ε>0, take L at least max(3,R,[(64/3)π⁴ R²(N−1)/ε]^(1/4)), rounding up. This suffices because L+R≤2L. For fixed D,M,ε the carried levels are O(N^(1/4)), removing the logarithmic overhead of 871. The conclusion is an upper bound. No comparison of this scaling with the literature has yet established priority.

## SCRL4 · PROVED · A limitation of the debit method

For any q on P consecutive levels and r with positive masses r₀,r₁ the debit obeys

    Δ(q,r) ≥ (r₀ r₁/2) [1−cos(π/(ceil(P/2)+1))]².

In the same minor formula use u=√q and only columns zero and one. Their squared determinant is r₀ r₁(q_l−u_(l−1)u_(l+1))². The denominators sum to at most two by Cauchy–Schwarz. Another weighted Cauchy–Schwarz bounds the sum of ratios below by r₀ r₁/2 times the square of 1−sum_i u_i u_(i+2). Zero denominators have zero numerator. Separate even and odd paths and apply the sine Rayleigh maximum to the longer length. This proves the claim. For fixed r, the best uniform population-based debit is therefore of order P^−4 by SCRL2 and 1−cos x≥2x²/π² on [0,π]. A lower bound on this upper estimate of the actual loss is not a lower bound on the loss. An exact memory converse remains OPEN.

## SCRL5 · CONDITIONAL · Charged example

With the same 100000 independent phase questions, D=6144 and M=502 of SLRC4, L=500000 gives P=500501 and scaled marginal risk below 3.934424. The second checked choice L=550000 spends more space. The rational check uses π<22/7 and the earlier alternating cosine bounds. The comparison with 746002 levels in 871 concerns two sufficient constructions. The new method has no periodic reload and returns outgoing charge statistically, but uses a prepared broad population, fresh classical readout storage and a controlled redistribution of charge. The full internal instrument, kinetic coherence, storage noise and occupied channels remain unpriced. No finite-time apparatus or macroscopic per-shot gain is certified.

## OPEN

Control the actual long-time coherence decay, rather than its population-only upper estimate. Determine whether a smaller memory can match this guarantee and test the construction under physical energy conservation including kinetic modes. All four gates and priority remain open.
