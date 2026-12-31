# CLOSED · A randomized four-counter audit with unequal efficiencies

## Record check

[773](../phase-773-loss-witness/FINAL-MEMO.md) assumes equal detectors and perfect axes. Keep its incident endpoint and all-trial score. Add independent physical output swaps and a common random basis transformation. [Search limits](bibliography/README.md), [exact group and tail check](checks/twirl.py), [receipt](experiments/twirl.txt). The tolerance boxes were chosen in analysis. No observations or priority claim.

## SYA1 · PROVED · Device symmetries and null bounds

Each trial first selects a fixed orthonormal pair of modes per arm, before any choices. Other modes are ignored. For the Gaussian null permit any continuum input in the convex Gaussian hull, including pairing and arbitrary occupation outside the four modes. Restriction preserves this hull as in LAW1. The selected subspace can drift between trials independently of fresh choices. There must be no subsequent setting-dependent coupling to outside modes.

In the basis of LAW1 choose a uniform proper signed permutation of the three Bloch coordinates and implement its qubit rotation U on the left and conjugate U* on the right. This is a shared pre-rotation independent of the subsequent private axes. The 24 rotations are realizable by products of quarter-turns of coordinate axes, with irrelevant global phases. Allow operator-norm error ζ per local rotation up to phase, unitary within the selected modes. Following the rotation use any two fixed unit Bloch axes on each arm with private independent fair setting bits. These axes, including their errors, are fixed before the shared rotation is chosen. Measure both output occupations locally.

Independently on each arm physically interchange detector assignments with probability one half, then undo the labels in the record. The two detection efficiencies on arm j may be arbitrary in [0,1] subject only to their mean q_j in [.09,Q]. Assume independent Bernoulli detection conditional on efficiencies and occupations, no dark counts, reliable assignment switches and no response to the choices except through routing. Condition on efficiencies and their common causes before choice. The Gaussian null must hold conditionally. For any ideal local bits the expected corrected difference is q_j times their difference. In the joint singles sector the product is nonzero with probability q_A q_B independent of the ideal labels. A double occupancy has zero expected difference. These facts require swapping before loss.

Use T=(−1)^(xy) a b as in LAW1. In the single-single sector let S denote its setting-averaged operator before thinning and pre-rotation. It has trace zero and norm at most one by triangle inequality, and vanishes in all other sectors. Put F=|Φ+⟩⟨Φ+| and s=Tr(F S). Conjugate the right Bloch axes by transposition (reverse the Y coordinate), writing them as b₀,b₁ and the left axes as a₀,a₁. Then

    s=[a₀·(b₀+b₁)+a₁·(b₀−b₁)]/4,    |s|≤1/√2

by Cauchy–Schwarz. Averaging the ideal conjugate rotations gives s(4F−I)/3 on joint singles. Indeed the sign average removes off-diagonal Pauli coefficients in the transposed convention, and the permutations replace the diagonal by its average. The sum of the three matched Pauli products is 4F−I. The exact check verifies the second moments of all 24 signed permutations.

For s≥0, the expectation in a Gaussian mixture is at most s/2: the joint-singles weight dominates the Bell fidelity, which is at most 1/2 by [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md). For s<0 it is at most |s|/3 by positivity. The two imperfect rotations change the expectation by at most 4ζ by telescoping both unitaries and their adjoints on joint singles. Thus the Gaussian null gives

    E T ≤ b_G=Q²(1/(2√2)+4ζ).

For the local classical null of LAW1 allow dependence on the shared rotation, but fix the local total occupation independently of the private axis and keep the output switches independent of the hidden table. On joint singles the CHSH bound gives E T≤q_A q_B/2 and E T²=q_A q_B. Otherwise E T=0. Thus E(T−T²/2)≤0. Both inequalities hold conditional on the past. Use the two LAW1 products with b_G replacing b₀, multipliers .135 and .20 respectively, and require both products ≥20. Each corresponding null has false rejection probability at most .05 by the same conditional first-moment argument. No support promise enters either null.

## SYA2 · CONDITIONAL · Power on the phase-771 positive endpoint

Assume the intended Bell state in the true mode pairs. For each side let the overlap matrix into the selected pair differ from identity by at most l in operator norm in the prescribed phase convention. The projected joint vector differs from Φ+ by at most 2l by contraction and telescoping, and its squared norm is at least h=(1−l)^4 by the two least singular values. Conditional on both particles being selected, Bell infidelity is therefore at most 4l²/h. These projections calculate power only. The test retains all trials.

Suppose each nominal analysis axis differs from its LAW1 direction by Euclidean chord at most α. Put c₀,c₁=(b₀±b₁)/√2. The orthogonal change from the two b vectors to the two c vectors preserves aggregate squared error. Since ideal c vectors equal the ideal a vectors, Σ||a_j−c_j||²≤8α². Expanding squares gives s≥(1−2α²)/√2. Thus the mean sign conditional on a nonzero score is at least

    t=(1−2α²)(1−16l²/(3h))/√2 −4ζ.

Detection of both selected particles has probability at least .09² h. For the two designs below t>0. Apply LAW2's inverse-square-root moment argument with positive sign probability at least (1+t)/2, this lower detection probability, and b_G. The rational program bounds the sum of the two failure probabilities at 100000 fresh trials.

| Q | α | l | ζ | Joint power above |
|---|---|---|---|---|
| .10 | .10 | .02 | .001 | .979 |
| .11 | .02 | .001 | .0001 | .944 |

The detector means must be bounded before selecting the design. An arm with efficiencies zero and .20 is allowed in the first box. A completely absent detector does not remove the requirement for two routed outputs. These are sufficient specifications, not a characterization of actual devices or a joint 100000-shot estimation and witness campaign.

## SYA3 · NO-GO · The switches are substantive

Without physical swaps, fill all four selected modes (a Slater determinant) and let each positive port have efficiency .20 and each negative port zero. The detector means are .10. Both ideal outputs are occupied on each side in every basis. The expected score is .20²/2=.02, exceeding b_G for the first design. This refutes that Gaussian score bound for the unswitched device, not necessarily the intersection test. A software relabeling that restores the same assignments cannot fix the loss.

Without the shared rotations or a control on the underlying axes, take both settings equal to Z on both sides and the product state |00⟩. With mean efficiencies .10 the expected score is .005, again exceeding the first Gaussian bound. This example retains swaps but drops the unrestricted-axis symmetrization. The setting-dependent hidden-loss simulation of LAW3 remains outside the controlled null. Independent validation of switches, shared rotations and low false-click rates remains open.

Next determine the minimum trusted rotation resource or account for false clicks and switch imperfections with a paid calibration budget.
