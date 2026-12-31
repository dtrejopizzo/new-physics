# CLOSED · A resource-sensitive reversal

## Record check

[378-1](../phase-378-source-phase/FINAL-MEMO.md) reopens by removing the per-data-shot cap. [Search](bibliography/). Priority OPEN. Compare the actual SPF3 estimator (unclipped final report, clipped gain) with a constructive alternative. [Exact checks](checks/). This is not a lower bound on every weak strategy.

## PLR1 · PROVED · A concentrated real source

Keep the independent trials, precommitted SWC1 response envelopes, input disk, peak and slew caps, phase freedom, 100000 total slots and 2000 known pilots. The resource pooled across the remaining slots is the sum of per-arm memory release probabilities, at most 98000·.01=980. Randomly assign 612 unknown inputs per axis with release .8, costing 979.2. The rest are idle and ignored. The pilot cost remains 2000·.8 per arm. Use uniform random permutation of all slots unknown to the nuisance sequence. Idle slots must be available for random placement of trials. Response bounds apply to the potential detector behavior at every slot, as in SWC1.

Emit and count the same real normalized cosine-power envelope of CME1 without the carrier on each rail. Its dimensionless amplitude is below 3 and derivative below 24π by differentiation, so the CME4 coupling caps hold even with denominator .21. No extra bath port is measured. The response assumption concerns the same downstream detector after ideal mode selection with .955 capture. This comparison permits changing the selected modes and assumes the stated response envelope for each design.

For balanced rotations, independent baths enter equally into each output and the signed contrast after a private swap has mean g_i λ θ_j with λ=.8. The second moment is at most 1/4 since the signed half-difference takes only three values. This needs no detector independence within an exposure. The pilot contrast before detector gain is now .8 by capture of the emitted mode. Use SPF3 shrinkage with the raw difference divided by .8. Its clipped gain estimate has L² error relative to the population mean below .023 by the SPF3 calculation. The deterministic gain population variance is at most ḡ(.955−ḡ)≤.90·.055 since g_i²≤.955 g_i. Thus a random axis group mean differs from the population mean by less than .0091 in L² by sampling without replacement.

Report the signed group averages divided by λ times the clipped gain. As in SWC3 the total squared risk is bounded above by

    1/[2·612·(.90·.8)²]+.35²[(.023+.0091)/.90]² < .0018.

## PLR2 · NO-GO · Strict reversal for the stated weak estimator

Take the SPF3 receiver at θ=0 with identical sharp seas, independent bit thinning of efficiency .90 and zero dark probability. The two outgoing states are identical independent gauge-invariant Gaussian states, hence invariant under channel rotation (the covariance is scalar in channel space). Their thinned h counts are independent Bernoulli of common probability q≥.90·.0025 by the signal diagonal and bath positivity. Also q<1/2 by CME2. This thinning is realizable after .955 capture. Each signed contrast has variance q(1−q)/2, independently across the data slots conditional on allocation and pilot observations. The gain divisor never exceeds .955. The true total risk of that estimator on this instance is at least

    (.90·.0025)(1−.90·.0025)/[49000(.955·.005)²] > .002.

Thus the concentrated signal-only procedure has smaller worst-case risk than the particular assisted procedure even at a common total release allowance. The ideal hybrid lower bound from SPF2 cannot be carried over. The concentrated design is itself available to a larger receiver class, so this cannot order two optimized classes in reverse.

## PLR3 · PROVED · Integrated coupling is a different budget

From CME1 the dimensionless integral of |κ|² on one release is −log(1−λ) by differentiation of log R². The weak data schedule uses at most 98000/99 by integrating 1/(1−x) on [0,.01]. The concentrated data schedule uses 1224 log 5 > 1224·1.5. Pilot contributions agree. Thus PLR2 spends more integrated source coupling despite matching total release. No electrical work comparison follows without a drive model.

## OPEN

Test a matched integrated-coupling constraint, and separate the optimized value of assistance from the performance of one estimator. The hardware price of preparing and resetting the unknown states remains open.
