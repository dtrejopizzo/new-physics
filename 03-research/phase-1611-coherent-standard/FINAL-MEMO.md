# CLOSED · Coherent single-pass standards and imperfect Bell devices
## Record check
[Screen](bibliography/). Reopen [1610](../phase-1610-joint-score/FINAL-MEMO.md) with a different pilot resource and the oracle version of its converse. Pilot choice, nominal weights, fault tolerances and budgets are post-design. Interference and local randomization are background techniques. Priority OPEN.

## CS1611A · PROVED · Calibrate the relative phase at the capture port
Use the two-disk source, filled continuum and common channels of 1610 A at T=.080 and [1609 A](../phase-1609-shared-standard/FINAL-MEMO.md) at T=.110 separately. On each box t lies within .0005 of T, d=.999−t−x and 0≤h≤x≤.0001. Relative phases are chosen so the detected row on the affected rail has amplitudes √t and √d on the incident packet and initial dot respectively before inserting the unknown phase on the packet. The same fixed phase affects signals and pilots, and relative control phases are known.

On each pilot prepare one electron in the coherent superposition of those two input modes, with equal probabilities, chosen phase β and a fair random sign ε. The packet and initial dot are distinct CAR inputs in the passive row of 1586 B. This replaces their independent preparation only on pilot shots. A number-preserving two-mode rotation with angle π/4 prepares this from one occupied input provided a coherent splitter and storage path exist before injection. Require a real coherence factor ν in [.998,1], stable across settings. The single-particle density matrix has diagonal halves and off-diagonal magnitude ν/2. Its eigenvalues (1±ν)/2 certify admissibility. Keep the spectator complement independent and the other ports idle or in fixed independent states.

The affected rail's count probability is h+(t+d)/2+ε ν√(td) cos(φ−β) by the one-body expansion. Let the recorded bit Y have false-positive and false-negative probabilities each ≤.005, fixed independently of sign and angle; write their sum as f. Then ε(2Y−1) has mean a cos(φ−β) and second moment one, where a=2(1−f)ν√(td). Randomization removes both the spectator offset and detector offset. This assumes stable phase control across a packet and a stored dot. If that coherence is erased the displayed count law loses all φ dependence.

Use 600 pilots on each initial axis and 5400 on the estimated quadrature. Apply the wedge and moment proof of 1610 A with variance ceiling one, absolute centered bound two, and rate

    λ=600 a₀²(7/11)²/[2(1+2a₀/3)].

Divide the fine mean by P. At T=.080 use (a₀,P,δ)=(.530,.540,.020); at T=.110 use (.615,.622,.012). The [boxes](checks/local.py) verify a≥a₀ and |a/P−1|≤δ. Thus phase chord risk is ≤1/(5400P²)+M₃/18+2δ²M₁ with M from 1610 A at this rate. These costs do not assume multipass access or noiseless phase inference.

## CS1611B · PROVED · Randomizing preparation and readout errors
In the one-electron-per-side sector let the fixed raw load have fidelity 1−e_L (expectation of the target Bell projector). Let the raw four-outcome analyzer within the surviving single-single sector have average error e_M on equally likely Bell inputs. Require reliable sector flags, no charge leakage of the prepared load, independent stationary faults and accurate local rotations. No assumption that the raw errors are diagonal is required.

Use a canonical Bell basis first. Independent uniform application of the commuting bilateral Pauli generators XX and ZZ and their products removes all Bell off-diagonals, since distinct basis vectors differ in a character. The canonical target is Φ⁺. Local U⊗conjugate(U) fixes it and permutes the three remaining Bell projectors as conjugation permutes the Pauli axes up to signs, using the representation (A⊗I)Φ⁺. The Hadamard and quarter phase gates generate all axis permutations by the X,Z and X,Y transpositions. Uniform such permutations leave the average load

    (1−l) Π_target + l I/4,   l=4e_L/3.

For readout precede the fixed analyzer by a fresh random basis permutation and invert the label classically, with the same independent dephasing randomization first. A local Pauli also translates any Bell label to any other, so this group is transitive on ordered distinct pairs. The averaged confusion matrix has correct probability 1−e_M and each off-diagonal e_M/3. Equivalently replace the output by a uniform label with probability m=4e_M/3. These local operations conserve side charges. The desired two complementary word-pair phases of 1604 are obtained from the canonical basis by local rail phases whose sum and difference give the two requested phases, and local swaps select the target. The randomization choices are discarded. Analyzer rotations act after capture, before charge measurement, and do not change the other sector probabilities.

For both l and m independently allow [0,.002] at T=.080 and [0,.001] at T=.110. In terms of the two raw error probabilities these caps are .0015 and .00075 respectively. Errors in the auxiliary rotations are outside these tolerances unless absorbed in the stipulated fixed raw devices.

## CS1611C · PROVED · Finite separation against a calibrated oracle
Use 93400 independent signal shots with the ideal nominal score of [1604 A–C](../phase-1604-finite-bell-risk/FINAL-MEMO.md) at each T, multiplied by .988 as in 1610 A. For the actual row triple (q,C,E) of 1604 A, first attenuate C by 1−l in all rows. In Bell rows replace q by (1−l)q+l p²/4. E is unchanged. Indeed the maximally mixed load removes its correlation tensor, leaving the incident t²R contribution intact. Next replace the Bell triples by their mixture with (p²/4,(1−l)k²/4,0) at weight m, since the analyzer averages the total probability of that sector over four labels. Charge rows outside this sector are unaffected by analyzer mixing. Here p is the central single-side one-charge mass and k=td. These substitutions preserve the sign and coordinate symmetries required by 1604 C. Apply the risk expression of 1610 A with 93400 in place of 85600 and the phase bound of A. Projection to the product of disks cannot increase loss.

For the converse grant true φ,t,x,h and perfect measurements, all 100000 slots available for signals and arbitrary independent external calibration. Fix φ=0 and t=T−.0005 for a lower bound. Known standards carry no information on the unknown disk coordinates given these nuisances. Any adaptive classical pilot records can be generated for free and any independent auxiliary measurement state on a signal shot absorbed into its arbitrary POVM. Use 1610 B–C with zero phase column and the four-dimensional prior only. The separable signal loader can choose arbitrary separable one-electron-per-side dot states and arbitrary joint measurements on the returned modes per shot with classical feedback. It cannot coherently mix the unknown input with a standard before the specified channel, retain a purification of the load, access discarded ports or store quantum information across shots. These restrictions matter. The oracle dominates arbitrary calibration choices within this contract.

## CS1611D · NUMERICAL · Certified total squared disk risks
[Output](experiments/local.txt) uses the same 40 by 10 gain and aperture boxes as 1610 and rational endpoint checks including the two fault intervals. Both rows charge 6600 pilots and 93400 signals to the Bell strategy.

| Nominal t | Bell upper | Separable oracle lower |
|---|---:|---:|
| .080 | < .02305 | > .02335 |
| .110 | < .01205 | > .01233 |

At .110 the different pilot resolves the comparison only with the added coherence resource. It does not settle the original empty-dot standard there. These are theoretical worst-risk bounds with 99.9 percent pre-analyzer efficiency, not measured device performance or a macroscopic gain. The critical physical question is whether a positive-band source and a dot can share the specified pilot coherence through a causal preparation stage without an unpriced stable reference. All gates OPEN.
