# Five density phases with a deliberately idle orbital
## Record check
[Sources](bibliography/), [routing](../phase-2698-eight-phases/LAW.md), [in-gate exposure](../phase-2714-conversion-dephasing/LAW.md). Reopen GD2714E by retaining the original first orbital and charging the resulting one-survivor pedestal.

## IP2715A · CONDITIONAL · Noise location
Keep GD2714's 100000-slot matched pilot and full-mask comparator. During conversion require the implemented Hamiltonian to commute with n₅ at every instant. Permit arbitrary integrated occupation dephasing on 5 plus common GD2714 noise of exposure ≤.06 on orbitals orthogonal to 5. Retain the .2 endpoint unitary tolerance on the new design. Both extra registers begin empty. All six orbitals remain exposed to the later hidden storage twirl, including 5. This is a known localized in-gate fault, not an arbitrary unknown one.

## IP2715B · PROVED · Delete the first three swaps
Use EP2698B's notation. Leave 1∧i in place. For each cyclic triple (i,j,k) in (2,3,4) swap k and 6 conditioned on j. On 1∧i any enabled swap sees both targets empty. On j∧k only the edge directed from j to k acts, sending it to j∧6. No subsequent control is occupied except the already used j. The same controlled cycle W from EP2698B sends x_i j∧6 to 6∧i. A Hadamard on 1,6 separates the two signs into ports 1 and 6. No operation touches 5, so the state stays in the n₅=0 block even with the specified other noise. Dephasing on 5 contributes exactly zero to the generator there.

The cost is three π density phases and two cycle phases ±2π/3, total absolute area 13π/3. If only positive phases are available, replace −2π/3 by 4π/3 since occupations are projections, giving 5π. There are at most ten passive pulses under GD2714F's convention. No assertion of minimum gate count.

## IP2715C · PROVED · The price of using port one
In the ideal attenuated comparison the two-survivor signal still reaches exactly one port. On single survivors the three conditioned swaps and controlled cycle are identity except the uncompensated phase on the empty sixth mode. Only a survivor on 1 enters the Hadamard, giving one counted occupation. The one-survivor state is uniform since the initial one-body matrix is I/2 and loss common. Thus the additional expected sum is B=2t(1−t)/4 at t=.912. It carries no phase slope. For each basis input with one designed output count, the .2 norm error increases the sum by at most .04 using the wrong-space probability. For designed zero it increases the sum by at most .08. Hence replacing the old pre-storage sum bound by t²+B+.08 is safe. The mean number and port difference bounds of EC2713C and GD2714C still apply.

## IP2715D · PROVED · Noisy separation
The active reflection probability is ≤.03 by GD2714B. With g=5/7 the response modulus y is at least g(.92−1.92·.03)=.616 and at most g. The signed error bound E=.004 from GD2714C is unchanged. With η=.012 the variance of either block is bounded by
4[η(g(t²+B+.08)+8(t+.12)/42+.021+.06)+.0002]/[50000(t²η)²]<.00939.
This charges the single-survivor population, both passive errors and a worst-case sum of two on reflection histories. The GD2714D derivative bound remains negative with this variance. Substitution of .616 gives worst risk below .00945 versus the [oracle lower bound](../phase-2700-loader-stability/LAW.md) .0094887879. The charged pedestal permits a shorter circuit at the cost of a smaller certified active exposure than .08.

## IP2715E · NO-GO · A different vulnerable port
If the localized fault instead acts on 6 throughout the controlled cycle after the three swaps, 1∧i and j∧6 differ in n₆. The controlled cycle including its passive basis changes commutes with n₆. The ideal complementary difference is therefore suppressed by exp(−A) exactly as in GD2714E. At exposure 12 the same aperture contraction and two-mask overlap argument gives worst risk ≥.0097336, above the explicit LT2706D oracle upper bound .009716. This counterexample is outside A's active-noise budget. It rules out protection against every localized strong fault by this fixed routing.

## IP2715F · CONDITIONAL · Electronic scale test
[MacQuarrie et al.](bibliography/) use an interaction g_cap(I−Z)⊗(I−Z)/4, exactly a density projector in their logical charge basis. The reported g_cap/h values 15.3 and 28 GHz refer to different tunings. Their 74 ps conditional rotation is explicitly qualified by control-qubit dephasing. The fitted Ramsey envelope is Gaussian, so identifying its inhomogeneous time with the inverse Markov rate would be unjustified.

If a serial device could supply an isolated switchable density term capped at angular rate 2πf, positive-only area 5π requires D≥5/(2f). At f=28 GHz this is 89.29 ps rounded, and at 15.3 GHz it is 163.40 ps. The active certificate ΓD≤.06 would require inverse total active rate at least 1.488 ns and 2.723 ns respectively (rounded down). These necessary values exclude passive durations and slew. For raised-cosine pulses of peak 2πf the area-only times double. Ten passive operations and any idle time must be added. Neither tunability over the six-mode basis nor satisfaction of the noise certificate follows from the reported two-qubit experiment.

## IP2715G · NUMERICAL · Controls
[Exact checks](checks/control.py), [output](experiments/control.txt). No device fitting.
