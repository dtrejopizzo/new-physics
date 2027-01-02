# Joint calibration from an idle register and spare rails
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PR2504](../phase-2504-paid-readout/LAW.md), [LR2503](../phase-2503-local-readout/LAW.md), [RB2502](../phase-2502-response-budget/LAW.md). Thresholds were selected by rational comparison. The initial alternative ceiling .034 failed the arithmetic check. The certified ceiling is .035 and the final decision uses 78 instead of 77. No trial data were inspected.

## JM2505A · CONDITIONAL · Transfer
Keep PR2504's matched independent slots, common additive mask, uniform capture and reporting, declared B,C source family and phase null. Write e=ηr, storage survival s, and j for the probability of at least one complete occupation dephasing during the padded response interval. Assume the same s,j with and without the drive, independent of occupancy, loading and input. The signal drive fits the chosen interval as in LR2503B. No numerical values of e,s,j, mask rate D or exchange coherence z are required for soundness. The test checks the consequences of these channel assumptions, not their validity. It uses trusted passive analyzers and known source mixture weights.

## JM2505B · PROVED · Storage without a perfect bright reference
Keep 30000 blanks and at most one hit. Replace bright attempts by 6000 storage attempts. Send at most one electron, of arbitrary orbital state in the eight Y modes, through the same capture, idle storage interval and reporting path. Allow unknown vacuum weight. After storage analyze in an ideal flat Fourier basis. Designate one intended port. Record empty Y readouts and, separately, any click outside the intended port among the eight. Require at most 70 empty and at most three outside. Multiple clicks cannot conceal an outside hit.

Let c be the probability of an actual surviving report before the mask. Then c≤es and the empty probability ν≥1−c−D. A dephasing in the idle register leaves an occupation-diagonal state and the Fourier probabilities are uniform. Thus outside probability ω≥7cj/8, irrespective of the initial orbital. A mask cannot delete a report. If D>.0002 the blank test passes with probability below .017344 as before. Otherwise if c<.98 the empty test passes with probability bounded by the lower tail through 70 at .0198. Otherwise if j>.002 the outside test passes with probability bounded by the lower tail through three at .98·7·.002/8. In the remaining regime e,s≥.98 and j≤.002.

## JM2505C · PROVED · Testing z without extra attempts
Use the same 18000 bypass bundles as PR2504. On rails 1,2 retain its two-quadrature calibration. In parallel on 3,4 mix like orbitals of each species across these rails separately with balanced splitters. For either species require exactly one count per each of its six pairs and no other counts on rails 3,4. Record an adverse event only when accepted with negative parity, with the permutation sign chosen for the positive exchange quadrature. Require at most nine adverse events in all 18000 attempts.

Without mask the two disjoint same-species pair flags have total probability e^6/9 by CH2498B. Their conditional parity mean is z since the species phase cancels. Complete determinants are required and the common twirl preserves these number-conserving exchanges. The two marginal experiments use disjoint sets of 32 ports. Their outcomes need not be independent within a bundle. Thus the adverse probability ξ≥(1−D)e^6(1−z)/18 from empty masks alone. If B's parameters pass in population but z<.975, the monitor pass probability is bounded by the lower tail through nine at (1−.0002)·.98^6/720. The maximum of the four ordered bad-parameter bounds is below .017344. No independence among monitor decisions is needed.

## JM2505D · PROVED · Joint decision
With the good parameters use the first 350 accepted cross-species signs per quadrature out of 9000 attempts each. PR2504C gives sign bias below .01 and sampling tolerance .19 gives the same good calibration guarantee. For signals use p=4·.98^11/81, x=.02(1−.98²). The conditional null probability exceeds .060 by .066·.998−.0002/p. Under good calibration and the CT2500 alternative the conditional probability is below .035 by
    1/2 + (.0237−1/2)/(1+4x) + 3·.02(1−.98²) + .002 + .0002/p.
These follow from LR2503C–D with j bounding the probability of any jump. Acceptance is at least p−.0002.

Use the remaining 46000 signal slots. Announce joint success only if all monitors pass, both pilot counts suffice with a defined phase, and fewer than 78 complementary events occur in the first 1650 accepts with no shortage. The total is 30000+6000+18000+46000=100000 slots. The claim excludes the specified phase null and certifies D≤.0002, e,s≥.98, j≤.002 and z≥.975 within A. For bad parameters the monitor bound applies. For good parameters under the null the binomial lower tail through 77 at .060 applies irrespective of the phase estimate. Their conservative sum is below .028175. This is unconditional frequentist control, not a posterior statement about a passing run.

## JM2505E · PROVED · Power at observable margins
Assume the CT2500 alternative and population rates per million β≤3 for blank hits, ν≤6000, ω≤80 and ξ≤120. These inequalities imply the good regime by B and C. They are power conditions, not rates inferred from observed thresholds. They can coexist: for example take e=s=.999, loading .999 into the intended Fourier input, j=.00005, D=.000001, blank contamination ≤.000001 and z=.999. Then ν≤1−.999³, ω≤j+D and ξ≤(1−z)/18+D. These are hypothetical values.

Add the four binomial failure tails at those margins, the two pilot shortages at acceptance .98^6/18−.0002, signal shortage at p−.0002, phase tail 4 exp(−175·.19²), and signal upper tail from 78 at .035. As in PR2504E the signal tail is conditional on good calibration, but pilot error and monitor failures are bounded unconditionally so correlation between spare and calibration rails is harmless. The [certificate](checks/control.py) bounds misses including all inconclusive outcomes by .019242.

## JM2505F · NO-GO · Transfer cannot be inferred by idle monitoring
Two devices with identical idle behavior can have respectively zero and certain dephasing only when the feedback drive is on. All blank, idle and bypass monitor records can then agree exactly while driven jump probabilities differ by one. Thus the idle calibration does not itself certify drive independence. Neither microscopic realization nor experimental performance is established.

## JM2505G · NUMERICAL · Control
[Exact output](experiments/control.txt) uses binomial rational sums and PR2504G's reciprocal Taylor bounds. Priority open.
