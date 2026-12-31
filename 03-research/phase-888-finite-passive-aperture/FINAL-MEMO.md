# CLOSED · Counting ports versus keeping a clock

## Record check

[886](../phase-886-finite-clock-support/FINAL-MEMO.md) FCS1 bounds invariant measurements. [887](../phase-887-duration-contrast-threshold/FINAL-MEMO.md) DCT4 separates sources. Here the finite aperture breaks exact invariance. Bound its effect for a specified instrument and test a rival with the arrival record. [Search](bibliography/), [check](checks/aperture.py), [receipt](experiments/aperture.txt).

## FPA1 · PROVED · A finite port measurement

Use the four uniform rails j=0,...,3, thresholds j in units of δ and kinetic wavefunction ψ of DCT4. Time s is in ℏ/δ. The input coefficient is exp(ijθ)/2 with independent uniform θ per trial. Translate rail kinetic energy to total energy by zero extension and shift, then mix the four channels at fixed total energy with the Fourier unitary whose entries are exp(−ijα_l)/2, α_l=2πl/4. Empty incoming channels can be supplied as vacuum ports in the single-excitation model. Apply the unitary Fourier time transform with negative exponent to each output. With f the transform of ψ the joint density is

    p(l,s|θ)=|f(s)|² |sum_j exp(ij(θ−s−α_l))|²/16.

This is a POVM by isometric embedding, unitary mixing and compression of output multiplication effects. Summing ports gives |f|². Integrating all times gives energy-diagonal effects by Plancherel. In a finite gate keep l only for |s|≤T and pool everything outside into a loss flag. Report α_l on success and an independent uniform angle on loss. Every attempt counts. No event time is required for this rule.

Averaging cos(α_l−θ) over Haar θ retains the three adjacent pairs, yielding (3/4) times the integral of |f|² cos s over the gate. On the full line this equals B F_1 by Plancherel since the ideal amplitudes are nonnegative. The finite score changes by at most the missed probability p. Even arbitrary joint classical processing of N port and loss records changes its mean cosine by at most 2Np compared with the same processing of full-line ports, by coupling until a miss. The latter is covered by FCS1. This statement excludes other gated coherent controls.

## FPA2 · PROVED · Explicit aperture and finite drive perturbation

For a single normalized cosine lobe of width L the unnormalized Fourier integral of the cosine alone is 2(π/L)cos(sL/2)/((π/L)²−s²), with removable poles. At |s|≥2π/L the modulus is at most 4π/(Ls²). Multiplying by 1/√(πL), squaring and allowing a factor two for the two weighted translates bounds the density by 32π/(L³s⁴). Thus p≤64π/(3(LT)³)< 70/(LT)³.

Take LT=100000, N=100000 and L=1/(6√N) as in DCT4. The gate can be centered at T after a common known translation (apply the same delay in total energy, equivalently compensate the rail phases). The dimensionless full duration is 2T=1200000√N. This very long sufficient window is not an optimized or experimentally certified time.

A further model allows a finite command. Feed f restricted to [−T,T] into inverse Fourier synthesis followed by projection onto kinetic energies [1,7]. Use its subnormalized transmitted vector b and put missing norm squared into an orthogonal vacuum flag. This specifies a contraction with a loss completion, not a causal realization of the band filter. A normalized command can include the unused norm in an idle channel. Since ψ is already in band, ⟨ψ,b⟩=1−p and ‖b‖≤1. Purify the loss in an orthogonal sector. The N-copy trace distance from the ideal source is at most √(1−(1−p)^(2N))≤√(2Np) by the pure-state two-dimensional eigenvalue formula and contraction under discarding flags. This holds conditionally on every input phase string. Hence any bounded cosine score differs by at most 2√(2Np) using the same finite apparatus. There is no postselection.

The combined allowance 2Np+2√(2Np) is below 0.00024 by the rational check. Consequently the resonant port rule exceeds 0.18725 and the detuned absolute score stays below 0.00051 for every classical postprocessing of these gated ports and losses. Equal moments are properties of the ideal targets only. The finite commands approximate them in state distance, which does not control unbounded time moments. This compares two sources under a specified instrument, not two receivers for one source.

## FPA3 · NO-GO · Timestamp loophole and strict emission

If s is reported, use α_l+s modulo 2π. The same Haar integration now gives 3/4 times the captured probability for either ideal source, irrespective of spectral alignment. Even binning with maximum absolute timing error b<π/2 in dimensionless units gives at least (3/4)(1−p)cos b by conditioning on s. The timing origin must be synchronized with the input. Retaining it changes the accessible record. The detuned bound cannot be exported to arbitrary timestamp detectors.

An exactly compact-band nonzero outgoing amplitude cannot vanish on a time half-line. Its Fourier transform extends to an entire function by dominated differentiation on compact complex sets, and continuity plus the identity theorem would force it to vanish everywhere. The compact command above therefore cannot imply strictly causal band-limited output. No model of a local emitter has been established.

## OPEN

Replace the spectral projection with a causal dynamical source and price time synchronization, mixer dispersion, losses and thermal noise. All gates and priority remain open.
