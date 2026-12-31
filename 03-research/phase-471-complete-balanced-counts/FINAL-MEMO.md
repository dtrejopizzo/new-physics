# CLOSED · Retaining both output bits

## Record check

[470-1](../phase-470-adaptive-monitor-limit/FINAL-MEMO.md) reopens for balanced zero and double counts. [Search](bibliography/). Priority OPEN. The normalized row comparison avoids dividing by a possibly tiny thermal occupation.

## BCT1 · PROVED · The missing mark

Keep the two AML1 lists, arbitrary adaptive complex early mode m, reference electron and separate terminal calibration. Let D be the early field-to-field contraction, h the emitted shape, f the thermal covariance, and c the untouched reference arm. Put t²=b|⟨m,h⟩|². The early field row is the sum of the writer coefficient and the incident field coordinate D*m with squared norm 1−t². Balanced mixing preserves total occupation of m and c. Conditional on the input c being occupied the writer is empty and the chance of an occupied m is ⟨D*m,fD*m⟩. Conditional on c empty the occupied writer adds t². These conditional arguments apply to double and zero clicks since their projectors commute with n_c even before the mixer. Thus the two signs have AML2's law, and conditional on a zero difference, a double rather than empty output has probability

    p = ⟨u,fu⟩,     u=D*m/√(1−t²).

For real m and real early controls this is exactly 1/2 by reality and thermal reflection. Complex m requires an estimate.

## BCT2 · PROVED · Adaptive transfer

Compare with an artificial experiment giving the identical signed score, but splitting zero by probability p₀=⟨m,fm⟩ independent of the pulse at a given mode. Such a split is private randomization in AML2. The affinity between the two Bernoulli splits is at least Re⟨u,m⟩ by applying Cauchy–Schwarz to f and I−f. For r=√(1−t²), the identity

    ‖ru−m‖² = (1−r)² + r ‖u−m‖²

and the early Volterra estimate of [FWI2](../phase-467-field-witness/FINAL-MEMO.md) give ‖u−m‖²≤b²/[2(1−b)³]. The full squared Hellinger distance (sum of squared root differences) is at most half this, since the split branch has mass (1−t²)/2. This estimate holds even if p₀ approaches zero or one.

Under any common adaptive policy, conditional affinities multiply as lower bounds, so after N fresh trials TV between actual and simulated transcripts is at most √(Nb²/[4(1−b)³]). It also holds after mixing over either list. Add that allowance twice to AML2's mixture TV. The [check](checks/) and [receipt](experiments/bits.txt) give N, one-sided allowance ceiling, TV ceiling and error floor in millionths. At 100000 trials worst failure for .04 accuracy is at least .076965. At 110000 it still exceeds .05. This excludes all adaptive policies of this balanced two-bit architecture.

## OPEN

The bound does not include a joint measurement of the same shot's terminal quantum registers. Test that larger accessible algebra directly, including pulses whose time location is unknown.
