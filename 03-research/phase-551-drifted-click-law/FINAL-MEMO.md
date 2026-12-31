# CLOSED · Drift in the actual angle record

## Record check

[550-1](../phase-550-balanced-router-drift/FINAL-MEMO.md) reopens with the DAQ record, which never projects onto a coherent superposition of different sectors. [Search limits](bibliography/README.md). Priority OPEN. Tolerances and reallocation selected after design.

## DCL1 · PROVED · Covariance survives dispersion

Take the ideal matched comparison of BRD1 and [PCM1](../phase-534-paired-circle-median/FINAL-MEMO.md). In slot s let A_s be the sum of the two fractional drifts. After removing nominal delays the extra multiplier is exp(i L A_s (k(u)−32.031)), L=2π·749999·15. Allow different slot parameters fixed before the type and order coins, identical across potential assignments within each slot. Keep the [RNG2](../phase-536-randomized-null-guard/FINAL-MEMO.md) source and additive clock assumptions, including conditional independence from the ideal detection time for the additive timing noise.

In the resolved q sector, fold the corrected time angle δt modulo 2π. Its integer Fourier coefficient of order m is the spectral overlap of a packet with its translate by mδ, by Fourier unitarity. Choose the sign convention giving the factor exp(imrθ). Only cells with j−j'=m overlap because the common width is below δ and centers are spaced by δ. The extra multiplier enters the overlap through its phase difference at these two energies, independent of r. Linearity extends the calculation from pure ladders to arbitrary density matrices. The folded law therefore translates by rθ exactly, by uniqueness of Fourier coefficients on the circle. Sector corrections, references and additive offsets preserve this property. Consequently the chronological difference still has the form (r₂−r₁)θ+W with W independent of the fresh assignment conditional on the past. Its law may change greatly. No universal invariant visibility follows.

## DCL2 · CONDITIONAL · Safety throughout the BRD1 box

For each module allow |a_i| ≤ 2·10⁻⁷. The additional absolute phase derivative in energy is at most L·4·10⁻⁷·1.001 < 29. Multiplication preserves endpoint zeros. By the product rule and Fourier isometry add 29 to the PCM2 time rms numerator. The [check](checks/click.py) keeps twice the squared timeout ratio plus 150 ppm below 0.000638. The MCW3 absolute time rms bound also has room: the signal alignment delay 30π·1499998+2+10⁶, even adding 2·10⁹, π·255·4096, π/w and 29, is below 3·10⁹. References are unchanged. BRD1 compares directly to drifted ideal cells with the same partition error, so the [SLR3](../phase-548-serial-label-routing/FINAL-MEMO.md) physical allowance remains below four ppm. This assumes unchanged filters, pivot trims and the same positive-path terminal model.

Apply [DAQ1](../phase-539-delayed-assignment/FINAL-MEMO.md) with the [phase 540 margin](../phase-540-charge-herald/FINAL-MEMO.md). Random reversal symmetrizes W on informative trials, and null trials use that same nuisance law. Rounding still costs at most h on the difference. The conditional side and broad comparisons thus retain their bounds. Probability of a wrong report over all runs stays at most 0.005, counting abstentions in the denominator. Assignment-dependent drift would invalidate the common W step.

## DCL3 · CONDITIONAL · Availability without exact balancing

For power require A₁=A₂=A within a pair. Approximate k by the secant over the occupied energy span. Its derivative is at most 1.001 and |k''|=1024/k³ < 0.032. The secant error is at most 0.032·0.063²/8 by subtracting the interpolating quadratic through the evaluation point and applying Rolle twice. The affine phase contributes a scalar and a common time shift, which cancels before rounding. Charge the shifted timeout as above. The remaining amplitude error per signal is at most L|A| times the secant error by the chord inequality. Two signals and the squared norm comparison cost four times this amount in event probability.

At |A| ≤ 1.5·10⁻¹¹ this costs less than 68 ppb even with all old allowances retained. More usefully, at |A| ≤ 3·10⁻⁸ it costs less than 135 ppm. Use this instead of the 150 ppm PCM2 bank term: that term counted three legacy matched bank errors of 25 ppm with probability factor two. SLR2 implements the pass count inside one phase module per signal and compares directly to ideal labels, with all its errors already charged in SLR3. No legacy bank is installed. Hence the same total bound holds. Apply RNG3 and DAQ2 under their linear ladder, clock, quota 80, admission ≥0.70 and total deletion ≤0.02 assumptions. Availability remains above 0.5370. This is a sufficient region. No independent per-slot power guarantee follows from safety alone.

## OPEN

The preassignment requirement concerns potential branches, not just temporal stability. Determine whether physically sharing the two modules across pass choices can enforce it without an unpriced assignment-dependent phase.
