# CLOSED · A causal conditional phase and its classical explanation

## Record check

[Design](DESIGN.md), [background](bibliography/), [LAT1–2](../phase-102-causal-aperture/FINAL-MEMO.md), [SBC1–3](../phase-100-single-bath-counter/FINAL-MEMO.md). This is a projected interaction on a traveling continuum input. It changes the channel relative to DSE1. No small-error assertion for the full field or its original reservoir dynamics is made.

## SCI1 · PROVED · Finite causal controls within a register model

Use the CD1 disk prepared on four stored orbitals before capture. Keep it independent of the incident auxiliary stream. For 0≤x≤1 capture two real modes in time T. The first e is a unit-normalized trapezoid with linear ramps of width δ=1/500 and plateau one before normalization. The second o is sqrt(2) sin(2πx). They are orthogonal by reflection. For the centered kernel B with a=3/4 the compression is diagonal by the same reflection. Write its eigenvalues on e,o as b_e,b_o. Since the kernel is nonnegative and bounded by a, replacing the constant trial by the unnormalized trapezoid costs at most twice a times its missing area δ. Normalizing only improves it. Thus

    b_e ≥ b_* = a(1−10a²/36)−2aδ > 0.629,    0 ≤ b_o ≤ a−b_*.

Use CACT1 with terminal row column R=sqrt(0.96)(e,o)ᵀ. The initial auxiliary register is independent and even with arbitrary filling. The two final modes include a 4 percent intensity contribution from its rotated initial state. Their even-mode mean p lies in [0.48,0.52] by the half-occupation premise of SBC1 applied to the real e (assume frequency symmetry of the input one-body multiplier). No factorization of the two counts is required.

The ramp squared integral before normalization is 1−4δ/3, giving normalizer below 1.01. Thus ||R||<2 and ||R'||<506 a.e. In normalized units the inverse terminal propagator norm is at most 5. The capture coupling β has norm below 10 and derivative norm below 3100 by β'=W^(-1)R'−ββ*β/2 in CACT1. A first-order response time T/1000 requires drive norm below 14 in units T^(−1/2). The derivative unit is T^(−3/2). Integrated action is 2 log 25. The leakage here is the initial port admixture. Additional parasitic damping during capture is excluded, unlike LCP1.

Over the next T, isolate the auxiliary registers and apply

    H(s)/ħ = (2/T) sin²(πs/T) n_1 (α n_e + ζ n_o),  0≤s≤T.

Assume nonnegative angles with |α−3b_e|+|ζ−3b_o|≤0.01 radians. The occupations commute. The integrated unitary therefore has conditional phase α n_e+ζ n_o, with Hamiltonian norm divided by ħ at most 4.52/T, and derivative norm divided by ħ at most 4.52π/T². This is repulsive density coupling. No incident mode is required after capture. During the next two T slots apply the [SC2](../phase-086-smooth-converter/FINAL-MEMO.md) stored Majorana schedule at W=1/T with perfect rotation axes, peak π/T and derivative bound π²/T² per generator. Count the auxiliary even occupation after the interaction and both signal bits after rotation. Assume charge retention and synchronized records. The signal must survive at least 4T through readout. Initialization, reset and classical processing time are additional.

## SCI2 · CONDITIONAL · Finite separation

Assume independent stationary shots, an exact unit standard and otherwise ideal controls except the specified angle errors, a fixed signal rail dephasing factor of modulus at least 0.97 before rotation, auxiliary bit error at most 0.005 and independent symmetric bit flips at most 0.005 each on the two signal counts. The dephasing acts by multiplying the CD1 cross block and is independent of the auxiliary state. For exponential dephasing over an effective 4T exposure, rate at most 0.03/(4T) suffices by the tangent bound. Noise during noncommuting rotations is not justified by this sufficient pre-rotation model.

Use phase correction 3b_e times the reported even bit. With the correct bit, residual phases lie in an interval of width at most 3(a−b_*)+0.01 because the actual tail and the even coefficient error add at most that width. Centering this interval gives a modulus at least one minus its squared width divided by eight. A wrong bit costs at most twice its probability in the complex average. The signal flips scale the mean by at least 0.99². Hence the net gain exceeds 0.92. The two-axis SBC3 estimator with cutoff 0.82 and 12000 standard plus 88000 unknown trials has worst squared risk below 62 per million.

Without the auxiliary record, the two conditional phase arcs have separation at least G=3(2b_*−a)−0.01 and overall extent below π. Pair their conditional samples as in SBC1, now with weights p,1−p. Each weighted phasor sum has squared modulus at most cos²(G/2)+(2p−1)², hence so does their average by convexity. Even granting perfect signal preservation and exact attenuation knowledge, the same prior bound as SBC3 gives worst risk above 71 per million for all adaptive per-shot signal POVMs after the compulsory coupling. See the [rational certificate](checks/). This comparator cannot simply disable the coupling. Disabling it would eliminate the reason for the extra counter.

## SCI3 · NO-GO · A classical explanation of the flag

For the stored design, sample (n_e,n_o) classically from the joint occupation diagonal before interaction. Apply its classical conditional phase to the signal and report the noisy even bit. This reproduces every subsequent signal POVM jointly with that bit, including adaptive repetitions. Indeed the gate and the bit effects are diagonal there and tracing the registers deletes all off-diagonals. Thus the advantage does not witness quantum bath coherence.

A stronger control applies to every fixed bath measurement of DSE2. A classical flag sampled independently of the signal, followed by a random rail phase conditional on that flag, simulates the entire unnormalized signal instrument if and only if p_j=q_j for each word in DSE2 notation. Necessity follows on the empty and occupied rail inputs. For sufficiency, choose weight p_j and conditional mean unit phasor d_j/p_j, possible by Cauchy–Schwarz using a mixture of opposite phases along its argument. Omit zero weights. The two diagonal blocks and the cross block then agree exactly.

Even if p_j differs from q_j, the disk parity records alone still have a classical phase simulation. Use weights (p_j+q_j)/2 and mean phasors 2d_j/(p_j+q_j). Their moduli are at most one and DBR1 gives equality of the entire observed law. This argument allows arbitrary correlated flags, and leaves open more restrictive classical models or tests requiring common assignments across incompatible settings.

## Next dependency

Separate a signal-dependent flag from an independent random phase by changing the measured observables. Then ask whether several incompatible settings exclude a common classical model under the same continuum and cost assumptions. The projected apparatus alone cannot do so. The stored source, interaction strengths, detector speed and feasibility of the dephasing budget remain unvalidated.
