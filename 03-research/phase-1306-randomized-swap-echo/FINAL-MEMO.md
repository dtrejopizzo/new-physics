# CLOSED · Finite exchanges inside the parity gate

## Record check

[Coverage](bibliography/). PE1305D charged arbitrary permutation logarithms serially and used a linear norm bound through switches. Here the two arrays move asynchronously, the paths are known, and hopping signs are independently randomized. Constants chosen during analysis. All results DERIVED. Units below are angular generator units with ℏ absorbed.

## RE1306A · PROVED · A quadratic switch error

For one disjoint rail pair let X be fermionic hopping with unit real matrix element, Z the occupation difference and N the sum. Drive by σu(t)X for duration d, with a private fair sign σ, symmetric nonnegative envelope and area π/2. Static line offsets are μN+ΔZ, with μ the pair mean and Δ half the difference. N commutes with both terms. The ideal exchange is monomial on one-particle modes with hopping phase −iσ. It fixes vacuum and double occupation. All phases are tracked by second quantization.

Remove the ideal pulse and μN exactly. In the single sector the interaction-picture perturbation is Δ times

Z cos(2a(t)) + σY sin(2a(t)),   a(t)=∫₀ᵗ u(s)ds,

with the Pauli convention [X,Z]=−2iY. It vanishes on the other sectors. Since a(d−t)=π/2−a(t), the Z integral vanishes. The Y term averages to zero by the private sign. This remains true after any fixed conjugation independent of the current sign.

For arbitrary states including spectators, the trace norm of the averaged output difference from the ideal corrected pulse is at most 2d²Δ². Indeed substitute the integral commutator equation once into itself. The first-order term averages to zero. The double integral over the ordered triangle has integrand norm ≤4Δ² since the exact evolving state has trace norm one. This is nonasymptotic. The cancellation is in the corrected average, not each run. Without sign randomization the sine integral is positive for a continuous nontrivial traversal, so a first-order coherent term generally remains.

## RE1306B · PROVED · Whole-array cancellation

Let P be the wall duration of parity extraction, including switches. For each array n=6,16, finish n layers at times kP/n, k=1,...,n. Each layer takes the same d<P/16. On the ring of physical sites indexed from zero, layer k sends j to j+(−1)^(k−1+j) modulo n by simultaneous disjoint swaps. Each logical path moves one site per layer in the direction fixed by its initial parity. Every path visits every site once and returns. The pointer is one electron on sixteen paths. The register can occupy any subset of six.

During each array's idle portions its offset accumulates for P/n−d on each site per logical path. Under the ideal mean-offset switch of A each path receives d/2 on either endpoint of each traversed edge. Thus total exposure is P/n per site for every path even at finite d. Each array's offsets become a scalar on fixed particle number. These statements concern offsets static during the gate. Overlaps of exchanges on different arrays are harmless since their even operators commute. During any exchange turn the parity interaction off. In the remaining gaps conjugate CP1304A's diagonal area H by the current permutations so the logical areas sum to H. Tracked phases commute with H. At return, absorb the inverse accumulated hopping phases into the columns of the two final mixers. These phases are known from the random seed before the run, with no detector feedback.

For the noisy evolution use the interaction picture of this entire ideal mean-offset sequence. In a stretch without parity interaction the disjoint arrays factorize, so overlapping exchanges can be ordered as separate pair errors in their respective ideal frames. Each pair error has the form in A conjugated by the ideal prefix, which may depend on earlier signs but not its own. Earlier diagonal parity operations do not change the norm bound. The final ideal corrected circuit is independent of the signs. Remove errors from last to first, averaging the last remaining sign conditionally on all earlier ones. Contractivity and the triangle inequality then sum the bounds in A. This requires fresh signs independent of offsets and no uncontrolled sign-dependent changes to the circuit.

