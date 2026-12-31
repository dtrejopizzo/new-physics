# CLOSED · A ceiling for sequential calibration

## Record check

Reopen [1200-2](../phase-1200-adaptive-calibration-separation/FINAL-MEMO.md). Retain the full adaptive critical model of [1198](../phase-1198-critical-pilot-threshold/FINAL-MEMO.md), including independent flagged survival η. The realized information need not converge to a constant. The [screen](bibliography/) is preliminary. The [receipt](experiments/ceiling.txt) checks inequalities, not empirical performance.

## AIC1201A · PROVED · Binary information bound

Put y=η A²/d², S(r)=√(1−c²r²)+1+r, and

    L(x)=√x atanh(√x)=Σ_{j≥1} x^j/(2j−1),    0≤x<1.

For the unrestricted minimax squared disk risk R_N,

    liminf Nc² R_N ≥ max_{0≤r≤1} min_{L(x)<y}
       { S(r)²/[η(1−L(x)/y)] + r² A²(1−x) }.                (1)

The minimum ranges over x≥0. The objective diverges at L(x)=y. This sharpens the truncation 1−yg in 1198B. It is a lower bound on risk, hence an upper bound on savings.

Use the same smooth localized priors as 1198B with v=b+δH, b=c+A/√N, δ=A/√N and H a fair sign. Conditional on the continuous coordinates let M be the final posterior sign mean. Define G as d²/(ηN) times the sum of predictable radial pilot Fisher information evaluated at b on the realized history. Changing b to the true v changes G by O(δ) uniformly by affinity and the strict interior bound. Thus 0≤G≤1+O(δ). Let ℓ be the log likelihood ratio of the two signs, so M=tanh(ℓ/2). Exactly and then asymptotically,

    E L(M²)=E[Hℓ/2]=y E G+o(1).

Indeed if S_i is the pilot radial score at b and zero on signals, the step log ratio is 2δ S_i+O(δ³) uniformly. Its conditional score mean under the true sign is Hδ times the conditional information at b by affinity. Sum over all adaptive steps. Jensen gives L(E M²)≤y E G+o(1). Using the continuous and residual score projections in 1198B now yields (1) by localization and monotonicity of the continuous cost in E G. For completeness the next argument gives a stronger form and justifies the random cost.

## AIC1201B · PROVED · The random information penalty

Fix a localized bump for s around cr with 0<r<1, supported inside (0,c). Use uniform angles φ,θ and write e,f for the target radial and tangent directions. Pass to a subsequence along which (G,M²) converges in distribution to (g,X). Denote the minimum signal radius on the support by s_min and the minimum of S(s/c) by S_min. For any sequence with bounded scaled worst risk the limiting lower bound in the units of (1) is

    S_min² E[1/(1−g)]/η + (s_min/c)² A² (1−E X).             (2)

To prove it, multiply the continuous score matrix W of 1198B, with columns √(1−s²)e, f/s, −f/v, by a positive smooth function h(G) bounded together with its first derivative near [0,1]. At fixed recorded history the action kernels are fixed. The derivative of G with respect to the continuous coordinates is uniformly bounded: each pilot density is its center law times 1+b u(θ), with |u| and angular derivatives bounded by one, and 1−b bounded away from zero. Conditional derivatives do not differentiate the policy. Signal likelihood derivatives are also bounded relative to center on the fixed support.

Let D denote the continuous likelihood score vector and I the sum of conditional information matrices. Although h(G) depends on the terminal record, for each entry of F=h² WᵀW one has

    E[F_ij D_i D_j]=E[F_ij I_ij]+O(√N).

Integrate in coordinate i by parts with the continuous prior. The derivative of F_ij and the prior score paired with D_j cost O(√N) by Cauchy–Schwarz. The negative likelihood log Hessian differs from I by a sum of bounded martingale differences, with L² norm O(√N), since the conditional mean of each negative Hessian is the information. The score and Hessian identities follow by differentiating the normalized affine kernels, including all conditional outcome labels. Boundary terms vanish by periodicity and the bump. This proves the identity without presuming terminal weights predictable.

The joint score with the weighted matrix and its divergence therefore has second moment at most

    ηN E[h(G)²(1−G)] + o(N)

by the per-action disk bound in 1198B. Its error pairing by parts is at least S_min E h(G)/c+o(1). The radial component of the weighted likelihood score remains orthogonal to e(H−M) because h(G) is computed at b, independent of the sign at fixed data and coordinates. The angle columns are tangent. Projecting away the residual component of the prior and divergence terms costs only bounded norm as in 1198B. This gives the two orthogonal contributions, the continuous one with factor (E h(g))²/E[h(g)²(1−g)]. Take h(t)=1/(1+ε−t) on a neighborhood of [0,1] for each fixed ε>0. This ratio is at least E h(g). Send ε down to zero to get (2), including the exclusion of positive mass at g=1.

## AIC1201C · PROVED · The scalar relaxation is strict at an interior investment

At any fixed radius r>0 where the scalar minimum in (1) has x>0, the unrestricted liminf exceeds the corresponding radius bound strictly. Suppose equality. Choose increasingly localized bumps near cr (approach from below at r=1), and a diagonal subsequence of near-optimal experiments. For each fixed bump take N sufficiently large for the preceding estimates, including weights with ε=1/j for j up to the bump index. Compactness gives a limiting pair (g,X) obeying (2) with the limiting radius and L(E X)≤y E g. Equality in the chain requires g constant by strict convexity of the reciprocal and g=L(E X)/y. The scalar minimizer is unique by strict convexity. Hence g>0. Also E L(X)≤y E g by lower semicontinuity and the likelihood identity. Strict convexity of L now forces X constant.

But deterministic limiting g>0 implies the true-sign log ratio Hℓ converges to a normal of mean 2yg and variance 4yg. Indeed the increments expanded at b above have predictable mean summing to 2yG+o(1) after sign multiplication, conditional variance summing to 4yG+o(1), and size O(N^(−1/2)). The conditional characteristic function argument of [1199C](../phase-1199-nonlinear-reference-correction/FINAL-MEMO.md) applies unchanged: the product for the centered increments tends to the deterministic Gaussian characteristic function, and division by that product gives a uniformly bounded mean-one martingale. This proof is uniform in the continuous prior because only bounded pilot scores at b enter. Thus X has a nonconstant squared hyperbolic tangent distribution. Contradiction. This strictness supplies no quantitative extra margin.

## AIC1201D · PROVED · Example ceiling

Use c=3/5, d=4/5, A=2, η=1 and r=1. In (1) S=14/5 and y=25/4. Replace L by its first 40 positive terms and lower bound the resulting convex objective by its affine tangent at x=0.68092, chosen after exploratory evaluation. The minimum of that line on [0,1] is a lower bound on the original feasible domain. The [exact program](checks/ceiling.py) gives

    liminf N R_N/4 > 7.328291.

By [1199](../phase-1199-nonlinear-reference-correction/FINAL-MEMO.md) the optimal fixed-information benchmark in these units is at most 4608925/598328. Thus even relative to the best fixed limiting information level, the asymptotic fractional savings are strictly below 0.048646. They are positive by 1200B since A²>56/25. This is a ceiling for the additional stopping benefit only, not for quantum memory versus a classical record.

## Next decision · OPEN

Determine whether the random-cost bound and posterior dynamics can be combined in a tight sequential control problem. A finite experimental stopping gain and independent priority remain open.
