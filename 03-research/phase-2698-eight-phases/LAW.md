# Direct density routing and common coherent errors
## Record check
[Sources](bibliography/), [FG2697](../phase-2697-finite-click-gap/LAW.md), [controlled gates](../phase-2692-complement-rotations/LAW.md). Reopen FG2697C by replacing generic elimination and using a single static receiver. Priority pending.

## EP2698A · CONDITIONAL · Access
Keep FG2697 parameters, two vacuum registers and slot budget. Require the same imperfect six-mode unitary throughout, at operator distance ≤.2 from the design, independent of settings. Allow exact source quadrature rotation by −π/2 in addition to random sign reversal. This is a phase shift on orbital one since each complement swaps its occupancy (choose the sign to implement the stated coordinate rotation). It commutes with planar drift. Grant Q the same choice. Its eligibility and angular Fisher proof are unchanged by orthogonal input rotations. The tolerance improvement below is for static errors, not independent arbitrary unitary changes.

## EP2698B · PROVED · Routing
Write i in {2,3,4}, j its cyclic successor and k the next. The input pairs are A_i=1∧i and B_i=j∧k with oriented wedge convention. X A_i=x_i B_i, |x_i|=1 by [CD2678B](../phase-2678-complement-disk/LAW.md). First swap 1 and 5 conditioned on i for each i. Each A_i becomes 5∧i and each B_i is untouched. Then swap k and 6 conditioned on j for each i. Each B_i becomes j∧6: before its swap only its oriented cycle edge can act, and afterwards no other edge uses that control. The A images stay fixed. On the two-particle sector each controlled swap costs one π density phase on the control and the antisymmetric target orbital, by diagonalizing the swap.

Conditioned on 6, apply the monomial unitary W sending j to −conj(x_i)i on the three labels. Thus x_i B_i becomes 6∧i. Write W=λV with λ an eigenvalue. V has eigenvalues 1 and the two primitive cube roots since W is a weighted three-cycle. Implement λ by a passive phase on 6 and V in its eigenbasis by two controlled density phases ±2π/3. Finally a passive Hadamard on 5,6 maps the positive and negative X eigenvectors to the two respective ports. Below two particles neither port is populated from signal-only inputs. The count is eight density phases with absolute angle sum 22π/3, plus passive operations. No optimality claim.

## EP2698C · PROVED · Common response
For the ideal full-line input with both particles surviving but actual gates, let D=n₅−n₆. Its mean is affine with row slope l on the unit disk. Since |D|≤1, |l|≤1. On X eigenstates the designed output has D=±1. Projecting the actual output outside the corresponding eigenspace gives norm ≤.2 for each pure eigenvector, hence wrong-space probability ≤.04, including by mixing. Thus l₁≥1−2·.04=.92 by antipodal subtraction. Likewise n₅+n₆ has expectation at most 1+.04 on the entire surviving signal subspace (the designed image has exactly one port occupied), and ≤.08 below two particles. Averaging over survival gives the safe bound τ²+.08 throughout.

## EP2698D · PROVED · Effective calibration
Use FG2697C's signed vector statistic with the second axis obtained by rotating the input by −π/2. Before aperture and false-click errors, the two mean rows after dividing by q are (l₁,l₂) and (−l₂,l₁) applied to the drifted vector. Indeed only the both-survive term has slope and the sign removes offsets. This is one common complex scalar of modulus in [.92,1]. Its unknown phase cancels from the cross moment.

By CO2696D the aperture trace error is ≤.000121 also after the actual unitary. Antipodal subtraction and the two independent OR offsets as in FG2697C add relative vector error at most √2(.000121+.0002)/τ²<.00051. Both block means therefore differ from their inputs times the common scalar and central rotation by ≤.051 times input magnitude. Their norms are ≤.101 by averaging rotations before adding aperture and OR errors. Each block variance is ≤V=.0083 by
4[η(τ²+.08+.000121)+.0002]/(50000 q²).
This deliberately permits population outside the fixed-number sectors.

## EP2698E · PROVED · Risk
The bias of the cross moment relative to v is at most b(1−.92²+2·.051+.051²)<.026. The independent block variance proof of FG2697D still applies. Shrink by .3 and project as there. The risk is at most
(.07+.3·.026)²+.09(2·.101²V+V²)/.01 < .0083
against the same oracle lower bound .008556. This does not imply the previous tighter risk guarantee at the larger error.

## EP2698F · CONDITIONAL · Pulse specification
For exact passive operations and only density area errors, eight absolute angle errors ≤.025 radians each suffice by telescoping, since a projection phase changes by at most its angle error. More generally if each physical Hamiltonian on this finite register has integrated operator error divided by ħ at most its assigned budget, variation of the relative propagator and unitary invariance give the same sum bound, including passive stages. For a single serial density coupling bounded in angular frequency by g, the specified principal pulse areas require duration at least 22π/(3g) excluding passive stages. This is a control requirement. No device bandwidth, leakage to external modes or experimental feasibility is certified.

## EP2698G · NUMERICAL · Controls
[Script](checks/control.py), [output](experiments/control.txt). Exact oriented label routing and rational risk bounds. No hardware simulation.
