# CLOSED · A localized pointer rotation with dispersive free flight

## Record check

[540-1](../phase-540-charge-herald/FINAL-MEMO.md) reopens by changing the physical coupling. [Search limits](bibliography/). Priority OPEN. The mass, carrier, profile and observation times are post-design choices. The model grants one degenerate two-state pointer per rail and a current coupling including its quadratic term. This is not a derivation of a capacitive sensor in a material.

## LGP1 · PROVED · Local self-adjoint interaction

Use ℏ=1. On L² of the line with a two-component pointer let p=−i∂x on H¹ and H₀=p²/(2M) on H² with M=32. Take a real nondecreasing angle g that is zero on x≤0 and π/2 on x≥1. For instance use (π/2)(3x²−2x³) between the endpoints. Define the multiplication unitary V(x)=exp(−ig(x)Y) for pointer Pauli Y. Then

    H=V H₀ V*=(p+g′Y)²/(2M),    D(H)=V H²=H².

Indeed V and its adjoint have bounded weak derivatives through order two. Differentiating once gives VpV*=p+g′Y on H¹ and squaring on the transported domain gives the identity, including the symmetrized derivative term and g′²/(2M). Unitary equivalence gives self-adjointness, nonnegativity and the exact propagator. Interaction coefficients vanish outside [0,1]. On the vacuum sector set the Hamiltonian to zero. Rail occupation is conserved. The same construction admits an ideal point interface by taking V a step at zero on domain V H². Both the wave and derivative then match right to left by the same rotation. No square of a distribution is used.

A packet approaching from the left encounters the same outgoing pointer rotation R=−iY irrespective of momentum. This follows from the finite-flight estimate below. The pure gauge is observable because preparation and readout use a fixed external pointer basis, unchanged on vacuum. Rephasing the full experiment including that basis cannot create a signal. No relativistic speed bound is asserted for Schrödinger propagation.

## LGP2 · PROVED · A finite-time estimate

Use the CHG1 signal and reference **energy** envelopes f in measure du/(2π), with u the offset from carrier 16. Map to the right-moving subspace by k(u)=√(2M(16+u)), v=k/M. The freely propagating packet is

    ψ_t(x)=∫ f(u)√k′(u) exp(i k(u)x−i(16+u)t) du/(2π).

Changing variables to k proves isometry. This encoding keeps the earlier energy spacings without identifying energy with momentum. On |u|≤4, 0.8<v<1.25, k′=1/v, |k″|,|k‴|<0.1 by differentiation. The function √k′ and its first two derivatives are bounded by two. Use T=10¹⁴ and launch the free incoming state ψ_{−T} at physical time −T. Measure the pointer at +T. On x≥0 at launch or x≤1 at readout put r=x or r=1−x respectively. For the exponent phase Φ, |Φ′|≥D=T−2+r/2 to account for the unit offset at readout.

Since |x|≤2D, both |Φ″| and |Φ‴| are bounded by 0.2D. Write B=f√k′. Integrating twice by parts with divisor iΦ′ bounds the absolute integral before the measure factor by

    D⁻²(‖B″‖ + 0.6‖B′‖ + 0.32‖B‖)
    ≤ 10 D⁻²(‖f″‖ + ‖f′‖ + ‖f‖).

Here norms are L¹ or total variation for measure derivatives. The twice transformed amplitude has terms B″/Φ′², −3B′Φ″/Φ′³, −BΦ‴/Φ′³ and 3BΦ″²/Φ′⁴ up to a common sign. Continuous zero extensions have no boundary values left out, and slope jumps enter B″ as atoms.

