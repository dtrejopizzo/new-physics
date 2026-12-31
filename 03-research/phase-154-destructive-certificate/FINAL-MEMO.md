# CLOSED · One sign product, two reporting rules

## Record check

[Source protocol](../phase-153-source-tags/FINAL-MEMO.md), [selection argument](../phase-151-observed-transfer/FINAL-MEMO.md), [matched service](../phase-152-priced-abstention/FINAL-MEMO.md), [GS comparison](bibliography/), [exact bounds](checks/). Route 153-1 reopens under a finite budget. Priority OPEN.

## DSC1 · PROVED · Effective-gain test in the STG model

Take n=50000 ordered pairs. Each slot pair uses either both unknown sources or both known occupancy strings of STG1. Choose pilots privately with probability p=0.08, so 4000 pilot pairs in expectation, counting two preparations and eight final mode counts per pair regardless of assignment. No charge flags or intermediate measurements. Assume trusted source switching, independent current channels conditional on past choices of channel parameters, fresh common phase twirls, and λ_B≥0.99 throughout. Set η_i=D_A D_B C_i as in STG1 and let e be its realized mean. Channels may react to the past, never to current private choices. The fixed input overlap h is unchanged across data trials.

On pilots count a negative event with probability (1−ST)/2 (a fair coin on zero), and otherwise count none. Write I_i for the indicator and K for its sum. Conditional event probabilities sum to np(1−e)/2. Pass for K≤106. By the [JTT2 exponential process](../phase-150-joint-transfer-test/FINAL-MEMO.md), for b<1 the probability of passing together with e≤t is bounded by

    exp(−(1−b)np(1−t)/2 −106 log b).

At t=0.5 and b=1/2 this is below exp(−426), covering every measure-and-prepare channel. At t=0.92 and b=2/3 it is below 1/25000. At t=0.90 and b=1/2 it is below 10^(−10). These are tests of the effective gain. The threshold does not establish a 0.96 operating floor. If e≥0.96 almost surely, nonpass probability is below 1/40 using b=4/3, K≥107 and log(4/3)≥2/7.

## DSC2 · PROVED · Loss of issued answers

Use the destructive exchange sign Z with uniformly selected coordinate j. On data set V_i=12 Z e_j/(1−p), otherwise zero. Put L_i=2 I_i/p. Predictable means are η_i h and 1−η_i. Therefore V_i+h L_i−h is a martingale difference. Its conditional second moment is bounded by 24/(1−p)+2(1−η_i)/p by disjoint support and the STG3 sign-square bound.

On pass project average V_i divided by G=1−2K/(np) onto the disk. For analysis stop before the cumulative predictable deficit would exceed 0.10n as in OTC2. On e≥0.90 stopping never occurs. Since G≥0.947 on pass, the squared error weighted by issuance has expectation at most

    [24/(1−p)+0.20/p]/(n·0.947²)+4·10^(−10) < 0.00064.

This bound needs no lower gain promise. It charges zero loss on abstention.

## DSC3 · CONDITIONAL · Matched comparison

Assume e≥0.96 almost surely for every target. For example λ_A,λ_B≥0.99 and perfect storage give η_i≥0.99⁴>0.96. The floor is on the combined transmission and storage, so simultaneous losses near this endpoint leave little margin for memory imperfections. Both receivers must answer with probability at least 0.975 for each target. DSC1–2 bound quantum conditional squared risk by 0.00064/0.975. The classical lower bound is 0.975·0.00087 by PAB1. This guarantees over 22 percent relative reduction in worst conditional risk. With a common abstention charge of 0.002 the quantum loss is below 0.00069 and the classical floor is 0.00087 by PAB3.

For the classical lower bounds restrict to the fixed ideal input submodel of FMG1. The extra option of replacing an entire pair by known, target-independent strings does not increase its Fisher ceiling: such a slot has zero conditional target score. Grant the classical receiver arbitrary adaptive choices of these replacements or all data. Neither side may substitute a single known phase reference for just one unknown member. General target-dependent preparation controls would require a different benchmark. The comparison concerns access to incident states before storage. It does not assume that a classical memory itself has high transfer.

## DSC4 · CONDITIONAL · Always answer

Keep the same physical run and the same certificate threshold 106. For the always-answer task issue the normalized projected estimate even without certification through K=140, and report the disk center above 140. Under the same operating floor the event K≥141 has probability below 10^(−7) by b=8/5, log(8/5)≥6/13 and predictable count sum at most 80. No stopping is needed. On the normalized branch G≥0.93. The unconditional worst squared risk is below

    [24/(1−p)+0.08/p]/(n·0.93²)+10^(−7) < 0.00063.

This is more than 27 percent below the FMG1 classical lower bound over 100000 source slots. The always-answer and selective losses are separate predeclared objectives. Neither is an observed success rate.

## Boundary

The UFD2 positive-band construction supplies an ideal matched capture example. No experimental timing, leakage or preparation-error validation is implied. Next quantify how much hidden source mismatch can fake the transfer score.
