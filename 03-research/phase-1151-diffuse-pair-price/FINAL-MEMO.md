# CLOSED · Diffuse pair occupations at the quadratic boundary

## Record check

Reopen [1150-2](../phase-1150-dyadic-incident-regret/FINAL-MEMO.md). Refine the two-particle expansion in [1148B](../phase-1148-incident-score-cancellation/FINAL-MEMO.md) before using the local estimate of [1149C](../phase-1149-quiet-column-absorption/FINAL-MEMO.md). [Checks](checks/) cover finite stress parameters. [Search](bibliography/) incomplete.

## DPP1151A · PROVED · Statement

In the matched experiment of [1146](../phase-1146-fourth-direction-frontier/FINAL-MEMO.md) take arbitrary collected covariance G, η=Tr G=o(1), λ=||G|| and u=||G P_R||_HS for register R. Assume

    ηλ + D u² = o(t).

Then Δ=Φ(G_TT)+o(t), including the clean-fraction criterion and isotropic transition. A sufficient condition is ηλ+D²λ²=o(t). This alternative allows η²/t to diverge. The result neither requires nor implies the 1150 budget.

## DPP1151B · PROVED · Retain the extensive term

Use the three two-particle blocks P=H wedge R, Z=(H wedge T)⊕∧²H and L=∧²E, E=T⊕R. Set d=det(I−G), F=G(I−G)⁻¹. For the optional unit head h and register vector j let t_h⁰=1−p when present and 1 otherwise, t_j⁰=1−p. The conditional density equals d times

    t_h⁰ t_j⁰ ∧²G_EE  (extended by zero off L)
    + p t_j⁰ J(P_h tensor G)J* + p t_h⁰ J(G tensor P_j)J*
    + p² [P_hj + dΓ(G)P_hj + P_hj dΓ(G)]

up to trace norm O(ηλ), uniformly. Here P_hj projects on h wedge j, zero for absent head. To verify, use the exact determinant update of 1148B. Replacing F by G costs ||F−G||₁≤ηλ/(1−λ). In the base exterior square the determinant coefficient differs from t_h⁰ t_j⁰ by O(λ), and ||∧²F||₁=O(η²). Deleting all head rows and columns of G before taking this square costs O(ηλ) because ||G−(0⊕G_EE)||₁≤9λ by the fixed head rank and the tensor difference formula. The single updates have rank-bounded coefficients differing from the displayed projectors by O(λ) in trace norm and multiply an odds of trace O(η). In the double update, conjugation of a rank-one projector by ∧²(I+F) has residual trace norm O(λ²) after the two linear derivatives. Keeping d common avoids an O(η²) replacement error on the single terms.

The new base term has zero signed average by separate tracelessness at fixed head presence. On L the leading mean therefore is

    W_L=d(1−ap)[(1−p) ∧²G_EE + (p/D) J(G_EE tensor P_R)J*].

Here restoring the omitted selected mass in scalar coefficients costs O(t²), and signed moments on L are O₁(ηλ+t²). Only this base term could have trace of order η² beyond the retained first variations.

## DPP1151C · PROVED · Absorption and attainable price

Apply 1149C with the entire register good. More precisely the incident HS norm bound becomes C(u+λ/√D): the uniform register single term applies G to a three-dimensional head input with HS norm ≤√3 λ, repeated D times and divided by D. The same bound covers both double derivatives together with O(u) for their register leg. The unchanged scalar d stays bounded away from zero. For local vacuum regret d_P the incident error is at most C√(D d_P)(u+λ/√D), so after subtracting d_P the cost is O(Du²+λ²). No link from Z to L occurs at first order. The entire dephased deficit thus dominates Tr W_L Q_L−o(t). An exact vacuum tetrahedral compression, optimal Z and zero on L attain the dephased optimum to o(t); the same comparison charges only Tr W_L Q_L+o(t) for the joint completion.

For the upper bound use the fourth character of 1146A as in [1147D](../phase-1147-register-exchange-universality/FINAL-MEMO.md). Drop the positive base pair term. The ordered projection then charges at least the Schur complement of G_RR, whose rank-D difference from G_TT costs o(t) by 1147C. The d factor changes the optimized upper estimate by o(t) since the charged cost is O(t).

Conversely take an optimizer Y for Φ(G_TT). Its cost Tr Y*(G_TT tensor I)Y is O(Dt) by comparison with zero. Project the register output to the spectral space of G_RR below √η/D, losing o(D) register dimensions and o(t) response by the register marginal of V. The ordered cost cannot increase. Write Y₀ for the projection. By the exterior tensor formula and squared triangle inequality,

    Tr (JY₀)* (∧²G_EE) JY₀ ≤ 2(√η/D) Tr Y₀*(G_TT tensor I)Y₀ = o(t).

The other term in W_L charges exactly the ordered cost times d(1−ap)p/D. Insert the four effects of 1146B with JY₀. Their tetrahedral compression kills the incident errors. Their captured cross response and full price prove the claimed lower bound. Thus the large pair trace is retained through the comparison and becomes negligible only on the constructed record.

## DPP1151D · PROVED · Fully coupled test beyond the boundary

Let M=D², K=M+D+3, t=D⁻³ and choose the environmental count floor(D²/δ²) with δ=128t. For sufficiently large D this gives M as required. Let v be flat on K ports and G=t(I+vv*). Then λ=2t, η=(K+1)t, η²/t grows like D and (ηλ+D²λ²)/t tends to zero. Every head, tail and register coordinate couples to every other. The base pair trace is at least choose(M+D,2)t² before its positive scalar coefficient. Hence this term alone exceeds signal order. The minimum occupation t and maximum 2t fit the interval realization of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) at large D.

The tail compression differs from tI by rank one. By 1147C and the isotropic formula in 1146C,

    Δ/(At) → 2/39.

This is the fraction of ideal leading explained-payoff gain, not an absolute success probability. The same proof with t=D⁻⁴ gives η²/t→1 and the same limiting ratio. Neither example establishes a universal transition for concentrated backgrounds.

## Next decision · OPEN

The condition Du²=o(t) charges even the common head measurement on a noisy register. Can that term be absorbed by the exact register-weighted head slack, leaving only head-dependent perturbations? Concentrated quadratic-boundary noise, hardware and independent priority remain open.