For one normalized cosine of width w=1/8388608 the norms in ascending order are at most 3√w, 8/√w and 46/w^(3/2) by Cauchy–Schwarz on the support, direct integration of the slope and the CHG1 endpoint calculation 8π√π<46. An initial scratch bound of 32 on the last coefficient was too small and is excluded from the certificate. Each pure signal in a fixed hidden sector uses 256 such cells, so summing absolute coefficients costs at most 16. Use convex decomposition for the sector mixture. The reference has smaller bounds on the sum: its plateau and linear tapers have L¹ norm below 8, slope norm at most 2 and second derivative variation below 7 before the offset phase. The offset magnitude ≤0.1 adds at most 0.8 to the first derivative and 0.48 to the second. The large instrumental offsets of PCC1 are not physical displacements of the launch.

Consequently |ψ_t(x)|≤1520 w^(−3/2) D⁻² in both wrong half-lines. Integrating in r gives a norm bound

    b = √(2·1520²/3) / [w(T−2)]^(3/2) < 4·10⁻⁸.

For each occupied rail compare V exp(−2iTH₀)V* ψ_{−T} with R ψ_T, tensoring the incoming pointer implicitly. The initial V* differs from identity by at most 2b on the packet and the final V differs from R by at most 2b. Free dispersion is identical in both branches. Telescoping all four rails gives joint vector error at most 16b. The same bound holds with classical preparation labels retained by purification, since sector errors are squared and averaged. This estimate requires forward incident packets of the prescribed class, not arbitrary signed momentum states.

## LGP3 · PROVED · Admission budget and latency

Use the residual rotation, occupancy-pattern and valid-source hypotheses of CHG2. The [check](checks/local.py) substitutes e=16·4·10⁻⁸ into the CHG2 normalization argument. The [receipt](experiments/local.txt) gives admission probability above 0.70999 and conditional trace distance below 0.000004 from the freely propagated ideal accepted ensemble. Thus the DAQ2 budget at quota 80 and 2 percent deletion still yields availability above 0.5370 in the RNG3 regime and unconditional false-report risk at most 0.005. This transfer requires a common downstream isometry or calibrated readout in the freely propagated basis, preserving the previous bank and timing tolerances. In particular the spectral phase exp(−iET) is a known time translation in energy representation. A downstream device dispersive in momentum cannot be assumed to realize the earlier energy delays automatically.

Both shots must already be stored or in flight before the assignment coin. Parallel probing on four rails costs 2T per attempted pair before pointer readout, up to 2.6·10¹⁶ time units for 130 serial attempts excluding reset, control transmission, subsequent routing and storage. A packet can already have left the sensing region long before the flag arrives. This calculation does not provide a capture buffer or bound the latency from meter to switch. It replaces the extended interaction footprint by a finite local coupling and very long free flight. The pointer is assumed stable throughout. No experimental lifetime or efficiency follows.

## LGP4 · NO-GO · Two stress tests

For right-to-left crossing the pointer sees R* rather than R, of opposite sign. A coherent superposition incident from both sides can therefore acquire a relative minus sign even when the final pointer reports occupancy in both branches. For example the sum and difference of equal counterpropagating packets are orthogonal in the asymptotic scattering description by disjoint momentum support. Thus occupancy and unchanged orbital state up to one global phase do not follow for unrestricted bidirectional inputs.

The scalar quadratic term is also substantive. Take the alternative continuous piecewise linear profile g rising by π/2 on [0,1] with the operator defined by conjugation. Subtract the bounded potential g′²/(2M). In the free frame this gives a square well of depth (π/2)²/(2M). For incident momentum k>0 the interior wavenumber is q=√(k²+(π/2)²). Zero reflection would give entrance data (1,ik) and exit data (cos q+i(k/q)sin q,−q sin q+ik cos q). An outgoing right mover requires the second entry equal ik times the first, forcing (q²−k²)sin q=0. At k=π/2 this fails. Merely coupling to the linear current term does not reproduce the reflectionless model.

## OPEN · Next dependency

Test a causal flight buffer with finite propagation of the assignment command, including early arrivals and the detector's storage time. A microscopic coupling to a filled channel remains a separate missing step. This phase prescribes a localized current interaction, not an implementation of its operator-valued vector potential.
