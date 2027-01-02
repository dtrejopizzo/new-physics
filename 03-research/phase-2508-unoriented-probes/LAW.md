# A phase test without a trusted probe direction for soundness
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TD2507](../phase-2507-twirled-drive/LAW.md), [CT2500](../phase-2500-coherent-threshold/LAW.md). Revisit preparation mismatch using the complementary phase floor. The final cutoff uses the stronger power margin after a preliminary common bound gave only .038426 on the alternative.

## UP2508A · CONDITIONAL · Trust boundary
Keep TD2507's 100000 slots, four active modes per command, uniform losses, common additive mask, trusted source structure, and input-independent post-lift effect E_c. Each attempted active probe contains vacuum or one electron in the active four-space. The one-electron state may be arbitrary before drawing the private lift, including dependence on the requested label and command. Request the two labels fairly. Preserve AM2506B's command sampling. Allow lift probabilities in [(1−β)/12,(1+β)/12] with β=.03 conditional on command and preparation, with no dependence of E_c on the choice. Allow the realized lift to change the conditional event probability on any surviving one-electron input by at most ε=.0005 relative to the ideal lifted effect, with no change to number flags. For example, a one-particle unitary perturbation of operator norm ≤ε up to global phase suffices by the pure-state trace distance bound and convexity. Neither lift accuracy nor private randomness is certified by the probes.

## UP2508B · PROVED · The second phase floor
In the command coordinates of TD2507, P_c and Q_c have the same sharp minimum probability m=(2−√3)/4>.066 over vectors with all four moduli 1/2. CT2500B gives it for Q. For P use H=√3(2P−Id). An odd permutation reverses every ordered triangle product of H as in TD2507B, exactly the effect of H↦−H. Matching the first row by diagonal phases then matches every edge by the triangle identity. Thus a monomial unitary sends P to Q and preserves the flat vectors. Diagonal command corrections preserve the same conclusion. Both lower bounds extend by convexity to all phase mixtures.

## UP2508C · PROVED · What probes certify
For the ideal uniform average write the positive event effect as a_c P_c+(1−b_c)Q_c. Define
    r_c = 1−|1−a_c−b_c| = min(a_c+b_c,2−a_c−b_c).
For any two probe states the sum of wrong-label probabilities is at least the smaller eigenvalue of this effect plus the smaller eigenvalue of its complement, namely r_c. Vacuum always fails on empty masks. Weighting by actual lift probabilities preserves at least 1−β of each ideal nonnegative probability before subtracting ε. Hence with f the active failure rate and D the nonempty mask probability,
    f ≥ (1−D)((1−β) mean(r_c)/2−ε),    f ≥ 1−es−D.
Here e and s are capture times readout survival and storage survival respectively. With D≤.0002 and f≤.0016 this certifies mean(r_c)<.0044 and es≥.98. This measures separation up to a possible label swap for each command.

On every clean null input the ideal uniform complementary probability is at least m(a_c+1−b_c)≥m(1−r_c) by B, even when the classifier is reversed. Indeed for a_c+b_c≤1 the last factor is 1−a_c−b_c, and otherwise it is a_c+b_c−1. Retain only the clean mass as in TD2507D. With x=.02(1−.98²), p=4·.98^11/81, the full observed probability is bounded below by
    (1−β) .066 (1−mean(r_c))/((1+x)²(1+4x)) − ε − D/p > .0577.
No lower fidelity with a particular requested state enters.

## UP2508D · PROVED · Orientation for power
For power only assume that each loaded probe has at least half of its population in the requested subspace. It may be orthogonal to the requested basis vector. When a_c+b_c≤1, the sum of ideal wrong-label probabilities is at least a_c+b_c. When a_c+b_c>1, each is minimized at equal population under this restriction, giving sum at least one. Thus C's probe bound holds with r_c replaced by min(1,a_c+b_c), which dominates a_c. At TD2507's power margin f≤.000080 for every angle with error cosine ≥.956, mean(a_c)≤2(.000080/(1−D)+ε)/(1−β). The role of the orientation assumption is to select the correct interpretation of a low failure rate. It does not itself imply that rate.

Using e,s≥.98 and good phase calibration the alternative probability is at most
    (1+β)[1/2+(.0237−1/2)/(1+4x)+3·.02(1−.98²)+mean(a_c)] + ε + D/p < .036.
This weights the entire ideal uniform event probability before the absolute perturbation and conditional mask bounds. No independence between the commanded effect and the phase estimate is needed after conditioning on its table.

## UP2508E · PROVED · Paid decision
Keep TD2507's monitor thresholds, blank and spare-rail population margins for power, pilot calibration, shortage rules and allocation. Replace the signal cutoff by fewer than 77 complementary events in the first 1650 accepts. Joint success excludes the phase null and certifies D≤.0002, es≥.98, z≥.975 and mean(r_c)<.0044 under A. Partition bad parameters as in TD2507E, using C for the active test. Add the maximum bad-monitor pass probability and the lower binomial tail at .0577. For misses add the upper tail at .036, monitor failure tails, pilot angle error and shortages. The [certificate](checks/control.py) gives false joint claims below .038777 and misses below .039476 under the respective assumptions. The high-quality example of TD2507E remains feasible at zero lift error. No assertion of power uniformly over all allowed lift errors follows without the observed-rate population margins.

## UP2508F · NO-GO · Reversal and leakage
Set the reported event effect to P_c instead of Q_c and interchange the two probe subspaces. At perfect survival and control the probes never fail, r_c=0 and the ideal alternative event probability is complemented. On a perfectly coherent clean input with exact phase correction and the ideal two-mode bath component, it changes from zero to one. Thus monitor success cannot certify orientation. Likewise if the device sees the lift it can undo the averaging as in TD2507F. These are limits on the interpretation, not tests of arbitrary classical hardware.

## UP2508G · NUMERICAL · Checks
[Bounds](experiments/control.txt) enclose the conditional probabilities per million (lower then upper), followed by monitor and decision error ceilings. Independent priority and hardware feasibility remain open.
