# CLOSED · Finite command time and a dispersive flight buffer

## Record check

[541-1](../phase-541-local-gauge-probe/FINAL-MEMO.md) reopens for switch latency. [Search](bibliography/). Priority OPEN. Plane, schedule and speeds selected after design. This is a state-transfer certificate to a calibrated downstream interface, not a fabrication claim.

## FCB1 · PROVED · Schedule in a common coordinate

Use the semibounded Schrödinger rails of LGP1, mass 32, right-moving energies 16+u and T=10¹⁴. On all four rails prepare at time −16T the free LGP2 state ψ at that time, with the spatial origin at the **router entrance**, not at the probe. This prescribes a launch phase exp(i16T(16+u)) relative to the chosen free coordinate. The incoming amplitudes at the reference plane x=0 have the PCM energy envelopes. At x=−10T they carry the extra factor exp(−i10T k(u)). The occupancy test must tolerate this dispersive spreading. We assume preparation of the specified incoming state and a known common flight geometry.

Place each translated LGP1 probe in [−10T,−10T+1]. Evolve with it from −16T to −5T, then disconnect and read the pointers. This ideal disconnection is a piecewise Hamiltonian change at the probe, not a remote command. Commit the pair and draw its DAQ1 assignment after readout. Reserve T/4 for local processing including readout and randomization. Grant a classical link of speed 4 over distance at most 10T+1. The message arrives before −2T since T/4+(10T+1)/4<3T. This assumes colocated parallel-rail control at the source and local distribution included in the slack. Ramp the selected switches over [−2T,−T]. At +T compare outgoing states. The schedule lasts 17T per attempt, including free propagation. It assumes stable pointers over 11T. There is no assertion of a strict propagation cone for the electron or SI device specifications.

## FCB2 · PROVED · Tails at the displaced probe

For Φ=k(u)x−(16+u)t, use 0.8<k′<1.25 and |k″|,|k‴|<0.1 from LGP2. At launch the wrong side x=−10T+r, r≥0, gives Φ′≥3.5T+0.8r. At readout x=−10T+1−r gives −Φ′≥3T−1+0.8r. Both bound the modulus below by D=3T−2+r/2 and have |x|≤4D. For the router during its ramp take x=r≥0 and at final comparison take x=1−r. Then D=T−2+r/2 suffices and again |x|≤4D.

In all cases |Φ″|,|Φ‴|≤0.4D. The LGP2 twice-integrated bound now uses coefficients 1, 1.2 and 0.4+3(0.4)² on the L¹ norms of B″, B′ and B respectively, with B=f√k′. The product rule still bounds the result by 10 times the sum of the norms of f and its first two derivatives, divided by D². Thus the same half-line norm bound b=4·10⁻⁸ holds everywhere specified, including uniformly during the command ramp. The estimate is for every code vector and the specified reference, not for arbitrary arriving matter.

The exact probe propagator has a gauge multiplier at each endpoint. As in LGP2 the joint amplitude error is at most 16b. With the CHG2 occupancy and bias hypotheses the probability of admission is above 0.70 and conditional trace distance to the ideal free ensemble at −5T is below 1.689·10⁻⁶. All later operations for a fixed choice are channels on this state and cannot increase this trace distance. The scheduling requirement applies to the physical wave packets, not merely an electronic correction to timestamps.

## FCB3 · PROVED · Smooth local path choice

Each of two signals enters path zero of a two-path register, with an empty alternate rail. The reference rails remain free. Use the LGP1 angle g on [0,1] and Pauli Y on paths. To change path let

    V_t(x)=exp(−i a(t)g(x)Y),    H(t)=V_t H₀ V_t*.

Take a=0 before the ramp, a=1 afterwards and a=3s²−2s³ for s=(t+2T)/T within it. For a straight path keep a=0. The spatial coefficients of H(t) differ from H₀ only in [0,1], with common domain H². This assumes the same compensated current interaction as LGP1. The formal multiplier on the entire outgoing half-line is a change of representation. It is not a physical drive there.

In the moving frame V_t* the generator becomes H₀−a′(t)gY. The additional term is bounded and strongly continuous, giving a unitary evolution by the interaction-picture series. Duhamel comparison on the ideal free packet bounds the norm difference at the end of the ramp by

    ∫ |a′(t)| (π/2) ‖1_{x≥0} ψ_t‖ dt ≤ (π/2)b.

Here ∫|a′|=1. Returning to physical coordinates at +T costs at most 2b more compared with the fully rotated output since x≤1 has norm ≤b. The two switches together cost at most 2(π/2+2)b in vector norm and hence trace distance. The branch labels can now select one or two compensated banks. There is no measurement of the electron's arrival time to decide the choice.

The [rational check](checks/flight.py) and [receipt](experiments/flight.txt) give combined conditional trace distance below 1.975·10⁻⁶, within CHG2's four-ppm allowance. This bound holds for each assignment, so it can enter each necessary event probability in the DAQ proof. Under the same calibrated downstream map and benchmark assumptions, the quota-80, two-percent-deletion example retains its guarantees. This is not a time-resolved construction of the entire bank. In particular a downstream delay device must implement the prescribed energy multiplier or an equivalent calibrated isometry on these propagated states. No assumption that all tails wait for a classical command was used.

## FCB4 · NO-GO · A length of wire need not be a time delay

Translating a free spatial reference plane by length ℓ≠0 multiplies spectral amplitudes by exp(iℓk(u)). Equality up to a constant with exp(iτu) throughout an open cell would force ℓk′(u)=τ there by differentiation. The quadratic dispersion has strictly decreasing k′. Even for a common envelope f supported on an interval and a translated copy at separation δ, the modulus of their normalized overlap after aligning the shifted bands becomes

    |∫ |f(u)|² exp(iℓ[k(u+δ)−k(u)]) du/(2π)| < 1

for δ>0 within the band. Equality in the triangle inequality would require a constant phase almost everywhere on the occupied interval, contradicted by its nonzero derivative. This rules out silently relabeling wire lengths as exact bank delays. The input focus is a real preparation constraint and bare timing claims are tied to the specified plane.

## OPEN · Remaining interface

The model has a finite communication budget and local spatial interactions, with a very long dispersive launch. It grants preparation, ideal probe removal and downstream mode matching. Next derive a passive propagation network approximating the energy-linear bank delays on the occupied band, or bound the mismatch for a fixed microscopic dispersion. Charge latency, memory and survival separately.
