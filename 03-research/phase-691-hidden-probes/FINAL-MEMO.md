# CLOSED · Hidden probes and joint sequential risk

## Record check

[690-1](../phase-690-coherence-budget/FINAL-MEMO.md) permits hidden probes. [Search](bibliography/README.md). Grid, thresholds and vector chosen during design. At probe rate .10 the nominal vector failed contraction in the empty candidate row at p=.25. This rejects that certificate only. [Exact checker](checks/randomized.py) adapts 690. [Output](experiments/randomized.txt) reports exploratory integer ppm truncated toward zero before the exact corner count.

## HIP1 · CONDITIONAL · A predictable channel model

Keep [687](../phase-687-spectator-ready/FINAL-MEMO.md) with [688](../phase-688-delayed-tags/FINAL-MEMO.md) delayed comparison, N=33333 rounds. Before each fresh private coin, condition on the full past including controller occupancy and mode. Fix the two local diagonal channel multipliers of [CBP1](../phase-690-coherence-budget/FINAL-MEMO.md) for this round. They may depend on that past. They must apply identically to probe and logical test inputs through the relevant interaction, independently of current source path, erasures and masks. This requires trusted switching or physical isolation of the channel from the schedule. No implementation is presumed.

With probability 1/5 discard two successive source emissions and send one independent X-positive probe to a fresh fair random station as in CBP1. Count a flag only on a valid negative result. Do not retry. Each station has neutral validity at least .91. Reset mode to pilot without resetting occupancy. With probability 4/5 execute the ordinary round including any skip. Require the same two source transitions on discarded slots, no extra controller transition for the separate probe and no source feedback outside routing. Each branch costs at most three electrons. For pending halves the partial trace on discarded sites can change the conditional memory but the next noninternal pair still has a fresh uniform end by SPR3. No pending pair is counted as a new internal link.

Let p_i be the mean of the two ideal probe negative probabilities fixed before the coin, and F_i the flag. Then .182 p_i ≤ E(F_i | past) ≤ .2 p_i. Write K for total flags. Accept calibration at K≤4. Report Bell rejection only jointly with this acceptance and terminal capital ≥10^6. Retain all rounds regardless of flags.

## HIP2 · PROVED · Average drift control

The product of 3^(−F_i)/(1−(2/3) .182 p_i) has expectation at most one by conditioning successively. If the realized average p_i is at least 1/392, the denominator product is at most (1−(2/3) .182/392)^N by arithmetic-geometric mean. Hence the joint probability of accepting and such drift is below .003 by Markov and the exact check. Apply CBP1 to each potential linked slot.

For p≤1/4, the real product is at least 2(1−2p)²−1. For nonnegative product multiply by at least .98. For negative product use incoming visibility at most one and note 1−8p+8p²−.98(1−8p)=.02−.16p+8p²>0 by completing the square. Above 1/4 use −1. Thus max(−1,.98(1−8p)) always works. An average p≤1/392 gives average potential visibility ≥.96. This is over all slots, including pilots and probes. It cannot be substituted for a bound on selected tests.

## HIP3 · CONDITIONAL · Joint risk without conditioning on calibration success

Use toggle [.9200,.9201], b=3.17, inherited tag efficiency [.98,.9801], survival and logical efficiencies ≥.98, matched mask probability ≥.99 and incoming visibility ≥.98. Keep all independence and timing assumptions of SPR3 and DTC2. Local false rejection remains ≤10^−6 since probe rounds multiply capital by one and acceptance only restricts rejection.

For power propagate inverse square root capital times 4^(−K). In an ordinary row use the SPR3 transfer with match correction DTC2 and contrast max(.05,.344−1.176p) from HIP2. This lower contrast upper bounds each weighted row because wins have smaller inverse factor than losses. On probes the conditional weight is at most 1−.75×.91p assuming probe response independent of the two discarded transitions. Occupancy flips with probability S(1−T)+(1−S)T for the two toggle rates S,T. Both outcomes enter pilot columns. Combine rows with weights .8 and .2.

The checker verifies the positive vector inequality Mv≤.9989v for 384 corners. Each coordinate is separately affine in the three clocks, common tag success squared, survival, efficiency product, match and p on each side of .25. Equal endpoint efficiencies in code enumerate the endpoints of the products. The inequality therefore holds rowwise for every allowed predictable choice. Iterated conditioning gives expected weighted inverse capital at most span(v) .9989^N with span=max/min. On calibration pass and Bell miss the weight exceeds 4^(−4)/1000. The joint probability is below 10^−10. This is not a bound conditional on passing.

If p_i≤.0001 throughout, any five specified flags have joint probability ≤(.2×.0001)^5 by successive conditioning. Union over five-subsets bounds calibration failure by .0011. Thus joint success exceeds .9988999999 in that high-quality regime. Large drift may instead cause near-certain abort.

## HIP4 · NO-GO · Schedule leakage

If the instrument learns the coin before acting, implement identity on probes and complete dephasing on ordinary slots. Calibration always passes and linked XX vanishes. The two logical measurement distributions then admit a local model for the aligned dephased links by sampling their common computational label. Fresh private randomness at the controller alone cannot enforce channel equality.

## OPEN

Price partial schedule distinguishability and source timing with an actual electronic switch. The check certifies a mathematical design only. No priority or laboratory claim.
