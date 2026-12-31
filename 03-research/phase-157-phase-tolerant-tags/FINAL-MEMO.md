# CLOSED · Finite risk with unequal capture

## Record check

[Eight-rail envelope](../phase-155-unequal-capture/FINAL-MEMO.md), [ordering](../phase-156-early-mixing/FINAL-MEMO.md), [estimator](../phase-154-destructive-certificate/FINAL-MEMO.md), [GS leads](bibliography/), [arithmetic](checks/). Route 156-2 reopens under residual phase drift. Priority OPEN.

## TPT1 · PROVED · A predictable bias budget

Use DSC1 with UCRL1 routing. Let g_i be the product of eight amplitude transmissions, η_i=g_i C_i the data gain and ξ_i the conditional pilot mean. Retain private current controls. Suppose g_i≥0.90 each trial and the realized average η_i≥0.96 almost surely. All residual phases below are in logical coordinates, independent of current choices conditional on history, and common across the two data copies rail by rail. They therefore cancel on the opposite flips. Independent phase errors between data copies are outside the claim.

For late mixing after these phases, UCRL2 gives average absolute gain discrepancy at most

    average (1−g_i)²/2 ≤ 0.05 average (1−η_i) ≤ 0.002.

For early mixing, allow residual rail phases between mixing and capture. Assume maximum pairwise phase spread at most 0.027 radians in each packet, using representatives in a common interval. For a complementary transition x to x' the phase is a difference of two sums of two phases, bounded in magnitude by 0.054. The independent X/Y axis averaging of CWT2 still kills distinct matrix units: each surviving term now carries its phase. The storage permutation wrapper makes each diagonal transfer equal to real C_i in expectation. Pairing opposite transitions therefore multiplies the first mean by an average of cosines in [1−0.054²/2,1]. The second factor has the same bound with identity storage. Condition first on the residual phases so no independence of these two phase patterns is needed. The product changes by at most 0.054²<0.003. These statements assume stable inverse mixers and the two independently drawn pilot settings. Thus either placement permits a common average absolute discrepancy bound b=0.003. The numerical tolerance is sufficient only.

## TPT2 · PROVED · Second moment

The private capture permutations keep the diagonal uniform within each output charge block on data. Conditional on any initial string the probability of no occupation change in the second packet is at least the product of its transmissions, at least g_i²≥0.81. Charge one and three therefore have per-string mass at most 0.19/4. Reaching vacuum or full occupation requires two specified flips, each with probability at most 0.19 since each transmission is at least 0.81. Independence bounds either mass by 0.19². Charge two has per-string mass at most 1/6. Consequently the JTT3 sign second moment bound still holds for arbitrary first storage. Permutations here must be private from the storage noise.

## TPT3 · CONDITIONAL · Always-answer separation

Keep the DSC4 scores V_i,L_i at p=0.08 and n=50000. Now the predictable mean of V_i+h L_i is h(1+η_i−ξ_i). The mean discrepancy from h averaged along each path has norm at most b. The centered average has mean squared norm at most

    [24/(1−p)+2(0.04+b)/p]/n < 0.0234²

by disjoint firing and average pilot gain at least 0.957. The predictable negative count sum is at most 86. Return the center above 146 clicks. This event has probability below 10^(−6) using the DSC4 exponential argument with base 8/5. Otherwise divide average V_i by 1−2K/(np)≥0.927 and project onto the disk. The triangle inequality gives worst squared risk below

    ((0.0234+b)/0.927)² + 10^(−6) < 0.00082.

This remains below the FMG1 floor 0.00087 on the common ideal submodel with the DSC3 source choices. This predeclared design changes the fallback threshold. No trial reports or laboratory tolerances have been observed. The risk assumes high data transfer independently of the test outcome.

## Next boundary

Both placements assume a fixed relation between data copies. Test whether the pilot pair can share randomized axes to cancel an arbitrarily large common downstream phase without requiring a calibrated phase interval.