There are 18 register swaps and 128 pointer swaps. For a norm-one score the response error is at most 2d² Σ EΔ² over all swaps. No independence of offsets across pairs is required. With independent Gaussian lines of variance 2/T₂*² as in PE1305B, EΔ²=1/T₂*². For separate register and pointer scales T_R,T_P the bound is

36(d/T_R)² + 256(d/T_P)².

This is also an operator error for the effective signed or complex score: for non-Hermitian scores apply the same proof to arbitrary off-diagonal input trace-class operators of trace norm one. Unitary conjugation preserves that norm, and the commutator estimate is unchanged. The global number phases cancel within each sector. For a number-diagonal final observable the sector bounds suffice. The control estimate is for the averaged instrument; independent fresh randomization is needed for its use in CP1304B.

## RE1306C · PROVED · A finite-slope schedule

Use CP1304D's illustrative M T₀=12000 and J T₀²=10⁸. Set P=.014T₀ and d=.00065T₀. All pulses start and end at zero, with Lipschitz envelopes and slope caps almost everywhere. In an exchange layer the sum of signed hopping terms has norm ≤3 on the six register modes and ≤1 on the single pointer electron, since the eight pointer edges are a direct sum there. Use the same duration and shape even when starts differ. A peak M/4 and slope J/4 per envelope suffice at overlaps. The integral of min(M/4,Jt/4,J(d−t)/4) is (M/4)(d−M/J)≥π/2, so scale it down to the target area.

The sixteen pointer idle gaps each last .000225T₀. At least eight whole gaps are free of register switches as verified by exact interval arithmetic. Put H/8 in each of the first eight free gaps by a sine-squared pulse. Peak and derivative are bounded by 2B/t and 2πB/t² with B=π/4 and t the gap duration. Both fit. No instantaneous change of a nonzero coupling is needed.

For each of the other stages use scaled trapezoids with capacities M(t−M/J) for t≥2M/J. Two mask slots of .00140T₀ each cover 24π/5+.12 apiece, pointer initialization of .00039T₀ covers π, and simultaneous final transforms of .00197T₀ cover 7π including the compiled phase corrections. Their logarithms are chosen separately for each seed. With T_extra≤.00120T₀ the sum including P is .02036T₀< T₀/49. This fits the 98000-run deadline with a tighter extra-latency requirement than CP1304D. It assumes parallel disjoint couplings, reprogrammable diagonal interactions in the gaps and no further latency outside T_extra. It does not establish a hardware value for T_extra.

## RE1306D · PROVED · Joint conditions and stress limit

If both T_R,T_P≥250d the exchange error is ≤.004672. An additional integrated generator error ≤.001 outside the modeled offsets costs at most .002 on the score. At matched transfer s≥.999 the resulting gain is at least s³−.006672>.99. With stable exogenous laws, fixed mask tables and the CP1304B phase-line bounds, the effective gain is constant across science and calibration and has modulus ≥.99(1−.02²/2)^12>.985. The CP1304C risk certificate then applies. Time-varying laws still require the original interleaved mismatch control. The additional error budget must include unprotected noise during initialization, masks and final transforms. No protection of those stages has been assumed in the exchange proof.

For the illustrative 100 ps coherence scale on both arrays the sufficient condition requires d≤.4 ps, hence P≤112/13 ps for this schedule. Setting P=74 ps instead requires both scales to exceed 858 ps (859 ps suffices) under this sufficient test. The reported 74 ps rotation and 80±20 ps idle measurement in [PE1305A](../phase-1305-parity-echo/FINAL-MEMO.md) were different operations, not measurements of these arrays. The new design fits the dimensionless clock but does not certify that experimental point. Failure of the sufficient condition does not give a no-go. The earlier 2 fs example used a different linear estimate and a noiseless pointer, so their ratio is not a measured speedup.

## OPEN

Protect the non-diagonal final transforms, examine correlated sign errors and determine a common laboratory budget for capture, gain and switching. Priority and hardware validation remain open.
