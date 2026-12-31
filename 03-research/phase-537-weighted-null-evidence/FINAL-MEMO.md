# CLOSED · Weighted null evidence for mismatched slots

## Record check

[536-2](../phase-536-randomized-null-guard/FINAL-MEMO.md) reopens for improved availability. [Search limits](bibliography/). Priority OPEN. Keep RNG2 physical resources, exogenous flags, assignment blindness, and the RNG3 benchmark for power only. Parameters and the three-probability comparison are post-design analytic choices, fixed before any data. This is a change of decision rule and a sharper lower certificate, not a measured increase in the true rate.

## WNE1 · PROVED · Safety without the single-failure veto

Use 130 pairs as in RNG2. Choose informative probability p=7/8, null probability 1−p, with independent order sign on informative trials. Equalize external retention by the same null thinning. Keep each retained difference, including fixed default values on intrinsic dumps. Keep the same two open side arcs at candidate y and the same broad passes: distance below one radian from y on informative trials, from zero on nulls. There is no minimum retained count.

For m informative retained pairs let T be a binomial variable with m trials and probability 0.501. Take k minimal with Pr(T≥k)≤0.0024. Draw a fresh independent uniform 16-bit integer after acquisition. Lower k by one for both sides and all candidates if the integer is below

    floor(65536 (0.0024−Pr(T≥k))/Pr(T=k−1)).

Require both side counts to reach this common threshold. As in RNG2, for a false center at distance from a=7/640 through π−1−h, with h=2π/65536, one side is contained in a fixed semicircle trimmed by h about the true axis. The count in that trimmed region is stochastically below T by symmetry and conditional binomial comparison, conditioning on the assignment types and retention but not order signs. Threshold randomization gives a one-sided risk at most 0.0024. Both directions cost at most 0.0048. A fresh independent draw matters: selecting the lower threshold after inspecting the count without this rule would lose the calibration.

For each retained pair use a positive factor

    [λ+(1−λ)I/q] / 1.0013,

where λ=1/32, I is the broad-pass indicator and q is p or 1−p according to the type. Require product at least 5000. Scan for a passing center as in CFC1, abstaining if absent. The strict arc indicators and factor monotonicity ensure a passing endpoint also has a passing neighborhood.

For a false center closer to the antipode, replace its informative pass by the fixed necessary condition that the absolute residual about truth exceed π−2−h. Leave null passes unchanged. The resulting product dominates all such candidate products simultaneously. Condition only on the exogenous retention schedule and the past. Before rounding and implementation errors, the necessary informative and null conditions require respectively |W|>π−2−2h and |W|<1+h in the common chronological noise law of RNG2. These events are disjoint. Thus the sum of the two conditional pass probabilities given their respective assignments is at most 1+2E for E=0.000638. Averaging I/q over assignment exactly gives that sum. Since 1+2E<1.0013, the dominating product has expectation at most one by iterated conditioning. Markov bounds the far risk by 1/5000. This argument must not condition on assignment counts. Total wrong-report probability is at most 0.005, with no contrast or within-pair equality assumption. Order-dependent response outside the stated tolerance still invalidates the test.

## WNE2 · PROVED · Availability by a four-outcome comparison

Use the RNG3 family with linear phases differing by at most 0.0001, common phase arbitrary. At the true center the two sides are subsets of the broad guard and their union is that guard. By RNG3 the broad probability is ≥0.978 for each type. Both informative sides pass together with probability at least 0.494776−E>0.492 by shrinking the central interval for rounding and offset. Each has probability at least (1+0.494776−0.022)/2−E>0.735 by symmetry of the matched comparison and its far tail.

The conditional pair of informative pass bits dominates the comparison law

    neither 0.022, only first 0.243, only second 0.243, both 0.492.

Indeed every nontrivial increasing subset of the two-bit square is the intersection, either coordinate, or the union, and the preceding inequalities cover all four. Integrating upper level sets gives dominance for every increasing payoff. For nulls use independent comparison pass probability 0.978. Conditional on retained types and on the independent threshold draw, passing at truth increases in every bit. Backward induction replacing the last conditional law first therefore lower bounds power by independent comparison draws, even when the physical nuisances adapt to the past.

For m retained informative trials with f broad failures and realized threshold k', the two one-sided miss counts among broad passes must each be ≤m−f−k'. Sum the corresponding multinomial weights and average over the common threshold draw. For l retained nulls sum binomial weights for g failures. Keep only terms whose product in WNE1 passes. Average over the multinomial schedule of probabilities sp, s(1−p), 1−s with s=(16/25)²(9/10). The [integer calculation](checks/weighted.py) keeps only 20≤m≤70, 1≤l≤23 and f,g≤4. Omitting nonnegative terms is conservative. It verifies threshold rounding for all counts 0 through 130. The [receipt](experiments/weighted.txt) gives availability above 0.29228 and hence correct-report probability above 0.28728. The alternative p values are sensitivity checks, not evidence of optimality. A preliminary deterministic threshold at p=7/8 and side budget 0.0024 gave a lower certificate of 0.240528 rounded down before threshold randomization.

## OPEN · Interpretation

The 0.005 guarantee counts wrong reports over all runs. It is not the error probability conditional on a report. Availability above 0.29228 is only for the specified family. Arbitrary diagonal preparations still defeat uniform availability. The upper budget stays 260 two-rail attempts and 99450 elementary phase layers. The rule still relies on exogenous loss flags. Next test what can be certified when only the combined detector click or missing record is accessible.
