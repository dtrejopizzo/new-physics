# CLOSED · A record-dependent certificate and its selection limit

## Record check

[JTT1–3](../phase-150-joint-transfer-test/FINAL-MEMO.md), [prior art](bibliography/), [rational bounds](checks/). Route 150-1 reopens with no lower promise on transfer. Priority OPEN.

## OTC1 · PROVED · Transfer certificate

Use JTT1 exactly, including independent source pairs, concealed current decisions and trusted incoming charge measurements. Write n=50000, p=0.08, q=2p/3, w≥0.98. Use the same K counting randomized negative pilots across all pairs, not a percentage of eligible pilots. Predeclare pass A={K≤40} and use the JTT3 projected estimate on A. No observations are asserted here.

For random realized mean transfer c and any threshold t, the chance of A together with c≤t is at most

    exp(40 log 2 − n q ·0.98·(1−t)/4).

Indeed the JTT2 process with base 1/2 has expectation at most one and the sum of conditional click probabilities is nqw(1−c)/2. The bound is below 0.008 for t=0.95 and below 10^(−10) for t=0.92. These are joint error guarantees over repeated experiments, not posterior probabilities.

## OTC2 · PROVED · Loss charged on issued estimates

Use V_i, L_i, h, D, W, B, G as in JTT3. For proof only stop including martingale increments V_i+D²h L_i−D²h just before the first trial that would take Σ(1−C_i) beyond 0.08n. This decision is predictable since the channel is chosen from history. The increments are mean zero and unchanged on c≥0.92. The squared norm expectation of their stopped sum divided by n² is bounded by

    [24/(1−p)+0.16/(q·0.98)]/n < 0.0242²

by the disjoint-score calculation. On A the normalization G≥1−80/(nq·0.98)>0.938. The success-weighted root error from replacing w by W is at most (1−0.938)√(0.02/(0.98 n))<0.00005. The B² root error remains below 0.0016. Thus for every allowed adaptive strategy,

    E[1_A ||estimate−h||²] < (0.02585/(0.938·0.99⁴))² + 4·10^(−10) < 0.00078.

The factor four charges the entire exceptional low-transfer passing event by disk diameter squared. Abstention carries zero loss in this display, so this is not a minimax victory over a receiver required to answer every trial.

## OTC3 · PROVED · A simultaneous confidence statement

For any unit projection of the stopped increments their absolute value is below 40 since only one score fires. The sum of conditional variances is bounded by n times v=12/(1−p)+0.16/(q·0.98), using uniform data axes. For a centered bounded increment U and 0<λ<3/40, expanding the exponential, using j!≥2·3^(j−2) for j≥2 and 1+x≤exp x, bounds its conditional exponential moment by exp(λ² E_i U²/[2(1−40λ/3)]). Iteration and λ=t/(v+40t/3) give probability at most exp(−nt²/[2(v+40t/3)]) for a projected average ≥t. At t=0.064 this is below 1/400.

Take twelve equally spaced directions. The nearest has cosine at least cos(π/12)>0.965, so the stopped norm exceeds 0.064/0.965 with probability below 0.03. On A the w correction is deterministically below 0.0013 by clipping, and the B² error exceeds 0.016 with probability below 0.01 by its second moment. Thus

    Pr[A and (c≤0.95 or ||estimate−h||≥0.094)] < 0.048.

Indeed on c>0.95 the stop never triggers, and the radius follows by adding the three errors and dividing by 0.938·0.99⁴. Outputting the entire parameter space on abstention gives an unconditional confidence procedure.

## OTC4 · NO-GO · Conditioning on issuance

Take ideal transmission and h=0. Expose the past to the controller as allowed in JTT1. Use identity for 500 trials. Continue identity if every one was a data trial on the first axis with Z=+1. Otherwise flip a fixed rail phase by π for all remaining trials, making C=−1 on those trials. This channel is inside the permutation wrapper. The exceptional history has probability (0.92/24)^500>exp(−2000) by PRI2. On that history K stays zero, B=W=G=1, and the first coordinate of the average already has contribution above 0.13. With probability at least half the remaining contribution is nonnegative by symmetry, so even after disk projection the norm exceeds 0.13. On all other histories the remaining count alone passes with probability below exp(−2300) by the JTT2 process with base 1/20 and 49500 trials of click probability q. Hence conditional on pass the chance of error above 0.13 exceeds 0.49. This refutes a uniform conditional interpretation of OTC3.

## Next decision

Seek a risk comparison charging abstentions or requiring a minimum issuance probability. An observed certificate does not supply that probability.
