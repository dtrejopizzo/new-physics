# A charge-controlled dispersive resonance
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BR](../phase-2348-branch-recovery/LAW.md), [CD](../phase-2347-coherent-drift/LAW.md), [FC](../phase-2343-finite-comparison/LAW.md), [DL](../phase-2345-diffuse-lock/LAW.md). Routes and project including context searched for conditional delays, controlled dispersion and dispersive contacts. Unlike [1450](../phase-1450-bin-order/), the charge controls a frequency-dependent scattering phase. Width, constants and purification choice are post-design analytic choices.

## DT2349A · CONDITIONAL · Interaction
Use FC's continuous ball and fixed W≥10^6. Put a separate one-electron tag in (|a〉+|b〉)/√2. Its b occupation controls a unitary scatterer on the first upper signal rail before combining the reserved band with the independent complement of CD. No complement electron traverses the controlled device. Allow arbitrary independent nonidentical complement states and additional survival as in CD, independent of the tag. One tagged pulse per trial; tag occupation is read perfectly within the slot. Assume independent scattering experiments with empty incoming resonator and no inter-shot memory. A stationary full-line scattering model does not certify a finite reset time.

## DT2349B · PROVED · Causal nonconstant response
Work in the carrier frame with dimensionless time x and Fourier convention exp(iνx). In arm a transmit unchanged. In arm b solve the input-output equations
    y' = −κ y + √(2κ) f,   g = f − √(2κ) y
with retarded solution from minus infinity. The convolution kernel for g is δ₀−2κ exp(−κx)1_{x≥0}; its multiplier is −D(ν), D=(κ+iν)/(κ−iν). Modulus one gives a full-line unitary preserving band support. The controlled direct sum of identity and its number-preserving second quantization is unitary, agrees with the identity on the vacuum, and respects total charge. This specifies the controlled scattering law, not a microscopic derivation of how the tag switches the coupling. Since D is injective on real frequencies, no nonzero square-integrable packet is an eigenmode. A single sign cannot undo this distortion.

Take κ≥50000 (amplitude decay time ≤T/50000). For any normalized physical upper orbital p=p_z the demodulated frequency RMS is ≤6/.9999 by PB2337B and projection. Consequently
    ||(I−D)p|| ≤ 12/(.9999κ) < .00025.
The bound uses the packet moment rather than a uniform approximation on the full band. As κ decreases to zero, D tends to −1 almost everywhere, hence strongly by dominated convergence. Both arms then transmit identically in the limit; blind sign correction instead cancels the band coherence. No advantage for arbitrary linewidth is inferred.

## DT2349C · PROVED · Hidden tag, collective lower bound
Choose h=±.04 constant. Then p_z is the same p_1 up to z=√(1−.04²)±.04i. Fix all independent nuisances equally. In the tag basis |±〉=(|a〉±|b〉)/√2 the lower branch has only tag +. The upper branch has orbital components z(I−D)p_1/2 on + and z(I+D)p_1/2 on −. In comparing the two alternatives, multiply only the inaccessible minus tag of the second purification by the phase ratio matching the first z. This operation is a purification comparison, not a receiver operation. Purify the common visibility mixture with identical labels. The residual squared norm distance is at most
    δ²=(.08)²(.00025)²/8
because the upper branch has weight one half. Thus absolute overlap is at least 1−δ²/2. Tensoring the input purifications for all 100000 copies and applying DL2345D to the constant imaginary coefficient gives worst integrated squared phasor risk at least
    .04² (1−δ²/2)^200000 ≥ .04² (1−100000δ²) > .001599.
Even a collective receiver accessing every outgoing signal and independent background mode is covered, provided it has no tag or other record of the controlling arm. The positive leakage is small but the argument does not establish exact blindness for unlimited copies.

## DT2349D · PROVED · Tagged upper bound
Read the tag in a,b and flip the first reported sign for b. Conditional on the arm, use CD's field expansion with upper orbital p or Dp after sign correction of the band term. The complementary term may change sign but retains the same tiny bound. Write b_s for the corresponding corrected overlap in FC notation, x the ideal signed cosine contrast. By B and FC2343C,
    |b_s−〈G,Fz〉|≤.00067,    Re b_s≥.59,    .59≤|b_s|≤.61.
Indeed the ideal real part differs from .6 by ≤.0048 and the imaginary magnitude is ≤.04. CD's count perturbation is unchanged because it concerns the selected orbitals, and the sign reversal preserves the count event. Conditional odd complete selection probability is still ≥.12 for each arm. With the same normalization λ the signal factor lies in [.90,1.10] by the tighter arithmetic below. Thus each selected scalar has conditional bias ≤.10|x|+.000738 including the complement. This holds even after conditioning on which arm survived. Independence of shots permits conditioning on all tags and selection indicators. The design inverse yields vector bias bounded by
    1.5·.10·.04 + 2.5·.000738 < .008.
Apply CD2347E's variance and empty-group bounds without change. With 11800 trials per probe the same shrinkage and ball projection give worst risk below .001. The tag-conditional raw score bound of CD2347D still holds; the trusted Gaussian null requires tag occupation conditioning as in BR2348D and the local null permits a public tag before settings. Both witness errors stay below .002. The seven probe transitions consume 5600 slots. Tag readout and the controlled scattering themselves require additional resources beyond the hidden arm.

## DT2349E · PROVED · Comparison and limits
Under these contracts the tagged upper bound is below 63% of the hidden lower bound, despite allowing the hidden side 100000 signal copies. This tests access to the environment on a common scattering experiment, not improvement at equal apparatus cost. The marker is delocalized across two charge rails before readout. No incoming sea scattering, finite-reset certification, microscopic interaction strength or laboratory bandwidth feasibility is established.

## DT2349F · NO-GO · Exact correction by tag phases alone
For any tag POVM followed by scalar branch phases the effective upper-to-lower coherence orbital is in span{p,Dp}. More precisely it is (αp−βDp)/√2, where α,β are the two entries of the row 〈+|C for the contraction C obtained by summing the tag effects with their correcting phases (BR2348B). For the original orbital p to be restored with unit relative amplitude one needs β=0 by linear independence and |α|=√2, impossible for a contraction. The maximum scalar amplitude parallel to p is exactly 1/√2: the row (1,0) is realized by a tag unitary taking |a〉 to |+〉 followed by its spectral measurement and eigenphase correction. This is a collinearity constraint, not a bound on the overlap of a distorted output with p. Orbital-dependent correction lies outside this test.

## DT2349G · NUMERICAL · Checks
[Arithmetic](checks/control.py) verifies the new margins. No independent proof or priority review is inferred.
