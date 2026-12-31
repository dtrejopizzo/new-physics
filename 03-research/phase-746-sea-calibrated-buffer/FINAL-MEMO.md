# CLOSED · The stationary filled sea supplies the calibration contrast

## Record check

[745-1](../phase-745-buffer-calibration/FINAL-MEMO.md) required an independently prepared positive-energy phase reference. Here the source is disabled during calibration, with the same filled negative-frequency line. The write and release controls now pass through known actuator poles. [Search limits](bibliography/README.md), [certificate](checks/sea.py), [receipt](experiments/sea.txt). The taper, bandwidth and numerical margins are post-exploration choices. No laboratory or priority claim.

## SCB1 · PROVED · Finite actuator implementation in the port model

Keep [CMB1](../phase-744-coherent-mode-buffer/FINAL-MEMO.md) and BCA1 except for the following changes. Use edge length δ=3/4000 and the smooth rise 3u²−2u³ on the rescaled edge u in [0,1], reflected at the other end. The taper h has ∫(1−h)=δ, derivative bounded by 3/(2δ) and piecewise second derivative bounded by 6/δ². Both h and its derivative vanish at the outer endpoints. The two terminal pulse-2 actuators remain unchanged.

For each buffer coupling b (complex write vector or scalar release) require an actual first-order response τ b'=a−b with known τ in (0,.001] aperture units. Use the predetermined command a=b+τ b' for the desired profile. The zero initial condition and uniqueness implement it exactly. Both command and response join continuously to zero. On both couplings the command magnitude is below 40 and its slew below 180000 in the dimensionless variables. This prices a pole, not a strict Fourier cutoff.

Here are the bounds for reproducing the check. With the notation of [739](../phase-739-trine-synthesis/FINAL-MEMO.md), the two complex columns as a vector have norm below 2.27 and first and second derivatives below 20 and 200. Indeed the real envelopes are individually bounded by 1.6 and their derivatives by 6. The unnormalized spectral integrals have second derivatives bounded by 18 and 100 by integration over the two spectral supports after carrier removal. The orthonormalization gives individual second derivatives below 36 before the carrier and 136 after multiplying by exp(5ix). The write vector W thus has first and second derivative bounds wp and wpp as in the check. For the physical coupling K, differentiate K'=F⁻¹W'−KK†K/2 using ||F⁻¹||<4.1 and ||K||<10. This gives

    ||K'|| ≤ 4.1 wp+500,
    ||K''|| ≤ 4.1(wpp+50 wp)+150 sup||K'||.

