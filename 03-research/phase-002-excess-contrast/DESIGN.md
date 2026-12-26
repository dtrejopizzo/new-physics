# Excess occupation at two finite apertures

Prespecified on 2026-12-12 before evaluating the contrast.

## Record check

The [routes](../../05-meta-and-planning/ROUTES-INDEX.md) 001-1 to 001-3 give a sea contribution and its controls. A full text and context search for source-on, above-edge, excess, phase pattern, trace distance, occupation increment, mode selection, finite band, coherence and filtering found E2b in the plan and E3 in the brief. No result for the subtracted observable was in the record. The [source screen](bibliography/) distinguishes the established one-body excess coherence law from this comparison. This changes the input state and objective, leaving 001-1 closed.

## Observable and rivals

Fix $\nu_*>0$ in Hz, $N=W$ even, $T=N/\nu_*$ seconds and the two normalized zero-extended modes A (alternating signs) and B (block signs) of [R5](../phase-001-fermi-leakage/COHERENT-BANDS.md). The reference is the zero-temperature sea of R7. The same independent preparation of one extra electron has normalized temporal amplitude $f$ with continuous spectral support in $[\nu_*,2\nu_*]$. The positive Fourier sign is that of phase 001. For each ideal mode counter subtract its own source-off mean from its source-on mean, giving $\delta_g(f)$. No conditioning on a click.

**OPEN E2b.** Is $\liminf_{N\to\infty,\ N\ {\rm even}} C_N>0$, where
$$
 C_N=\sup_f |\delta_A(f)-\delta_B(f)|?
$$
The supremum permits N-dependent preparations shared by the two settings at each N. Also check whether any contrast persists with an input fixed across N. A population-only explanation predicts identical increments if it ignores all relative phases at equal rotor weights. A competing explanation is time selection by distinct gate envelopes, with no joint information advantage.

## Decision protocol

Derive the mode expectation from the one-body covariance. Test the continuous band constraint before optimizing. Compare with a mixture erasing coherences across disjoint spectral cells while preserving the spectral density. Bound the error of any asymptotic substitution in an explicit norm or by dominated convergence with an integrable majorant. Record whether the two apertures actually match in time. No measured data, fits or detector hardware are assumed.

Use deterministic finite examples only as checks. Fix their inputs and tolerances before running. A failure suspends the affected computation. Either proof must identify resource changes, the role of the background and any hidden timing reference. An operational improvement requires a separate benchmark.

## Finite check fixed before inspecting outputs

After choosing the two spectral envelopes, compare the analytic limits with direct quadrature on N = 16, 32, 64, 128. In units of the inverse bandwidth use a flat spectrum delayed to the aperture midpoint and a fixed spectrum with a sign change at the center frequency. Compute mode amplitudes once from a finite Fourier sum and once from the geometric series, using respectively 64 and 128 midpoint samples per inverse bandwidth. Require absolute agreement of the complex amplitudes within 0.00002. Check both gate norms within 1e-10 of unity and all probabilities within [0,1] up to 1e-10. Use binary64, deterministic inputs, no fits. The quadrature is a diagnostic. The limits require analytic evidence.
