# CLOSED · Reversal under both release and integrated drive allowances

## Record check

[379-1](../phase-379-pooled-release/FINAL-MEMO.md) reopens at matched integrated coupling. [Search](bibliography/). Priority OPEN. Use the physical binary reporting subclass below for **both** designs. [Exact checks](checks/). This tests the designated weak estimator, not the optimum over assisted experiments.

## MDC1 · PROVED · A paired variance bound

Keep PLR1 except that each axis receives n=304 fresh signal pairs. Assume each detector measures occupation followed by a possibly correlated classical reporting channel. Given the two true bits its l-th click has conditional probability d_il+g_il times the l-th bit in the following precise sense

    Pr(click_l=1 | b₁,b₂)=d_il+g_il b_l.

Use SWC1 bounds and the same independence across trials conditional on the precommitted sequence. No factorization between reports is required. This is stronger than specifying two means on only the actual input family. It includes independent capture loss with classical detector noise. No cross-arm dependence of the individual conditional probabilities is allowed.

Write g,d for the arm-averaged slope and intercept at a given slot, t=||θ|| and λ=.8. Because the emitted and measured waveforms are identical and real, the two-mode covariance before the balanced rotation is I/2+λ θ·σ even for different thermal frequencies by CME3 and SPF1. Its determinant P=.25−λ²t² is the true double occupation probability by Wick and is invariant under rotation and swap. Given double occupation, both reports click together with probability at least 2g+2d−1 by the union bound. This remains a lower bound even if negative. The swap-averaged expected sum of clicks is g+2d. For the signed half difference Z,

    E Z² ≤ [g+2d−2(2g+2d−1)P]/4
          = 1/8+d/4+(2g+2d−1)λ²t²/2.

Its mean in axis j is gλθ_j. Sum the two potential variances at that same slot to obtain

    Var_x Z + Var_y Z ≤ 1/4+d/2+[2d−(1−g)²]λ²t².

This subtraction is essential. The gain term can be discarded only after summing over axes. No simultaneous measurement of the two settings is assumed.

## MDC2 · PROVED · Concentration beats the fixed estimator

Use the random permutation of PLR1 with 1000 bright and 1000 vacant pilot slots, 608 data slots and the remaining slots idle. Keep the real cosine-power envelope, private swaps, .8 release for all active slots and .955 capture. The two potential variance sums in MDC1 average with equal weight under the permutation. More explicitly, condition first on allocation and pilot outcomes, bound the reciprocal squared gain by 1/.90² and then use inclusion probability n/100000 per axis for each slot. The total conditional variance contribution after averaging is at most

    [.25+.0002/2+2·.0002·λ²·.35²]/[n(.90λ)²].

The gain pilot L² error is below .023 as in PLR1. The group slope L² deviation is below .0128 by the population variance bound .90·.055 divided by n. The squared conditional bias contribution is at most .35²[(.023+.0128)/.90]². Their sum is below .0018. In contrast the PLR2 instance is inside this reporting subclass and gives risk above .002 for the weak estimator. Thus the reversal holds for the specified procedures in worst-case risk.

The data release per arm is 608·.8<980 and the dimensionless integrated squared source coupling is 608 log 5<608·1.61<980≤98000·[−log(.99)]. Pilot release and integrated coupling agree. The same capture fraction on fewer active slots costs no more integrated detector coupling. Both obey the CME4 common peak and derivative caps. Neither the peak amplitude actually attained nor the per-shot release is held equal. These are shared upper allowances, not equality of consumed energy. A calibration slot still cannot carry the unknown signal.

## OPEN

The weak per-shot theorem remains valid in its class. A lower bound for the unrestricted optimum with pooled controls cannot be inferred from this single-estimator reversal. Test the optimization of the full assisted class against concentration, and account for dead time and reset if these determine admissible pulse schedules.
