# CLOSED · Deterministic recovery interval

## Record check

[441-1](../phase-441-predictable-detector/FINAL-MEMO.md) reopens with zero readiness immediately after a trigger. [Search](bibliography/). Priority OPEN. Initial worst-case 2777 live trials failed the count check at quotas 270,390. Reducing quotas to 265,385 gave isolated bound .128900. The probabilistic live count, quotas and period grid below were selected after those checks.

## BRS1 · PROVED · From raw coincidences to live stacks

Keep [ETR2](../phase-439-exchange-train/FINAL-MEMO.md) and the PDM raw experiment, but set R=30. Start live. A live registered distance one or three triggers exactly one blanked gate, which cannot retrigger. All other gates leave the controller ready for the next gate. Carry the state between public blocks. Only the reporting layer changes. In particular the two-particle scattering is independent of the reset. This is a synchronous coincidence-triggered holdoff, not continuous dead time after any individual click.

In the isolated law, even conditional on pure inputs and private commands, the raw trigger probability is at most

    r = 2/3 ≥ (2/7)(2+b−a)+e.

Indeed the ideal summed distance probability is (2/7)(2+(b−a)f) with overlap f in [0,1] including the common visibility factor. Gate deletion and gain losses cannot increase it. Skew and mislabelling cost at most e as in [PCT4](../phase-437-pure-contrasts/FINAL-MEMO.md). This uses no false triggers from missed pairs.

Use the PDM1 isolated live stacks. The first m=3200 live observations fit in a block of 5555 if their trigger sum is ≤5555−1−m, allowing an initial dead gate. These stack triggers are independent before stopping. The chance of failure is ≤exp(−2(5555−1−m−mr)²/m)<exp(−12). Indeed the centered Bernoulli log moment generating function has second derivative a tilted variance ≤1/4 and zero value and slope at zero, giving the exponent by exponential Markov optimization. Each of the first m live stacks' two distance counts (one stack per setting) meets quotas 310,450 except with probability ≤exp(−12) per count by PDM1. No conditioning on fitting is used. Compare with the infinite-stack estimator as before and charge twice the union bound for 27 events. With zero padding the isolated risk is at most .119781.

## BRS2 · PROVED · Backward comparison for deterministic memory

A worst-case raw edit can change arbitrarily many reports. For example a run of triggers passes alternating events, and replacing its first trigger by a blank switches the parity of subsequent passes. A uniform state contraction below one is unavailable.

Instead condition on pure preparations and commands. Process gates in reverse chronological order. At gate i first pinch it against the earlier gates, then immediately subtract the foreign diagonal occupancy there, as in ETR2. Both operations preserve the entire earlier marginal. Crucially the already processed suffix has its isolated product law and factors from the prefix on both sides of each step. This follows inductively from block factorization, since neither operation touches the suffix. Include local raw reporting in this product, leaving the deterministic holdoff for postprocessing.

Average final loss over that common suffix. For fixed earlier records, changing raw i alters at most one report at i. At subsequent gates couple by the identical suffix. The first nontrigger synchronizes both controllers and its useful reports are identical blanks. Thus a report difference at lag h≥1 requires h consecutive raw triggers in the suffix, probability ≤r^h. The expected number of changed useful reports is ≤1/(1−r)=3. This argument concerns the suffix in the comparison, without assuming independent clicks in the physical train.

By [LTR2](../phase-440-local-train-risk/FINAL-MEMO.md) the averaged loss oscillation at i is at most 12(x/310+y/450). Subtract its minimum over raw i for each earlier string. Since the earlier marginal is unchanged, multiply this oscillation by the step TV bound. Sum over both steps at each gate. This avoids a worst-case Lipschitz estimate for the complete controller.

## BRS3 · PROVED · Finite certificate

In ETR2 substitute W=91.5 and P−64 for P−47, since 31.5+30+1+.0001<64. Thus add at most

    12(x/310+y/450) · 49995 · (576+16/3)c

to the isolated bound. The [check](checks/) and [receipt](experiments/reset.txt) give upper bounds in millionths for isolated variance, bias and risk after R, then exchange surcharge and total risk after period. At P=630T the risk is ≤.124417 using 99990 electrons including dead slots. P=540T is inconclusive. This changes the gate duration and quotas relative to phase 441.

## OPEN

Can asynchronous single-port recovery be handled when one click suppresses only some future edges? The scalar live stack then need not have the common isolated mark law. No calibrated recovery time or experimental advantage is inferred.
