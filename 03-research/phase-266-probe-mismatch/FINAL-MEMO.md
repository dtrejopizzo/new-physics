# CLOSED · When calibration ambiguity survives unlimited sampling

## Record check

[265-1](../phase-265-calibrated-tails/FINAL-MEMO.md) reopens under setting-specific errors. Use [CAT1–2](../phase-264-calibration-test/FINAL-MEMO.md), [SWT1](../phase-261-swap-transfer/FINAL-MEMO.md) and [NFR2](../phase-263-noisy-frame/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## Model

Retain heralds and only the three binary summaries before DCT2 randomization. Discard the transfer axis and input sign after forming their score. Ideal conditional positive probabilities are ((1+S)/2,J,(1−R)/2). On each hypothesis independently allow each probability to move by at most ρ within [0,1], fixed across independent trials. Any such change is obtainable by flipping a fraction of one outcome class. This is a bound on probability bias, not on the conditional flip rate. Heralds are trusted. The alternative is CAT2. The null is CAT1 with unknown link and visibility. Different admissible calibrations can explain the same record. A common known readout channel would be a different question.

## PMX1 · CONDITIONAL · Finite budget

At ρ=.00035 the unchanged DCT2 test has size ≤.043453 and miss probability ≤.046368 at 100000 attempts. Indeed the randomized signs contract each probability shift, so add Nρ to each adverse count mean in DCT2 and leave the herald tail unchanged. Apply DCT1 and the same outward recurrence. See the [receipt](experiments/mismatch.txt). This sufficient radius is not a threshold for optimal finite tests.

## PMX2 · PROVED · Infinite-data obstruction

Use S,J,R for the ideal late point. The infimum ρ allowing identical full retained laws lies in [.00490,.00492]. Indeed heralds require m=.51, and intervals intersect exactly when the ideal probabilities differ by at most 2ρ coordinatewise. Thus early transfer must reach S−4ρ, central overlap at least J−2ρ and link correlation at most r=R+4ρ (r denotes normalized correlation here).

At .00490 relax to unit visibility since positive transfer increases and Bell overlap above 1/4 increases upon removing depolarization. Twirl and choose nonnegative Bell slope by CAT1, then increase correlation to r. These operations preserve or increase transfer and cannot lower overlap. By SWT1 the Pauli errors a,b,c now obey

    (1+r)y+2rc ≤ B=1+r−2(J−2ρ),   y=a+b, x=b+c.

Apply the NFR2 tangent with H entries (2.706,3.2142,−.86855) in diagonal-first order and expansion point y₀=.15073, b₀=.11577, x₀=b₀+(B−(1+r)y₀)/(2r). The [rational check](checks/mismatch.py) bounds the resulting support strictly below S−4ρ, excluding overlap.

At .00492 take transmissions m(1±√(1−r²)), both admissible, visibility one, and the above expansion point recomputed at this radius as the actual Pauli parameters. The cost saturates B, hence the Bell probability is J−2ρ. SWT1 attains

    √[x(1−x)+y(1−y)+2√(x(1−x)y(1−y)−(b−xy)²)] > S−4ρ.

Mix with a code reversing both outer signs, preserving the central channel, to attain exactly S−4ρ. The bypass difference is 4ρ in correlation. Moving every probability on both sides to its midpoint now gives identical records at every sample size, even with adaptive group selection based on past summaries. Consequently the sum of the two worst errors is at least one. This does not cover richer axis-resolved data.

The check brackets late transfer by rounding each inner and outer square root down and up at mesh 10⁻¹². Decimal parameters are rational. The initial check omitted the herald constant m and stopped before the feasibility test. The registered version sets it explicitly.

## OPEN

Can retaining the transfer axis or changing the probe ensemble remove this collision without assuming a trusted mismatch bound?
