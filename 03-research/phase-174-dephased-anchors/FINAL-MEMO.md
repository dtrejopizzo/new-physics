# CLOSED · Noisy anchors are shared

## Record check

[Retries](../phase-168-bracketed-retries/FINAL-MEMO.md), [pilot](../phase-167-heralded-sign/FINAL-MEMO.md), [relative disk](../phase-134-relative-disk/FINAL-MEMO.md), [thermal transfer](../phase-173-touching-windows/FINAL-MEMO.md), [sources](bibliography/). Route 173-1 reopens through finite storage time. Priority OPEN.

## DAC1 · PROVED · Independent phase memory

Use BRR1 at b=5, k=6790. After capture store the first packet for a fixed time Δ until packet two is available, then read immediately. On each stored rail independently apply the number phase π with probability (1−g)/2, otherwise zero, independently between trials. This also models any independent random phases with common real first characteristic coefficient g because the local occupations are binary. Assume constant unknown g in [d,1] with d specified in advance. Keep the BRR1 sign schedule and all other hypotheses. Process adaptive decisions between pairs only.

First work in the vacuum comparison. The storage map preserves charge and all rail totals so waiting times and timeout bounds are unchanged. For an accepted pilot the two exchanged assignments differ on two stored rails. Their coherence is multiplied by g². Thus accepted anchor A_i is a sign of mean g² s_i with variance 1−g⁴. The spectator does not enter this measurement. In RDI1 all contributing exchanges differ on four stored rails, hence a successful signal vector has mean g⁴ s_i h and unchanged second moment 24. At g=0 the twirled signal states lose every parameter entry, so no uniform consistency is possible on an unrestricted visibility interval containing zero (opposite unit targets have identical records and average risk at least one).

Condition on the vacuum success pattern with no timeout. Times are fixed and the successful trials are independent given these flags since the scheduling rule never uses measured signs or data values. Write m_j for the mean of the true data signs in group j. For the unscaled BRR average W with observed anchors, conditional on anchors the covariance trace is at most 24/(bk) since each bracket has modulus at most one. Its conditional mean is

    g⁴ h Σ_j m_j (A_{j−1}+A_j)/(2k).

The coefficients inside the scalar sum have absolute mass at most one and maximum at most 1/k, including endpoints. Independence of anchors gives additional covariance trace at most (1−d⁴)/k by total variance. This counts the shared endpoints. Averaging over anchors yields g⁶ c h with 1−J/k≤c≤1 by BRR1.

## DAC2 · CONDITIONAL · Timing envelope

For J≤k set u=(1−d⁶(1−J/k))/2. Divide W by 1−u and project onto the disk. The conditional bias before projection has norm at most u/(1−u). Adding the vacuum timeout allowance and then TWC2 for the same noisy instruments gives squared risk at most

    [24/(bk)+(1−d⁴)/k+u²]/(1−u)² + 2 × 10^(−6).

The classical comparator still admits the constant-sign submodel and local dephasing can be simulated locally. Its worst risk exceeds 869 millionths as before. For exponential g=exp(−Δ/T₂), T₂≥nΔ implies g≥d=1−1/n by the tangent bound. [Exact arithmetic](experiments/anchorcost.txt) gives the following sufficient conditions.

| Maximum changes | n | Upper risk in millionths |
|---|---:|---:|
|155|10000|867|
|100|1000|833|
|50|500|819|
|0|500|755|

With contiguous pulses Δ=8192/Ω from end of capture to end of next capture. Any fixed intra-pair gap adds to Δ. Inter-pair processing delays need no coherent storage in this protocol. These are sufficient engineering assumptions, not measured lifetimes or necessary thresholds. Dephasing during capture, unequal rates and charge loss during storage are excluded. Next test whether unused spectator counts can calibrate g without additional packets.
