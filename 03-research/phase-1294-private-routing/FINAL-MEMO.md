# CLOSED · Private routing against cross-run memory

## Record check

[Coverage](bibliography/). Reopen SM1293D with fresh assignments. Use the corrected SM1293C argument separating numerator and denominator. All results DERIVED. Allocation and tolerances chosen during analysis.

## PR1294A · PROVED · Sharp survival law

In n measurement opportunities privately choose a monitor with fresh probability h in (0,1). Given all previous history let p_i be the conditional probability of a dark event given monitoring now. Past outcomes, assignments, drift and latent device states may influence p_i. Withhold inference on any dark event. Write P for the average of the predictable p_i. For any u in [0,1],

Pr(no dark event and P≥u) ≤ (1−hu)^n.

Indeed multiply the survival indicator through each step by the reciprocal of 1−hp_i. The resulting nonnegative process has conditional mean equal to its previous value. On the indicated event its terminal value is at least (1−hu)^(−n) by arithmetic-geometric mean. Markov's inequality gives the bound. Equality holds for constant p_i=u. The record may be completed hypothetically after stopping. No assumption of independent apparatus resets enters this argument.

## PR1294B · PROVED · Leakage model and confidence law

Keep the 128-path monitor, six-mode inputs, independent trusted inverse, ten commands and scalar rotation model of SM1293A. Each opportunity chooses monitor, science, Slater probe with probabilities .1,.3,.6 respectively. Both nonmonitor routes must have the same nominal analyzer conditional on the past and independent of the current commands. The nominal analyzer may change arbitrarily with previous trials. Allow the actual phase error to depend on the route and command string. For each nonmonitor route require that its conditional expected monitor loss d(e) under that route's error law is ≤κ p_i. A bound κ on the likelihood ratio of that law relative to the monitor law suffices by integration. This is a physical transfer assumption. Random assignment alone cannot enforce it.

Use two blocks of 9000 announced Slater pilots followed by 41000 private opportunities. Let n=82000. Pilots set predictable unit directions w as in DC1290B. Even malicious pilots cannot invalidate coverage. Define S,C as averages over all n opportunities, using wX/.3 on science for S and wX/(.6·.25) on probes for C, zero elsewhere. Monitor assignments contribute zero to both. X is the SM1293A complex score. With no dark event, except on a set of probability ≤(1−7/n)^n, P≤7/(.1n) by A. For κ≤5/4 the average score bias on each route is then ≤b(κP)<.025 by SM1293A and concavity of b. This is a bound on the average of the conditional biases, without resampling the actual monitored subset.

For |z|≤R the residual increments S−zC before averaging have modulus ≤B=max(20/3,40R/3) by exclusivity. The nominal means cancel, so on the good hazard event the average predictable bias is ≤(1+4R)·.025. Each real or imaginary centered deviation exceeds a in either direction with total four-tail bound 4 exp(−n a²/(2B²)) by DC1290B and the interval argument of MS1292C. These bounds are unconditional and intersected with the survival event only after concentration.

For R=1 take a=.18, yielding the reported disk |S−zC|≤.255+.125 on survival. For the convex Gaussian null |z|≤.5 take a=.09. Reject on survival if

|S|−.5|C|>.128+.075=.203.

Each guarantee separately has error below .004 including the survival exception. The null concerns fresh copies of a common register state. Arbitrary detector memory does not imply arbitrary changing input states.

## PR1294C · PROVED · Power and cost

For power require every route including pilots to have conditional expected dark loss ≤10^(−7), and nominal gain constant within each block with magnitude ≥.95. These assumptions permit nonstationary errors. They imply b≤.0002 per trial. At |z|=1 the chance of a dark event is ≤.00082 by summing conditional probabilities. The two pilot cone failures cost at most 4 exp(−9000(.95·.38−.0008)²/128) as in SM1293C. On good pilots the average G of predictable weighted gains has |G|≥.874. The averages of conditional increment means for S,C differ from zG,G by at most .0002,.0008.

Using eight directions per variable, centered deviations are at most .11,.22 except with probability ≤16 exp(−n·.85·.11²/(2(20/3)²)). Indeed C has twice the range and twice the deviation threshold. Thus |S|−.5|C|≥.437−.1102−.1104>.203. Total miss probability is below .01 by the [check](checks/local.py).

There are 100000 runs including pilots, one million pulse slots and 8200 expected monitor runs if continued through the horizon. The number monitored is random. All routes need identical timing and the drive headroom of SM1293C to avoid a timing or load signature. This result does not supply a switch with the assumed leakage ratio.

## PR1294D · PROVED · Transfer is indispensable

A device identifying the current path can use the correct drive for every monitor and triple phases for science and probes. PC1291A then supplies two worlds with identical transcripts including pilot directions and monitor outcomes, but one input is Slater and the other has unit coherence. Sequentially identical conditional laws imply equality of the entire transcript by induction. This violates the finite-ratio assumption since p_i=0 while nonmonitor loss is positive. Even a private assignment generator cannot remedy a fully visible physical route.

## OPEN

Derive the mismatch bound from physical path coupling or a common-mode reference. The cost of the 128-path independent inverse, cross-talk into storage and comparison with all matched receivers remain open.
