# CLOSED · The cost of declining a run

## Record check

[Selection counterexample](../phase-151-observed-transfer/FINAL-MEMO.md), [score bound](../phase-138-finite-memory-gap/FINAL-MEMO.md), [GS antecedent](bibliography/), [arithmetic](checks/). Routes 151-1 and 151-2 reopen under common service requirements. Priority OPEN.

## PAB1 · PROVED · Selective lower bound

Retain the FMG1 model, prior and score S of the entire classical-record experiment including independent receiver randomization. Let A denote any issuance rule measurable from the history and let a be its prior-averaged probability. The estimator can be projected to the disk. For each fixed transcript the issuance bit has no explicit dependence on the true parameter. Thus integration by parts with the identical vanishing boundary density gives

    E[1_A (estimate−h)·S] = 2a.

The FMG1 bound on E||S||² is unchanged, since the whole history may be retained even on abstentions. Cauchy–Schwarz implies prior loss weighted by issuance at least r a² for r=0.00087. If a>0, the worst parameter-wise conditional squared risk on issued answers is at least r a by averaging with prior weights proportional to issuance. No unbiasedness, constant acceptance, or independence of acceptance from error was used.

## PAB2 · CONDITIONAL · Matched issuance

Both receivers must issue with probability at least 0.95 at every parameter. For any channel family where the OTC1 rule meets this requirement uniformly, its worst conditional loss is below 0.00078/0.95 by OTC2. This is below 0.95r, the lower bound for any admissible classical receiver, even one choosing a different rule. The margin is small. The requirement concerns the probability of issuing an estimate over repetitions, not the fraction of pilots accepted within a run.

A sufficient operating condition is realized average transfer at least 0.98 almost surely at every parameter. Then the predictable click sum is at most 80/3. Applying JTT2 with base 3/2 gives nonissuance probability ≤exp(40/3−41 log(3/2))<0.04. Indeed log(3/2)≥2(1/5+1/375) by integrating the geometric series for twice the inverse hyperbolic tangent. In this regime conditional simultaneous certificate error is at most 0.048/0.96=0.05. The operating condition is stronger than the observed transfer target. A single passing count cannot establish it.

## PAB3 · CONDITIONAL · Charging every abstention

Alternatively assign a fixed squared-error cost b∈[0.00175,0.0022] to each run without an answer, with no issuance constraint. The classical prior loss is at least r a²+b(1−a)≥r because b≥2r. Under the sufficient operating condition in PAB2, the quantum worst loss is below 0.00078+0.04b≤0.000868<r. This interval is a sufficient decision-theoretic price range, not a measured hardware cost. No such gap is asserted for arbitrary channels.

## Boundary

The comparison requires access to the same matched sources, trusted measurements and the 100000-slot schedule. It does not derive an availability floor from an isolated successful run. Next remove the nondemolition tag assumption or quantify the obstruction for passive measurements.
