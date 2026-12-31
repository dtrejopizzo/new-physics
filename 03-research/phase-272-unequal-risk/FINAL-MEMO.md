# CLOSED · Anisotropic phase risk with randomized drift cancellation

## Record check

[271-1](../phase-271-phase-risk/FINAL-MEMO.md) reopens with unequal contrasts. Use [CPH1–3](../phase-270-continuous-phases/FINAL-MEMO.md), [ERP2](../phase-269-reference-probe/FINAL-MEMO.md) and [OCR2](../phase-268-coherent-record/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## Experiment

Use FPR1's independent heralds, launch budget, switch, code and Euclidean squared loss. Replace the balanced class by physical symmetric channels within .005 in each contrast of (.798,.732,.940) in edge order 01,02,12. ERP2's CAT2 point is included. Assume this envelope as prior engineering information, without knowing actual contrasts. The static model permits a stronger uniform upper bound in scope: even an arbitrary predetermined sequence of offsets b_t and contrasts is allowed provided both b_t and a_t=b_t+θ are in the radius R=.11 disk at every attempt and the same contrast vector applies to both possible settings at that attempt. Fresh readout randomness, switch and herald independent of these sequences. No arbitrary setting bias. The extension to changing offsets was added after the static calculation.

## UPR1 · PROVED · Weighted information ceiling

For the lower bound restrict to the actual CAT2 point at m=.51 with static offsets as in FPR1. Let W act by 1 along (0,1,−1)/√2 and β=1.16 along (2,−1,−1)/√6. For phase x before switch scaling the unassisted Fisher matrix I per pass satisfies

    tr(W I W) ≤ 2 C²,   C=.94.

To prove it, normalize each output effect as in CPH1. Its density 1+l has l the input expectation of a Hermitian zero-diagonal A. By OCR2 its three upper entries have magnitudes |n_i|c_i in edge order, with Σ n_i²≤1, and the cyclic product is purely imaginary. The last property survives diagonal phase conjugation.

For a unit direction (u,v) in these coordinates let D be the derivative of A along W(u,v), divided by √2 C. Thus cyclic entries multiply by i d_i/C for signed differences summing to zero, with absolute d_i given by |u±√3 βv|/2 on the two weak edges and |u| on 12 (the signs may interchange). Put h_i=c_i |d_i|/C.

We claim (1−h₁²)(1−h₂²)≥h₁²h₂² h₃² with h_i≤1 (indices 1,2,3 in edge order). Use upper contrasts .799,.732,.94. The larger weak coefficient may be paired with the larger absolute difference since this maximizes the sum of weak squares at fixed product. Write t=√3 β |v|/(|u|+√3 β |v|). Then the upper squares in that pairing are A₁/D₀,A₂/D₀,(1−t)²/D₀ with

    D₀=(1−t)²+t²/(3β²), A₁=(.799/C)²/4, A₂=(.732/C)²(1−2t)²/4.

The weak squares are below one even separately by (.799/C)²(1+3β²)/4<1. The [check](checks/unequal.py) proves strict positivity of (D₀−A₁)(D₀−A₂)D₀−A₁A₂(1−t)² using exact degree-six Bernstein coefficients on 32 equal intervals. Seven distinct evaluations uniquely recover each polynomial and Bernstein basis weights form a probability vector.

For s²+q²=1 consider B=sA+qD. Its determinant has absolute value 2|q|³|n₁n₂n₃|h₁h₂h₃: in the cyclic product the linear term vanishes by the difference sum, and even terms contribute no real part.
The deficit of the sum of squared upper entries from one is at least

    q² Σ n_i²(1−h_i²) ≥ 2q² |n₁n₂| h₁h₂h₃ ≥ |det B|.

Thus I₃±B have nonnegative principal minors, including their determinants. Taking expectations and optimizing s,q and direction gives l²+||W∇l||²/(2C²)≤1. Divide by 1+l and integrate, using mean l zero, proving the ceiling. This argument bounds arbitrary single-output POVMs.

In FPR1's submodel a=θ/2,b=−θ/2 take the same square prior oriented along W's axes. The weighted joint score WZ has second moment at most 100000 m C²/2 + 5(1+β²)/R² by conditional centering and π²<10. Its mean pairing with estimation error is tr W by integration by parts. Hence every unassisted strategy, even with adaptive allocation and known contrasts, has worst risk at least (1+β)² divided by that upper moment, exceeding .000198527 rad².

## UPR2 · PROVED · Uniform finite upper bound

Use the first 50000 passes or report zero on shortage. On each launch choose sensing or bypass by independent fair coin. Use FPR2's signed label vector Y with independent fair decoder sign. Let L be the nominal contrast Laplacian divided by three on the plane and L⁺ its inverse there, zero on constants. Average 2σL⁺Y over accepted passes, with σ=+1 for sensing and −1 for bypass. This spends half the launches in expectation on offset calibration. No fitting of individual contrasts is needed.

Condition on herald indices. Each summand has mean L⁺[F_t(a_t)−F_t(b_t)] by switch independence. The FPR2 sinc bound relative to L gives bias norm at most 2R(.005+R²/3)/.732 since L≥.732 on the plane. This applies before averaging even when the offset changes each launch.

The decoder-sign averaged label probability equals CPH2's zero-phase expression with each contrast multiplied by its edge cosine. It differs from nominal by at most 8(.005+R²)/27 using 1−cos z≤z²/2. Write p_i⁺ for these upper bounds. Then E||L⁺Y||²≤V=(9/4)Σ p_i⁺||L⁺e_i||². The check uses the two-dimensional inverse formula with trace of L and determinant on the plane (sum of pairwise nominal products divided by three, by expansion of principal minors). Independence bounds total variance by 4V/50000. Adding squared bias and 4R² exp(−20) for shortage gives at most .000191200 rad² by the [receipt](experiments/unequal.txt). This proves strict minimax separation for both the static and predetermined varying classes. It does not bound performance at each individual parameter relative to every competitor.

## OPEN

Derive or test the assumed contrast envelope from physical controls. A setting-dependent offset can absorb θ into the sensing arm and invalidate randomization. Neither reference cost nor time-bandwidth feasibility follows from a launch count.
