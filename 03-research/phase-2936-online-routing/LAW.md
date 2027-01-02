# Calibration through a vanishing average response
## Record check
[Design](DESIGN.md), [screen](bibliography/), [marks](../phase-2935-visible-response/LAW.md), [earlier predictable model](../phase-2347-coherent-drift/LAW.md). Reopen 2935-7. Replace fixed training and test blocks with secret task randomization. Budgets selected analytically before data.

## OR2936A · CONDITIONAL · Interface
Use VR2935A–B on n=69999 active trials in three equal consecutive epochs. Add 2501 disabled trials at the end, keeping 72500 attempts and 290000 readings. In the ideal inventory and vacuum comparison the current detector kernel may depend arbitrarily on previous records, but must be fixed before the current private draws and blind to routing, phase coins, axis and task except through the measured system. Allow a common predictable phase. Maintain the same source and transfer bounds on both tasks. The experiment has classical feedback only. The same causal apparatus acts in the actual run, permitting the full-record correction ε of PR2934D.

Independently choose a reference with probability q=.35, otherwise a target. Choose X or Y uniformly. For each of 54 real marks m form Z=2m for X or 2im for Y. The conditional means given the past and task are v and vz, respectively, for a predictable complex v depending on the mark. This is the pointwise VR2935B identity. In particular |v|≤1. The exact reference count is random. Every task consumes one slot.

## OR2936B · PROVED · Predictable tracking
Use K=54·16 experts multiplying each Z by a sixteenth root of unity. Reset weights uniformly at each epoch. Let W be the mixture of expert observations with weights from before the current draw. After a reference multiply each weight by exp(η times the real part of its expert observation), η=.02, then normalize. No target update is required. All experts use the same raw data. Define U as the sum of reference W divided by nq, and B as the sum of target W divided by n(1−q).

Relative to any single expert per epoch, the realized shortfall of the real reference sum is at most 3 log(K)/η+2ηN_ref. Indeed the log of each weighted mean exponential is bounded by η times the mixture reward plus 2η², since the second derivative is a tilted variance ≤4 on [−2,2]. Sum and compare each epoch's final unnormalized mass with the chosen weight alone. This comparison is pathwise. No claim about accuracy of a fitted detector is needed.

## OR2936C · PROVED · Joint risk without a visibility floor
For a declared threshold L>0 return zero and report inconclusive when |U|<L. Otherwise project B/U onto the radius R=.12 disk. The increments of n(B−zU) have conditional mean zero by A and predictability. Their second moments are bounded by 4[1/(1−q)+R²/q] because tasks are disjoint and |W|≤2. Orthogonality gives E|B−zU|²≤V=4[1/(1−q)+R²/q]/n. Thus the actual expected squared loss times the conclusive indicator is at most V/L²+4R²ε. Returning zero adds at most R² times the actual inconclusive probability. Neither independence between U and B nor conditioning on a favorable denominator is invoked.

## OR2936D · PROVED · When enough response survives
Assume there exists a fixed expert per epoch, chosen independently of the realized record, whose average predictable real reference mean along almost every comparison path is at least a. The algorithm need not know the experts. This condition is sufficient only. For that path of experts the reference-weighted real sum divided by nq is at least a−t except with probability exp(−nqt²/(4+2t)), t=.03. Indeed each centered summand before division has magnitude ≤3 and conditional variance ≤2q by averaging the squared real projections on the two axes. For 0<λ<1 its conditional log moment generating function in either sign is ≤qλ²/(1−λ) by expanding the exponential and using j!≥2·3^(j−2) for j≥2. Iterate with λ=t/(2+t). Hoeffding bounds N_ref>25500 by exp(−2(25500−nq)²/n). Write δ for the sum of both probabilities. Then with probability ≥1−δ in the comparison,

    Re U ≥ a−t−[3 log(K)/η+2η·25500]/(nq).

If the right side exceeds L, actual inconclusive probability is at most δ+ε. Applying C first in the comparison and transferring the whole loss once gives risk ≤V/L²+R²δ+4R²ε. The comparator condition cannot be justified by selecting an expert retrospectively from the same noise without another bound.

## OR2936E · PROVED · Zero average yet recoverable
Consider fixed common logical phase and a different unknown wire transposition in each epoch, inducing each of the three transpositions of the complementary partitions once. For example swap site 1 with 2, then 3, then 4. The three permutations of any one partition send it to each partition once. Therefore averaging the kernels over epochs gives equal complementary response vectors for all three input partitions. All stationary mean contrasts in VR2935B vanish. This is a statement about the averaged kernel, not about the time-stamped experiment.

Within each epoch one of the six corrections in PR2934B inverts the wire fault. A root rotation gives real reference mean at least a=.98·.225(1−.15²/8) since cos(π/16)>.98. Thus D applies. With fresh keys erased, each transposition separately kills the signal by PS2933E at exact loader angle, even with epoch labels and known faults. The same antipodal risk lower bound above .014331 applies after thermal correction. This compares records under forced randomization, not every possible receiver.

## OR2936F · NUMERICAL · Paid tracking
[Exact replay](checks/control.py) and [output](experiments/control.txt) check the transposition orbit and exponential bounds. At L=.105 in E the actual risk is below .008320. At L=.083 and comparator guarantee .9a it is below .013235. Both charge inconclusive runs, with probability below .005575 under the respective sufficient conditions. No repetitions outside the stated budget. These thresholds are alternatives to declare before data.

## OR2936G · NO-GO · Fresh hidden changes
Draw one of the same three faults uniformly and independently on each attempt without disclosing it. The averaged kernel now governs each conditional experiment, so by VR2935B every retained word and key has a θ-independent law in the comparison. Induction over the private protocol gives the same lower bound as erasure. Moreover if the detector can distinguish tasks before measurement it can apply an ideal response to references and a constant one to targets. No pilot visibility can then guarantee recovery. Next seek the resource threshold separating short-lived hidden faults from trackable response, including the information carried by nearby references.
