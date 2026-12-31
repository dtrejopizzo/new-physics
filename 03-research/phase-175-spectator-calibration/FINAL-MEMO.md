# CLOSED · Calibration from discarded retry outcomes

## Record check

[Memory](../phase-174-dephased-anchors/FINAL-MEMO.md), [pilot](../phase-167-heralded-sign/FINAL-MEMO.md), [schedule](../phase-168-bracketed-retries/FINAL-MEMO.md), [sources](bibliography/). Route 174-1 reopens with spectator outcomes. Priority OPEN.

## SPC1 · PROVED · Random sample size

Use DAC1 with fixed vacuum transmission (199/200)². In every pilot attempt, including failures, apply HSM1 also on the other path pair with matched axes and known sides. Its distinguished sign is always positive. Conditional on common rail phases the pilot factorizes over path pairs by fixed charge and disjoint preparations and gates. Vacuum losses and stored phase errors factor too. The invariant counts have laws independent of the common phases. Thus the spectator flag is independent of the tested flag and sign, with the same probability p=(199/200)^4/2. Given acceptance the spectator sign has mean g². It costs no extra slot. This reasoning takes place before thermal transfer.

Pre-generate the independent flag streams for pilot attempts. On completion with fewer than 6000 spectator successes, either the first 12900 pilot attempts already contain at least k+1 tested successes or those attempts have fewer than 6000 spectator successes. This union is valid even if some latent attempts are unused. With z=11/10 the probability is bounded by

    (1−p+pz)^12900 z^(−k−1) + (1−p+p/z)^12900 z^6000 < 10^(−6)

by exponential Markov and the [check](checks/). Return the disk center on this failure or timeout. Conditional on successful flags and times, the first 6000 accepted spectator signs are independent of W. Their mean clipped to [d²,1], denoted x, has mean squared error for g² at most v/6000 with v=1−d⁴. Equal visibility matters. If the tested rails alone have zero visibility and the spectators are perfect, spectator records alone equal those for perfect storage while the signal exchange vanishes.

## SPC2 · CONDITIONAL · Calibrated comparison

Put u=J/(2k). Project W/((1−u)x³) onto the disk. Conditional on flags and x the variance numerator is bounded by DAC1. For the mean error numerator use

    |g⁶ c − (1−u)x³| ≤ u + 3|g²−x|

by the bracket range and the Lipschitz bound for cubing on [0,1]. Triangle inequality in quadratic mean and x≥d² give total risk at most

    [24/(5k)+v/k+(u+3√(v/6000))²]/[(1−u)² d^12] + 3 × 10^(−6).

The allowances cover timeout, short calibration and the same TWC2 thermal transfer for the entire policy. FMG1 already allows known pilot substitutions. The [receipt](experiments/spectator.txt) rounds square roots upward by integer arithmetic.

| J | Sufficient T₂/Δ | Upper risk in millionths |
|---|---:|---:|
|0|110|858|
|50|200|852|
|100|500|861|

The initial assertion also required J=155 at ratio 20000 and failed (ceiling 874 millionths). The check now explicitly preserves this failed certification. It does not disprove advantage. Retain DAC2 at 155. The estimator choice must precede data acquisition. Next test unequal path visibilities with a known change of pilot routing, since the untargeted pair alone need not represent the tested pair.