For release let b=j₀/d₀ with j₀=√κ h w and d₀²=q−∫₀ᵗ j₀², so d₀>.079 and b<13. Then b'=j₀'/d₀+b³/2 and b''=j₀''/d₀+(j₀'/d₀)b²/2+3b²b'/2. Apply the [736](../phase-736-fixed-detuning-band/FINAL-MEMO.md) bounds for w. These piecewise bounds imply global Lipschitz commands since each join is continuous. A unitary change of write basis preserves the vector bounds. The pole times scale with aperture duration T, amplitudes with T^{-1/2}, and slew with T^{-3/2}. At the slowest admitted pole the angular 3 dB frequency is 1000/T. This is sufficient, with no claim of necessity.

## SCB2 · PROVED · A phase reference without an injected calibration electron

Keep the [745](../phase-745-buffer-calibration/FINAL-MEMO.md) four equally weighted signed settings, unknown stationary memory contraction and common affine readout. Let g denote the signed population transfer of BCA1. The new emission factor q₀ is bounded below by .94²(.10497−2δ)²/.10497>.09. Let P and D be the tapered half trace and imaginary matrix entry with injection, and P_b,D_b their values with injection disabled. Using the two source states in separate blocks gives

    E H_n = A D(y),    E H_r = A D_b,    A=η q₀ g.

The excess orbital overlaps in the unrotated memory frame are real because the carrier is shared. Thus D(y)=D_b+s y for all disk inputs. There is no constant imaginary contribution from the diagonal excess mixture. Real coherence can change the trace but does not enter either mean.

Explicit bounds follow from [CMB2](../phase-744-coherent-mode-buffer/FINAL-MEMO.md), whose taper estimates used only the deficit integral and 0≤h≤1. Put e=1.6δ and E=2e+e². Write B_R=1.6²δ(1+10/6) and B_I=3.2δ for the real and imaginary sea errors. At x=0 and the exact [AIF2](../phase-741-adaptive-information/FINAL-MEMO.md) center y=−t,

    P≤.408+E+B_R,    P_b≤.137+B_R,
    D_b>.0238−B_I=.0214,    .2486−E<s<.252,
    |D(−t)|≤B_I+.096 E.

The untapered sea trace bound subtracts (f²+g₁²+v²)/4 from the full half trace in MPR2 notation, where g₁ is the off-diagonal orbital coefficient. The untapered imaginary sea entry is im in the code. Its nonzero value is essential. An empty background gives D_b=0 and no scale information in this reference statistic. The calibration relies on a known sea and internally phase-controlled waveforms. It removes the prepared +i reference only.

## SCB3 · PROVED · Paid local information separation

Take n=86000 signal shots and r=8000 sea-only shots. Keep the [BCA2](../phase-745-buffer-calibration/FINAL-MEMO.md) eight blocks, seven changes and 2076820 time units including the reset assumption. Only 86000 excess electrons are injected. The steady sea and memory settings must be unchanged when injection stops. In particular no unpriced measurement of g is supplied.

Freeze ρ=D(−t)/D_b at the design point. Its absolute value is below .123. The statistic H_n−ρH_r has mean zero there, and derivative A s in every unit-y tangent including arbitrary nuisance changes in x, intercept, gain and storage matrix. The score covariance argument therefore gives

    I_eff/η ≥ (q₀ g s)² / (m/n+ρ² m_b/r),

where m=[q₀(.408+E+B_R)+1/900]/2 and m_b=[q₀(.137+B_R)+1/900]/2. These variance bounds use the binary second-moment inequality of BCA1 and do not discard coincidence dependence. For g≥.90 the right side exceeds 1680 by monotonicity in q₀ and the rational check. The [TVR3](../phase-743-temporal-routing/FINAL-MEMO.md) upper of 1579η remains valid even if its instantaneous receiver takes sea-only trials: the reference argument in BCA2 needs only an input fixed along the tangent, the load bound and the joint determinant inequality, also valid with zero excess block.

## SCB4 · PROVED · A finite error guarantee

Assume g≥.90. Estimate A by projecting H_r/D_b onto [.81q₀,∞). Return (H_n/Â−D_b)/s clipped to [−1,1]. This uses the design constants but neither the actual gain nor the storage matrix. At x=0 throughout |y+t|≤R the squared error in expectation is bounded by

    [m/n+(.123+.252R/.0214)² m_b/r] / (.81q₀ s)²,

where for the precise receipt .123 is replaced by the smaller rational (B_I+.096E)/(.0238−B_I). Indeed the projected scale has squared error at most m_b/(r D_b²), and the centered signal noise has zero cross term conditional on the independent reference. The trace P is independent of y. Applying the decreasing-in-q₀ bound yields less than .000735 at the center, .000851 for R=.01 and .002059 for R=.05. This does not establish a minimax risk ordering.

## Limits and next dependency

The inherited interval inputs use [738](../phase-738-matched-plane-risk/FINAL-MEMO.md) padding, all later threshold tests use fractions. The calibrated waveform and the filled background fix D_b and s. If the actuator poles, internal relative phase or sea change without independent constraints, these constants need not be known. The pilot identifies only the product A D_b. Next study identification under uncertain write transfer, including whether the full paired sea record can separate phase error from signal. No temperature, finite reset or experimental robustness claim is included.
