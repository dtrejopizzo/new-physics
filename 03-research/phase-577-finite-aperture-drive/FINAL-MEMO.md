# CLOSED · A finite flight ending in a recorded aperture

## Record check

[576-1](../phase-576-entrance-aperture/FINAL-MEMO.md) reopens by transporting the target multiplier to the end of a flight. [LGP1](../phase-541-local-gauge-probe/FINAL-MEMO.md) already uses a spatial gauge rotation. [Search limits](bibliography/README.md). Duration, tolerances and high-speed control chosen after design. No priority claim.

## FAD1 · PROVED · Exact propagator and endpoint regularity

Use the EAP1 taper m with A=10¹⁴. Let θ=arcsin m. This is zero outside [−2A,2A] and π/2 on [−A,A]. To check regularity near the inner boundary, for 0≤y≤A/20 the missing convolution mass at |x|=A+y is (20y/A)²⁰/20! by the volume of the corner simplex of the twenty boxes. Since arccos(1−z)=2 arcsin √(z/2), the angle departs from π/2 by a smooth function of y¹⁰ vanishing to order ten. The constant continuation has bounded weak derivatives through order two. Elsewhere use the box convolution derivatives and smoothness of arcsin below one. In particular ‖m″‖∞≤(40/A)² by differentiating two distinct boxes. Taylor's upper quadratic for the nonnegative function 1−m, minimized over the displacement, gives |m′|²≤2‖m″‖∞(1−m). Hence ‖θ′‖∞≤57/A, also at the joined boundaries.

On L² of the line with two rails let p=−i∂ on H¹ and H₀=p²/64 on H². Over 0≤t≤τ set v=t/τ, r=3v²−2v³ and V(t)=exp(−irθY), Y the rail Pauli matrix. Use

    H(t)= (p+rθ′Y)²/64 + r′(t) θY.

The kinetic term is V H₀ V* on H² because V and its adjoint preserve that domain. The bounded Hermitian last term gives self-adjointness there. The square includes both derivative orderings and the quadratic scalar. Direct differentiation on H² gives the propagator V(t) exp(−i(t−s)H₀) V(s)*, extending by unitarity to all L². Relative to free flight every coefficient is spatially confined. At τ project in the fixed rail basis, routing rail one to the audit and scoring rail zero as an alarm. From initial rail zero the Kraus operators are exactly

    m exp(−iτH₀),    √(1−m²) exp(−iτH₀).

The success rail is relabeled for CPQ. Negative momenta created by the aperture are retained in the signed-line model. The readout basis is fixed externally. Removing the final gauge by rotating that basis too would erase the intended record. This protocol assumes an endpoint measurement or sudden disconnection at τ. A smooth reverse ramp before measurement would undo the rotation in the transported construction.

## FAD2 · CONDITIONAL · Decision transfer and costs

The added free flight commutes with the EAP spectral guard. Thus outside population is unchanged before m acts for every input, including arbitrary phases, and the spectral arm alone can use this flight. For power the Heisenberg free position is x+τp/32 on smooth packets by Fourier differentiation, extending to the clean finite-moment domain by approximation. At τ=10⁶ the clean rms rises by at most 2τ since k<33. The anchored amplitude term is now ≤(2.3·10⁸+2τ)/A. Compare to the ideal global circuit on the freely advanced packet, whose additional translation τ fits the SCB rms allowance provided the original translation has rms ≤10¹²−τ. EAP2 starts at the end of this flight, so no added time coefficient enters its prefix bound.

The vector coefficient is bounded by 57/A, the quadratic scalar by 51/A² and the rotation by 3π/(4τ)<2.4·10⁻⁶. If additional bounded Hermitian potential errors have time-integrated norm ≤10⁻¹⁰, Duhamel bounds the joint output amplitude error by that amount, also with spectator systems. This covers additive scalar controls, not perturbations multiplying p. The unknown-input event slack including EAP's sub-trillionth contribution is below 3·10⁻¹⁰. The [check](checks/drive.py) verifies the clean budget and alarm margin with the surviving monitor assumptions. In particular the clean transmitted comparison uses less than 3·10⁻⁶ additional amplitude including the EAP2 and diffraction terms (their sum is below 10⁻¹² by the EAP receipt). The rejected amplitude is also below 3·10⁻⁶. The HMA2 guarantees persist at the same charge plateau radius 2·10¹⁶. This is a bounded-coefficient drive with an unbounded first-order interaction. Nothing here establishes its realization on a chip.

## FAD3 · NO-GO · Scalar-only universal substitution

Let a fixed integrable-in-time bounded matrix potential W(t,x) on the rails be supported on a fixed finite spatial interval, with kinetic energy H₀ unchanged. Choose a normalized packet f with smooth compact momentum support and nonzero mass inside the plateau in position. At the end of free propagation prescribe f_k(x)=exp(ikx) f(x) on rail zero. Use exp(iτH₀) f_k as input, of positive momentum for large k. At every earlier fixed t the free density is that of exp(i(τ−t)H₀) f translated by −(τ−t)k/32, by expanding the quadratic energy. Its mass on the support of W tends to zero. Duhamel with free prefix bounds the state change by the integral of ‖W(t) exp(i(τ−t)H₀) f_k‖. Dominated convergence with majorant ‖W(t)‖∞ makes this tend to zero. Thus the rail-one probability tends to zero while FAD1 gives ‖mf‖²>0 independently of k.

This excludes exact uniform reproduction of the entrance instrument by such scalar potentials. It leaves open one-sided certification with a deliberately velocity-selective entrance. A bounded scalar gate that misses fast packets may be acceptable if those misses become alarms. Next price its diffraction and possible energy conversion directly.
