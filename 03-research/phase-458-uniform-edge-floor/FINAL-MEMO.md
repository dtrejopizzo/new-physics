# CLOSED · A uniform one-sided law and a resonant obstruction

## Record check

[457-1](../phase-457-modular-scattering/FINAL-MEMO.md) reopens for an explicit finite remainder matching ESC2. [Search](bibliography/). Priority OPEN. The polynomial fixture was selected after the analytic bound.

## UEF1 · PROVED · Finite carrier floor

Use the unmodulated [ESC](../phase-454-edge-scattering/FINAL-MEMO.md) triangular kernel K=1_{s<t} k(t,s) from a compact Lipschitz B, bounded internal generator and contractive propagator. Assume B vanishes at the two endpoints. Let a(t)=k(t,t), X=‖a′‖₂/(2π), Y=2π√C(a). Put

    r_t(t)=∂_t k(t,s) evaluated at s=t from the triangle,
    r_s(t)=∂_s k(t,s) evaluated at s=t from the triangle,
    Q=1_{s<t} ∂_s ∂_t k(t,s),
    L=max(‖r_t‖₂,‖r_s‖₂),    M=‖Q‖₂.

Use the one-sided formulas from the propagator at Lebesgue points. For every carrier ν>0 both crossing costs H₀ and P₀ obey

    ν² min(H₀,P₀) ≥ [C(a)−E/ν]_+,
    E=[2X²+(2/π)(XL+YM)]/(4π²).

In particular this lower-bounds the total hole expectation and applies with the [TSP](../phase-456-transfer-spectrum/FINAL-MEMO.md) coefficient floor in place of C in the positive part, retaining the original E or any upper bound on it.

Proof. For H₀ use the ESC2 identity with e<0<f, x=e−ν, y=f−ν, h=f−e. Restrict to 0<h≤ν/2. On this wedge the integrand of 4π²ν²H₀ is

    (ν/x)² |â(−h)+R̂(x,y)|²,    R=1_{s<t}∂_t k.

The pure diagonal part falls short of Y² by at most 2X²/ν. Indeed outside the wedge the missing factor is 1≤2h/ν. Inside it, 1−(ν/x)²≤2h/ν. Integrate using the section length h and Plancherel. For the adverse cross term use ∂_s R=Q−r_t(t)δ(t−s), with no exterior term since B vanishes there. Thus |R̂|≤(|Q̂|+|r̂_t(−h)|)/(πν) because |y|≥ν/2. Cauchy–Schwarz bounds the integral of |â||Q̂| by YM and that of |â||r̂_t| by XL, putting the whole section length h on â. Drop the nonnegative square of the regular remainder. Division by 4π² gives the result. For P₀ reverse the quadrant, now applying the input derivative first and the output derivative second. The section length is unchanged and reality of a gives the same Y.

## UEF2 · PROVED · Bounds in control parameters

If the envelope norm, derivative norm and generator norm are bounded by b,l,g respectively on length D, set j=l+gb. For internal equation x′=Gx+By the two differentiated factors in Q are B′*+B*G and B′−GB on opposite sides of Φ. Hence

    M≤Dj²/√2,   L≤√D bj,   X≤√D bl/π,   Y²≤X√D b².

The last bound follows by Fourier Cauchy–Schwarz. Only a first derivative of B enters. Thus E is uniformly bounded at fixed b,l,g,D even for varying waveforms and finite register ranks. The slew here is in the specified rotating frame. Laboratory modulation must be priced separately.

For the unit contact B=max(1−t²,0), G=−B²/2, ESC4 gives C=2/(9π⁴). The [check](checks/) uses X≤1, Y≤2, L≤4, M≤9. The [receipt](experiments/floor.txt) lists E rounded up in millionths, then carrier and lower bounds on each crossing in units 10⁻¹⁵. At ν=200 both exceed 6.18×10⁻⁹. This tests normalization in a scalar model, not the operating carrier of the qutrit device.

## UEF3 · NO-GO · Bounded first slew does not give uniform two-sided convergence

Take any fixed nonzero ESC envelope. For each ν replace B(t) by exp(−iα sin(2πνt)/ν)B(t), α a fixed nonzero real. This leaves a, internal drift, all transfer amplitudes and even the full memory-to-memory matrix unchanged. The envelope derivative norm is at most l+2π|α|b. After applying the usual carrier, the field kernel is D_ν K_ν D_ν* where D_ν multiplies by exp(iα sin(2πνt)/ν) and K_ν=M_ν K M_ν*. Then

    lim ν² H₀ = C(a) + (α²/4) ‖FK‖²_HS.

Indeed expand D_ν=I+α(M_ν−M_{−ν})/(2ν)+O(ν⁻²) in operator norm, with the remainder bounded by α²/(2ν²) by the exponential integral remainder. In the scaled crossing the input-side corrections vanish since ‖FK_ν‖_HS tends to zero by the output frequency tail of K. The doubled-carrier output term vanishes for the same reason. The remaining correction is −(α/2) F K M_{−ν} J. Its squared norm without the scalar tends to ‖FK‖²_HS by translating the input cutoff to −ν. It converges weakly to zero in Hilbert–Schmidt space by translation of an L² kernel in the input frequency (approximate both test and translated kernel by bounded-support functions). The original scaled crossing converges strongly by ESC2. Thus their cross term tends to zero. All second-order terms vanish after scaling by the fixed Hilbert–Schmidt norm. The extra term is positive by ESC3.

The lower asymptotic coefficient is therefore stable against uniformly bounded envelope slew, while an equality uniform over that class fails. No claim is made that the perturbed family retains a prescribed waveform or the same detector readout.

## OPEN

Determine which extra controls restore a uniform upper law. Evaluate the resulting enclosure at realistic carrier, action and temperature for an actual transfer protocol.
