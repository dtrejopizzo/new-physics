# CLOSED · A moving spatial nuisance with a fixed target

## Record check

[554-2](../phase-554-spatial-flux-contrast/FINAL-MEMO.md) reopens for changes between slots. [Search limits](bibliography/README.md). Guard parameters and the exact-sector comparison chosen after design. Priority OPEN.

## AFG1 · CONDITIONAL · One confidence radius for adaptive shifts

Use the SFC3 graph with independent slot circuits, static over each transit. Before the current assignment commit both potential slot fields and the source law. Allow arbitrary dependence on earlier history. In each slot the neutral slope absorbs its background into the preparation. The linked slope additionally contributes θ+b_s, where θ is fixed and |b_s|≤R by SFC1. Use the assignment-independent drift and noise conditions of [DCL2](../phase-551-drifted-click-law/FINAL-MEMO.md). Before rounding and implementation error the informative record relative to θ is

    b₂+W or b₁−W with equal probability,

where W is the chronological neutral difference and has the null law. This follows from folded translation for each slot and the fresh order sign. The noise about θ need not be symmetric. Only the comparison variable ±W is symmetric.

Use [DAQ1](../phase-539-delayed-assignment/FINAL-MEMO.md) with a=7/640, rounding h=2π/65536 and broad guard one. Replace the two informative arcs by (y−a−p+h,y+1) and (y−1,y+a+p−h), with padding p. Keep all other thresholds. Certify radius A=a+p+R for (R,p)=(0.00008,0) or (0.009,0.009), including any smaller actual shift under the chosen cap.

Set θ=0 in residual coordinates. For every y from A to π−1−h−R the first arc lies in the same fixed interval (h+R,π−h−R). Its observed membership implies ±W in (0,π) in the rounded comparison. Thus conditional probability is ≤1/2+E with E=0.000642 including implementation errors. Reflect for negative centers. This fixed-interval argument covers the entire scan without selecting a center from data first. As in DAQ1, pad failed quotas, condition on the type sequence only for this side argument, and dominate each count by the 0.501 binomial. Randomized thresholds cost at most 0.0048 combined.

For remaining centers an informative broad pass implies observed absolute residual above π−2−h−R. This single necessary event requires |W|>π−2−2h−2R in the ideal comparison. Null passes require |W|<1+h. These are disjoint since π>3+3h+2R. Thus the sum of conditional probabilities given respective types is at most 1+2E<1.0013. Without conditioning on type counts, the [WNE1](../phase-537-weighted-null-evidence/FINAL-MEMO.md) dominating product has conditional mean multiplier at most one and costs 1/5000 by Markov. Missing outcomes only lower the statistics. Overall wrong-report probability is ≤0.005 over all runs.

## AFG2 · CONDITIONAL · Availability without a static residual

Keep DCL3 and DAQ2 benchmark assumptions, including a combined neutral preparation slope difference ≤0.0001 per pair, common router drift per pair, conditional admission ≥0.70 and total deletion ≤0.02. The bound on the linked residual does not imply the neutral slope condition. Subtract the neutral preparation difference for analysis. Relative to the matched linear ladder, the total displacement before rounding is bounded by R+0.0001. The comparison noise Z is symmetric by random reversal. An inner radius r=a+p−2h−R−0.0001 guarantees both sides. Absolute noise below 0.99 guarantees the broad guard, since 0.99+R+0.0001+h<1. For either side a sufficient interval is (−r,0.99) or its reflection.

The [SLR3](../phase-548-serial-label-routing/FINAL-MEMO.md) ideal sector is exact. The physical routing error is already charged in E. In this comparison each folded slot has Fejér law about its peak, by squaring the normalized equal-amplitude sum and folding the common narrow envelope. With d=256 and differential rms angle v=14/4096, the kth cosine coefficient for the difference is at least (1−k/d)²(1−k²v²/2) by conditional independence of the emissions and the cosine bound. Integrating the density gives central probability at least

    r/π [1+2 Σ_{k=1}^{255} (sin(kr)/(kr)) (1−k/d)²(1−k²v²/2)].

Use π≤22/7 in h to shrink r and in the denominator, and the alternating sinc series through degree six (the tail decreases for kr<3). The [check](checks/guard.py) gives ≥0.495199 for the smaller cap. The older sorter penalty produced a lower estimate of only 0.491831, insufficient for the intersection test. It would charge a discarded sorter in addition to the actual router. For the outer tail even the older conservative bound F=2ρ+(20v)²+4/(3d·0.47), ρ=(22/7)²/5760, suffices by the two Fejér tails and 0.05 drift split of RNG3.

Writing C for the certified central lower bound, the intersection, either side and union thus have probabilities at least C−E, (1+C−F)/2−E and 1−F−E, exceeding 0.492, 0.735 and 0.978. Null broad passes satisfy the last bound. These are exactly the increasing sets needed for WNE2. The same conditional dominance and deletion subtraction transfer DAQ2 quota-80 availability above 0.5370 for each design. At R=0.00008 this preserves the static radius 0.0110175. At R=0.009 the padded design gives 0.0289375 radians. Neither is claimed optimal.

## OPEN

A changing connection during transit may produce frequency mixing and an induced electric field. The frozen graph argument does not cover it. Next derive a time-dependent gauge comparison that includes scalar potentials and prices the finite transit.
