# CLOSED · Physical inspection and the value of concentrating measurements
## Record check
[Screen](bibliography/). DERIVED. Reopen [1570](../phase-1570-statistical-score/FINAL-MEMO.md) using its bounded wordwise unbiased score restriction. Conditional laws below are for the ideal port before final losses. The time-sharing comparison, grids and thresholds are post-design. Distinguish double-inspection count, actual interactions and shot budget.

## PI1571A · PROVED · Distribution-optimal second moment
Let O be the set of odd pairs on the presented word and L an available label. Require wordwise unbiasedness at each label. With at most k double inspections the optimal conditional second moment is

    p_k(L)=min over |K|=k of Pr(K contained in O | L).

Indeed for each seed all inputs passing its checked pairs have a valid completion consistent with every query. Their squared score is one by 1570 B. Enlarging the checked set only decreases the pass probability. Conversely choose a minimizing set, test it exactly, and sample independent fair single bits elsewhere as in 1570 B. The squared score equals the pass indicator. With independent schedule randomization at a mean budget the minimum is the lower convex envelope of the points (k,p_k). These claims fix the conditional physical distribution, with no information from the word before choosing K.

For the ideal companion experiment let W be the true bath word and J the source word. Put p_i=t 1_{i∈J}+b 1_{i∈W}. For each possible companion word C=A or B, the pass probability is the product over K of p_i outside C and 1−p_i inside C. Average equally over C and with the [1553](../phase-1553-bath-pattern/FINAL-MEMO.md) weights over J. This uses the diagonal effect of local odd tests, so disk coherence drops out. At t=.1,b=.89 and conditional on a uniformly random split W, exact minima are

| k | pass probability | one optimal K (one-based) |
|---|---|---|
|0|1|empty|
|1|1/2|1|
|2|13/250|12|
|3|1089/40000|123|
|4|31481/8000000|1234|

At k=2 the worst choice gives 10049/40000. If W=13 is disclosed, checking 24 achieves 39/800. These conditional ideal cases do not assume perfect flagging in the physical comparison below. Even without W or the split label the uniform six-word optimum at k=2 remains 12 with value 11041/60000.

## PI1571B · PROVED · Opposite designs for two objectives
Consider the canonical exact-check and fair sampled-bit estimator from A, retaining the schedule K but discarding the individual bit-selection coins. For one quadrature x its ternary probabilities are (p±Hx)/2 and 1−p with H=t²/4, unit visibility and zero mismatch. This follows from the score mean and second moment. At x=0 the classical Fisher information is H²/p. For equally randomized orthogonal quadratures the matrix is half this scalar times identity at disk center.

For the uniform split law the p_k table is strictly convex, while all three interior reciprocal values lie strictly below the chord joining 1/p₀ and 1/p₄, by [exact checks](checks/). Thus at mean k=2 minimum second moment uses k=2 every time, while maximum center information **within this ternary schedule family** uses k=4 half the time and k=0 otherwise. Record which schedule was used. The information ratio is

    p₂(1+1/p₄)/2 = 104409253/15740500 > 6.63.

Averaging scores blindly loses this gain. This is not a universal Fisher optimum over refined records. Even the mean extraction query counts differ: 9 for k=2 versus 9.5 for the mixture. At equal mean nine queries a fraction 5/11 full and 6/11 minimal still yields a ratio p₂(6+5/p₄)/11 > 6. This last comparison uses the sufficient circuit counts of 1570, excluding amplification.

## PI1571C · CONDITIONAL · Finite noisy implementation
Keep [1569 C](../phase-1569-reversible-score/FINAL-MEMO.md) assumptions, including fair physical swaps, lifetime 500 gate durations, 10 percent whole outages and up to three disabled copies per live bank. Use the first k=2,3,4 pairs in the ladder and one minus-controlled sign exchange for each remaining pair. Undo swap parity. For any invalid pair the physical word is unchanged by its swap and the signed mean cancels. A valid word presents a uniformly randomized orientation. Through the checked section the 1569 false-double bound is max(1−s⁶+.0225,1−s^(2(4k−1))+.01), s=.998. Ignore unchecked pairs for the second moment. The code replaces 1−p_i by 1−(1−bad)p_i on checked companion sites and applies the original flag weights including false labels. A fixed subset suffices, without extra word disclosure.

Let d=4k−1+4−k and L be the sum of the unchecked gate indices from 4k through d. Survival of pointer and all relevant occupied controls costs at most the factor s raised to d+Σ_{i=1}^k(4i−1)+L in the lower bound for correct reporting. The checked exchanges contribute (.999375)^k. The unchecked gates act on the same two terminal rails. Their phase errors can add coherently, so their success factor is at least 1−(4−k)²/1600 and wrong-sign probability at most 1−s^L+(4−k)²/1600. Multiply the correct lower bound by the live bank efficiency and subtract this wrong bound. Apply [1565 C](../phase-1565-differential-loss/FINAL-MEMO.md) with this attenuation, the 1567 outage factor and 2k+1+4c thermal pointer loading bits. The 1566 informed passive floor grants all words, phases and no outages.

## PI1571D · NUMERICAL · Decision
At y=.15 and 14 copies per bank, k=3 certifies risk ≤.630062 against passive floor .668142. Full checking at only eight copies already certifies .377266 using 31 interactions instead of 40. These bounds do not establish dominance of actual risks. No k=2 row certifies separation. At y=.30 the partial rows are inconclusive while full checking succeeds.

As a separate stress test use the full ladder with ten copies only on a predetermined 50000 of 100000 supplied shots. The remaining shots are unused, not selected by outcomes. Keep the entire channel penalty, allow all 10000 outages to hit the measured half and use a .56 flag fraction cutoff there. At y=.15 the upper is .595383 versus .668142 even granting the comparator all shots. This is not the ideal Fisher mixture. Neither stress test establishes lower hardware cost than 1569 at fixed precision. Next test whether retained side records change the local optimum and seek a global budget frontier. Priority and all four gates OPEN.
