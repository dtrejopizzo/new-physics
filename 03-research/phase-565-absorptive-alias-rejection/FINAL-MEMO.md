# CLOSED · Use the missing outcome to suppress distant aliases

## Record check

[564-2](../phase-564-thermal-delay-calibration/FINAL-MEMO.md) reopens with energy-dependent transmission rather than another controller. [Search limits](bibliography/README.md). Period, dimension and window selected after design. This is an incoming scattering experiment. No novelty claim.

## AAR1 · PROVED · Deterministic filter on the whole half-line

Use the energy representation u=E−16≥−16 and the [RDA1](../phase-562-random-delay-audit/FINAL-MEMO.md) tapered pointer with N=2⁵⁸ and fixed scale 1/B, B=2²¹. Prepare coefficients of the eighth power of the length N/8 normalized geometric sum. The diagonal delay on index j is 2πj/B. Its multiplication Hamiltonian has the FSP1 maximal domain. Apply the Fourier readout. Write b(u) for the normalized vector of all output amplitudes. Project by Π onto bins l with Bl/N modulo B in the first-label cells widened to 1.0025w, w=2⁻²³. Include negative edge bins by wrapping. The accepted rank is at most 4204800 by counting bins in each of 256 intervals.

Route the electron through the direct [TAB1](../phase-545-terminal-absorption/FINAL-MEMO.md) terminal with κ=32 and H=2, identical on every pointer component. The accepted amplitude on incident g is the energy Fourier transform of

    A(k) exp(2ik) Π b(u) g(u),     k=8√(16+u),    A²=128k/(32+k)².

This specifies a contraction on L² by Plancherel, including arbitrary spectator spaces. Tensor the pointer operation before the terminal, with no energy exchange. Accept only for a selected bin and click in [−T,T], T=10¹⁶. All other attempts flag. The finite-window effect is bounded above in operator order by the full-time multiplier A²‖Πb‖². This one-sided step handles coherent leakage even though the time gate itself mixes energies.

Let g₀=w/800. The probability of circular energy error ≥g₀ is at most τ=2(4/19)¹⁶(1+19/15)<3·10⁻⁹ by the RDA1 shell proof since Ng₀/B>19. Outside the 1.005w cells a good accepted estimate must be a nonzero period alias. All such u are ≥B−1 since the negative translates are below −16. There k>8·1448 and A²≤128/k<0.012. Thus the spectral flag effect dominates (1−0.012−τ) times the outside projection. No incoming upper energy bound, continuous scale draw or auxiliary monitor is required.

## AAR2 · CONDITIONAL · Finite window and sample cost

For [SCW2](../phase-559-sector-coherence-window/FINAL-MEMO.md) the nominal cells have |k−32|≤1/4096, hence 1−A²≤(1/(4096·64))². Full-time loss is at most this plus τ. In the SCW clock convention ‖g′‖₂=π/w by the endpoint zeros of the disjoint cosine cells. The derivative norm of b(u) is at most L=2πN/B by unitarity of the Fourier matrix and the maximum delay. On 32≤k≤33, k′≤1 and |dA/dk|=A|32−k|/(2k(32+k))<1. Product differentiation bounds the rms time norm of the unnormalized accepted amplitude by L+π/w+4 via Plancherel. Squaring and dividing by T² bounds the omitted click probability. The [check](checks/absorber.py) gives total intrinsic loss below 8 ppb. The clock origin assumes known common propagation offsets. The interaction duration is at most 863901993253 normalized time units, excluding pointer preparation and decoding. The window is finite but the incoming state is specified through stationary scattering, not a finite-time boundary activation.

Allow absolute binary probability discrepancy ≤4·10⁻⁷ uniformly on incident states. For outside population e≥0.000204 the flag rate exceeds 8/40000 by AAR1. The clean flag rate stays below 5·10⁻⁷. For smaller e the [RDA3](../phase-562-random-delay-audit/FINAL-MEMO.md) direct mean under the compressed null and low pilot fault rate is at most 0.066999. Restore the [CSW](../phase-560-calibrated-sector-witness/FINAL-MEMO.md) split of 40000 spectral, 10000 pilot and 50000 direct attempts with thresholds one flag per audit and 3550 direct clicks. The same population cases and alternative proof bound both errors below 0.005 under the remaining CSW assumptions. This uses 58 binary dimensions in the sense of 58 qubits, without a circuit synthesis. A uniform instrument discrepancy over the half-line is a substantial unresolved assumption.

## AAR3 · NO-GO · Postselection and the boundary of recurrence

With full-time readout, conditional on a click at any fixed positive energy the common A² cancels, restoring the exact periodic pointer distribution. For normalizable packets choose a clean compactly supported g and translate it by nB, multiplying at the translated energy by A(k(u))/A(k(u+nB)) and normalizing. This ratio is bounded for each fixed n on the clean support. The full-time conditional bin law then agrees exactly by periodicity, while the unconditional survival tends to zero. Thus discarding missing attempts destroys this specific all-time rejection mechanism. This does not establish equality of finite-window conditional times.

FSP3 applies to observables depending only on finitely many phases. Here the complete instrument also depends on a real, nonperiodic survival amplitude. More generally any terminal with an independently certified survival envelope below 0.012 beyond B−1 gives the same outside proof. It need not obey the exact low-energy dispersion law there. No conclusion about high-energy validity of the quadratic dispersion in an actual material follows.

## OPEN

Reduce pointer dimension by factoring the periodic test into successive finite instruments while retaining an explicit absorption envelope. Establish which finite-time launch and terminal imperfections preserve the outside bound without assuming uniform agreement of all probabilities.
