# CLOSED · Delayed assignment after a fixed admission quota

## Record check

[538-2](../phase-538-unmarked-erasure/FINAL-MEMO.md) reopens by moving the assignment after admission. [Search](bibliography/). Priority OPEN. Quotas, examples and the instrument stress test are post-design. This is a conditional protocol theorem. It does not demonstrate a nondestructive electron monitor.

## DAQ1 · PROVED · Safety against arbitrary deletion

Use [WNE1](../phase-537-weighted-null-evidence/FINAL-MEMO.md) with the following changes. Prespecify a quota n≤130. Allow at most 130 attempts to prepare a pair of two-rail shots. Before drawing its assignment coins require an upstream success signal for the entire pair. Commit the pair irrevocably, including its position in the log. Draw informative versus null with probabilities 7/8 and 1/8 and the fresh order sign only after commitment. No artificial null thinning is needed. Stop at n admissions or abstain at the attempt limit. Every admitted pair counts even if the detector returns nothing. A missing record fails both side tests and the broad test. Its product factor is λ/G, not one. In particular the threshold uses the number of assigned informative pairs, not the number detected.

Require the admitted conditional state and counterfactual readout to satisfy RNG2 and the CPB error bounds before downstream deletion. Preparations may depend on past history and the herald, but not the current assignment. The reference and clock hypotheses apply **after** admission. A downstream adversary may delete arbitrary records, even using the assignment, angle and past. It may not fabricate outcomes or change coherent amplitudes unless the resulting complete events obey the domination below.

For safety extend any stopped run with fewer than n admissions by fictitious valid trials using fresh coins until n. The actual rule abstains on such a run. On the extended sequence every actual false-center event on a completed run is contained in a false-center event of the counterfactual full n records. This follows pointwise because each deletion lowers both side counts and the positive broad product at every center, leaving thresholds fixed. Future source behavior is evaluated on the actual history. One can generate the n independent coins in advance and reveal each only after the corresponding admission, using unrevealed coins for padding. Conditional on the type sequence the order signs are still fresh at each step in this extended process. The WNE1 side proof therefore costs at most 0.0048, and its product proof with types unconditioned costs at most 0.0002. Neither proof conditions on quota completion. Hence wrong reporting has probability at most 0.005 even with no lower bound on detection efficiency. Total erasure always forces abstention because the product falls below one.

## DAQ2 · PROVED · Availability with a separately priced herald

For power use the RNG3 benchmark on each admitted pair. Assume conditional admission probability at least H at each attempt before the quota, and post-admission additional deletion probability at most b/1000 given the past and each assignment type, before observing the angle. Deletion can favor informative angles within that budget. Include every additional failure, including any extra traversal loss, in b. This replaces the old external loss model. For b≤100 the WNE2 comparison masses per thousand become

    informative (neither, left only, right only, both) = (22+b,243,243,492−b)
    null (fail, pass) = (22+b,978−b).

Indeed each increasing event loses at most b/1000. These masses realize the resulting four lower comparisons at once. Conditioning on the assigned type sequence and the independent threshold seed, passing at the true center increases in every comparison bit. The exact multinomial calculation of WNE2 therefore applies with n assigned pairs and no erasures removed.

The lower probability of filling the quota is the binomial upper tail at n of 130 trials with parameter H. Multiplying this by the comparison power is justified without assuming that actual completion and good records are independent. Generate the admission indicators by fresh uniforms with their actual conditional probabilities, with separate randomness for the conditional admitted state and outcomes. The event that at least n of the uniforms fall below H guarantees completion pathwise. Fix the entire admission uniform sequence in this event. At each admitted step the conditional outcome law given admission can be sampled independently of the current uniform given the past, and future uniforms are fresh. Thus the same sequential comparison applies on every such sequence. Integrate only this sufficient event. Merely conditioning on actual completion would not justify the same argument.

The [exact calculation](checks/quota.py) sums all assignment counts and omits only nonnegative terms with more than seven broad failures of either type. The [receipt](experiments/quota.txt) yields the following unconditional lower bounds rounded down. The three availability columns refer to additional deletion caps.

| Quota | H | Fill | 1% | 2% | 10% |
|---:|---:|---:|---:|---:|---:|
|44|0.4096|0.9601|0.1544|0.1095|0.0035|
|48|0.4096|0.8474|0.1839|0.1345|0.0047|
|60|0.50|0.8326|0.3199|0.2412|0.0080|
|80|0.70|0.9846|0.6538|0.5370|0.0190|
|100|0.85|0.9947|0.8332|0.7330|0.0294|

Subtract 0.005, clipping at zero, to bound correct reporting. H=0.4096 is an illustration from four independent upstream successes of probability 0.8 each. Previous downstream efficiencies cannot simply be reassigned to the herald. At n=48 the maximum requested phase depth across the experiment is 36720 layers, at n=80 it is 61200. All examples charge up to 260 preparation attempts in individual two-rail units. Quotas must be chosen before the experiment. This table is not a measurement or an efficiency prediction.

## DAQ3 · PROVED · When a loss is a deletion

Let M be the counterfactual POVM before a classical erasure and N the actual sub-POVM of surviving records on the same outcome space. For every input state the surviving law is dominated by the ideal law on all measurable sets exactly when N(B)≤M(B) for all B, by testing on unit vectors. In that case for each input the positive difference of the two laws can be assigned to missing records, giving a joint representation in which surviving outcomes agree. This is a statistical comparison. It need not be a state-independent physical thinning rule. For a finite rank-one effect M_i, domination forces N_i=c_i M_i for 0≤c_i≤1 since N_i vanishes on its orthogonal complement by positivity. Conversely these scalar factors implement literal thinning. For adaptive use the comparison must hold for the conditional instrument at every admitted history. With only sub-POVM dominance one can also apply the WNE1 bounds directly to the fixed necessary events, without introducing stored counterfactual data.

## DAQ4 · NO-GO · Unrestricted internal attenuation
 In two paths take input (1,1)/√2 and the dark-port projection onto (1,−1)/√2. Its ideal probability is zero. Blocking the second arm before recombination gives unnormalized vector (1,0)/√2 and dark probability 1/4. This violates domination despite a reduction in total flux. The same example acts on any common continuum envelope tensored with the two paths. External heralding does not repair this failure. Internal loss must be priced as a change of the measurement or bounded by an independent calibration.

## OPEN · Physical dependency

The herald must precede assignment for both stored shots, leave the needed phase coherence intact and exclude false admissions outside the model. A flag after one setting-dependent traversal is insufficient. Next price disturbance and false positives of a concrete upstream occupancy measurement and separate them from coherent path distortion.
