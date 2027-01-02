# How much dephasing can overlap early conversion?
## Record check
[Sources](bibliography/), [EC2713](../phase-2713-early-conversion/LAW.md), [routing](../phase-2698-eight-phases/LAW.md), [tagged comparator](../phase-2706-loss-tags/LAW.md). Reopen EC2713F with a specified time-dependent generator. Priority pending.

## GD2714A · CONDITIONAL · Contract
Keep EC2713 with its complete hidden storage twirl, all error budgets and the same estimator. During conversion only, after the phase switch and before passive storage encoding, add to the common six-mode Hamiltonian evolution the generator
Σ_j γ_j(s)[P_j ρ P_j+(I−P_j)ρ(I−P_j)−ρ],
where P_j(s) are orbital occupation projections, rates nonnegative, total exposure A=∫Σ_j γ_j(s) ds finite. Assume piecewise continuous drives and a finite sum. The channel is repeated independently with identical profiles across slots, independent of settings. Without this added generator the propagator ends within .2 in operator norm of the designed gate. The convention gives off-diagonal decay exp(−A) for one fixed commuting projection. A is not an error probability.

## GD2714B · PROVED · Noncommuting noise
For R_j=I−2P_j the bracket is (R_j ρ R_j−ρ)/2. In the interaction picture, multiply the density by exp(∫Σγ_j/2) and iterate its integral equation. The ordered k-fold reflection conjugations have total weight (A/2)^k/k! before undoing the multiplier, by symmetry of the scalar rate product. The absolutely convergent series therefore gives the no-reflection propagator with weight exp(−A/2) and a mixture of unitaries otherwise, even for noncommuting drives. At A≤.08 the latter weight p≤.04.

The first signed port slope before storage is at least .92(1−p)−p by EP2698C and the norm-one difference observable. The whole row has norm at most one by positivity on the physical unit disk. The same row applies in both quadratures since the switch precedes this channel. After ideal passive averaging its modulus y satisfies .602≤y≤5/7 by EC2713B. This step would not follow from unrelated adversarial gate errors in the two blocks.

## GD2714C · PROVED · Perturbation budget
In the two-survivor sector each signed input eigenstate has output mean particle count at most 2.24+4p≤2.4 by EC2713C on the no-reflection path and the absolute six-mode cap on the rest. Thus passive matrix errors cost ≤4·.001·2.4=.0096 in slope. With switch, OR and state errors the vector mean discrepancy is bounded by
√2[(.0096+.005+.0002)b+.0011/t²]<E=.004
at b=.1, t=.912. Constant offsets still cancel under the independent sign. For the sum of occupations take H from EC2713D on the no-reflection path and two otherwise. Hence total block variance is ≤4[η(H+.08)+.0002]/[50000(t²η)²]<V=.00931 at η=.012. This accounts for randomness in the reflection history, not just the conditional variance.

## GD2714D · PROVED · Common modulus comparison
In EC2713E retain the same y in both terms. After projection the worst risk is bounded by
F(y)=.01−.4[.995 y² b²−2ybE−E²]+4[(yb+E)²+V]².
The worst radius is b since 1−.4·.995 y²>0. The derivative is
−.8·.995 b²y+.8bE+16b(yb+E)[(yb+E)²+V].
Using .602 in the negative term and 5/7 in the positive terms gives a strictly negative upper bound. Thus risk ≤F(.602)<.009479 against the full-mask free-orientation lower bound .0094887879. This is a sufficient exposure window, not an optimized threshold.

## GD2714E · PROVED · A vulnerable interval
Take nominal gates and nominal loading. During the second three controlled swaps and the controlled cycle of EP2698B, apply dephasing only on orbital 5. Choose the passive decompositions confined to the target subspaces, leaving 5 untouched. All these intermediate Hamiltonians commute with n₅. Immediately after the first three swaps each complementary coherence joins 5∧i to j∧k. Thus exactly exp(−A) of the ideal disk difference survives this segment, even before the final Hadamard. This choice is independent of all private settings and requires no alignment to the later hidden axis.

For the actual finite aperture use the unrounded tail δ≤64π²/4300² and [HP2684C](../phase-2684-heralded-pairs/LAW.md). The trace norm discrepancy at physical unit antipodes is ≤3δ/(1−δ)<.000104 per state before switching. This uses the scalar one-body matrix throughout the unit disk and nominal loader contraction. The trace distance between radius-b antipodes after the noisy segment is therefore at most b[exp(−A)+.000104] by affinity, dropping the extra attenuation factor for safety.

## GD2714F · NO-GO · Large exposure and clock
At A≥12, exp(−A)<.000007. Even granting both independent detector masks, the per-slot total variation is at most 2η times the preceding trace distance: if neither mask survives, there is no state-dependent report. For equal histories the bound holds also with adaptive phase choices and pilots. Sequential total variation is bounded by summing these conditional differences, by telescoping the record laws. The common part of the antipodal laws therefore gives worst squared risk at least
b²[1−100000·2η b(.000104+.000007)]>.009716
by averaging the two endpoint losses. The explicit LT2706D quadratic orientation oracle is below .009716. This excludes a uniform win with the same gate ordering under that enlarged noise budget. It does not cover a different synthesis or monitoring the dephasing environment.

For constant total rate Γ, the small-exposure certificate requires ΓD_conv≤.08. The serial density-angle requirement D_conv≥22π/(3g_max) makes g_max/Γ≥22π/(3·.08) necessary to enter that certificate at Γ>0, even before charging passive stages. A sufficient serial clock under arbitrary passive matrix drives uses six swaps with two passive basis changes each, two passive changes for the cycle eigenbasis, one phase on 6 and one final Hadamard, at most 16 passive pulses and eight density pulses. With independent serial sinusoidal envelopes as in PL2699F and HC2703F, durations D_p,D_d for the respective peak and slew caps, 16D_p+8D_d suffices assuming no idle intervals and the stated aggregate no-noise unitary precision. No electronic rate or hardware feasibility is inferred.

## GD2714G · NUMERICAL · Controls
[Exact constants](checks/control.py), [output](experiments/control.txt). No sampling or laboratory estimates.
