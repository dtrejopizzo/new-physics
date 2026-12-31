# CLOSED · Erasure is a third spectral outcome

## Record check

[567-1](../phase-567-streaming-clock-budget/FINAL-MEMO.md) reopens by distinguishing heralded erasure from a negative spectral result. [Search limits](bibliography/README.md). Rule and split fixed in [design](DESIGN.md). Counterexample packet selected later. Priority OPEN.

## HMA1 · CONDITIONAL · A monitored memory channel

Use the [SCB](../phase-567-streaming-clock-budget/FINAL-MEMO.md) instrument on surviving histories. Model the live memory by a code space C and orthogonal failure space F of equal dimension. In an interval of duration t take the two flagged Kraus maps on C to be √s I and √(1−s) J, with s=exp(−t/L) and J an isometry into F. Their squared effects sum to identity including on entangled inputs. One realization within this open-system model uses an initially empty sink and jump operator J/√L extended by zero on F. The no-jump equation on C is dψ/dt=−ψ/(2L) in the ideal control frame; integrating its lost probability gives the stated erasure branch. Monitor the sink perfectly and stop that attempt on a jump. This requires additional flag resources outside the four working qubits.

Products of no-jump factors multiply each ideal transcript amplitude by the square root of its survival probability, even for predictable transcript-dependent interval lengths. Pad schedules or retain a uniform duration bound. The SCB2 cap below 10¹² and L≥2·10¹² imply survival ≥exp(−1/2)>0.60. This is a sufficient lifetime for detected faults, not a relaxation of the unheralded fault requirement. The earlier 10¹⁹ guarantee concerned a different noise channel.

More generally let F₀ be the completed spectral alarm effect before heralded erasure, including the finite clock and terminal tolerances but excluding the additive technical allowance. Require 0.60 F₀ ≤ F_obs ≤ F₀ in operator order before an absolute discrepancy of at most 3·10⁻⁷. These inequalities follow by summing positive transcript effects times survival weights in [0.60,1]. They also permit selective deletion after a completed measurement within that floor. They need not follow from an average survival probability or from an arbitrary state-dependent no-jump filter.

## HMA2 · CONDITIONAL · A fixed-sample test

Keep [CSW2](../phase-560-calibrated-sector-witness/FINAL-MEMO.md) preparation, pilot, support and independence assumptions as modified by SSA3 and SCB. Use exactly 40000 spectral attempts, 10000 pilots and 50000 direct attempts. Record clean, alarm or heralded erasure on each spectral attempt. An ordinary missing terminal click on a completed attempt is an alarm. Only a verified memory erasure gives no alarm. Do not replace attempts or divide by survivors. Require at most one spectral alarm, at most one pilot flag and at least 3650 direct clicks. Failure to pass gives no certificate.

Let e be the outside mass for the enlarged first-label projection. If e≥0.00032, each observed alarm has conditional probability at least q=0.60·0.988·0.00032−3·10⁻⁷ by HMA1 and SCB1. Coupling with successive uniform draws bounds the chance of at most one alarm by the lower binomial tail, at most exp(−nq)(1+nq/(1−q)) for n=40000. The [receipt](experiments/herald.txt) gives below 0.004398. If the pilot population rate exceeds 0.0008 use CSW2's pilot bound below 0.005 instead. Otherwise under the compressed null the direct mean is at most (0.243+0.0179)²+0.0008 by coherent leakage, since 0.0179²>0.00032. The direct upper tail is below 0.002895 by CSW3. These cases bound the same intersection by maximum. False certification is below 0.005.

On the benchmark alternative the upper effect bound retains the clean spectral alarm ceiling of SCB2 below 5·10⁻⁷. With the same pilot quality the two audit failure probabilities sum to at most 0.0004. The direct mean is at least 0.077328 and its lower tail below 0.002345. The miss probability is therefore below 0.002745. The [check](checks/herald.py) uses positive exponential partial sums. No empirical detection efficiencies were measured.

## HMA3 · NO-GO · Even 90 percent average survival can fail

Replace the selective floor by average survival alone. Use independent copies of a mixture with weight 0.9 on the single q=0 cosine cell of SCW2 and weight 0.1 on the normalized rectangular energy amplitude on [0.001,0.011]. The latter is wholly outside the first-label projection. The compressed state has coherence number one. On spectral trials let a hidden energy-controlled sink erase precisely the outside component before probing, leaving the other component unchanged. Its two projectors form a legitimate flagged instrument. Average survival is 0.9. The in-band cell alone has the same clean spectral bound as the SCB packet since its envelope derivative norm is π/w and its support is nominal. Use ideal pilots.

For the outside packet with width W=0.01 the unit-transfer time density is bounded by 2/(πWt²) by integrating the exponential. The probability beyond half-window H=π·4096 is at most 4/(πWH). On this band k−32≤0.011, so after a constant phase the direct multiplier differs from unity by at most 0.023 by the chord inequality and |1−A|≤r². The event cost is at most twice that norm error. The direct in-window probability therefore exceeds 0.90 for this component, hence 0.09 for the mixture. The chance of missing the direct threshold is below 0.0001. The probability of two spectral alarms is bounded above for the event of two or more by the pair union bound below 0.0003. Thus false certification exceeds 0.9996 in this relaxed model. The attack does not require foreknowledge of the arm at preparation.

## OPEN

Determine whether a physical leakage monitor can guarantee the alarm-effect inequality in the presence of state-dependent decay and undetected faults. The witness remains conditional on the pilot model and on the source and clock assumptions.
