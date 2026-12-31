# CLOSED · Delayed feedback with adaptive drift

## Record check

[1046](../phase-1046-private-phase-tracking/FINAL-MEMO.md) route 1046-2 reopens by limiting corrections. [Design](DESIGN.md), [search](bibliography/), [check](checks/delay.py), [output](experiments/delay.txt). Block size selected during analysis. Priority OPEN.

## DPF1047A · CONDITIONAL · Timing

Keep PPT1046A–D including the common response committed before each private coin. Use 20000 rough slots unchanged. Follow with 400 blocks each starting with ten discarded slots for processing the preceding record and then B=190 active slots. Discarded cells are ignored by the estimator, with fresh labels as usual. Freeze x at its previous value in the analyzer formula throughout each active block. Replace 2YZ in the projected update by its block mean, with j now the block index. The final estimate requires no further probe. This permits ten slot periods for feedback, still requiring fast private label selection and switching between preset angles.

## DPF1047B · PROVED · Uniform risk under these assumptions

Work on the product reference conditional on a successful rough history. In block j let d be the initial lifted error as in PPT1046C. Each active score has predictable mean g_i d with g_i=A_i cos(h_i) sinc(d/2), using sinc(0)=1. Thus c=0.569 ≤ g_i ≤ C=0.695 by PPT1046C and [PEE1045B](../phase-1045-partner-error-envelope/FINAL-MEMO.md) since 0.665 times 1.044 is below C. The average centered score divided by c is a martingale sum M with conditional mean zero given block start and second moment at most V=3.2/(Bc²) by orthogonality. The average slope divided by c, G, lies in [1,C/c] but can depend on M.

Projection cannot increase distance to the lifted target. Hence j² times squared terminal error is bounded by ((j−G)d−M)². In the cross term subtract the deterministic midpoint of the G interval before taking expectations, since d is known at block start. Cauchy–Schwarz then gives a recursive mean square upper bound starting at w₀=0.4²:

    j² w_j = max(j−1,C/c−j)² w_(j−1) + V
             + (C/c−1) sqrt(V w_(j−1)).

This retains within-block adaptation. The check rounds each radical upward to a multiple of 10^−15 by integer square root. All coefficients are nonnegative. Adding 32/(3·10^9) for rough failure and 8·10^−15 for transfer as in 1046 gives squared chord risk below 0.000134, strictly below the emitted-plane minimax lower bound 0.000139 on the same 100000 slots. The receipt reports blocks, active slots per block and upper risk in billionths. A preliminary loose C=1 calculation at this split gave 142327 billionths, inconclusive. No optimal delay threshold follows.

The separation concerns a continuous phase and a specified access restriction. It leaves open which general recovery obstruction the gap certifies when nuisance histories and allowable control channels are included.
