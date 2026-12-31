# CLOSED · Hidden links and a monitored Bell statistic

## Record check

[1018](../phase-1018-bounded-setting-leakage/FINAL-MEMO.md) routes 1018-1 and 1018-2 reopen for explicit observations of communication. Keep its source, detector model, pilot, parity test and numerical response tolerances. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/audit.py), [receipt](experiments/audit.txt). The alarm model and budgets are design choices. No actual monitor, hardware validation or priority clearance.

## IAC1 · NO-GO · Outcomes do not identify channel capacity

Given any local strategy append a perfect copy of the other setting at one site and ignore it. The full setting and outcome process, also under adaptive public menus, is identical but the channel TV distance between inputs changes from zero to one. Even observed nonlocal laws can be generated with unrestricted communication by using shared randomness to sample the desired pair conditional on both inputs after exchanging settings. Thus successful rejection of an isolated model cannot certify physical isolation. A quantitative communication assumption must come from outside those records.

## IAC2 · PROVED · Direct audit depends on the channel model

Let ε=0.00008 be the one-link TV target in BSL4. Demand acceptance of perfect isolation with probability ≥0.97 and acceptance of any TV greater than ε with probability ≤0.03. Grant access to the raw messages of a stationary memoryless binary channel. Under the null the output is a fair coin. Under an alternative its probability of one is (1±δ)/2 for the two possible inputs, δ>ε. Even adaptively choosing inputs, the null-to-alternative transcript relative entropy in n samples is −n log(1−δ²)/2 by the chain rule, since both conditional divergences agree. The certificate must separate laws by TV at least 0.94. By Pinsker and continuity as δ decreases to ε this requires 0.94²≤n ε²/2, using −log(1−ε²)≤2ε². In particular even 100 million samples fail. This is a worst-case raw-message result for active binary channel testing, not a lower bound on all engineering monitors.

If instead an independent erasure link explicitly flags every reveal, accepting exactly on zero reveals needs 43831 trials for false certification ≤0.03 and perfect acceptance at zero. Indeed (1−ε)^n≤0.03 is necessary and sufficient for that perfect-completeness criterion, because the zero-reveal history agrees with isolation. The receipt checks the consecutive integer inequalities. Neither calculation certifies conditional isolation against drift.

## IAC3 · PROVED · A different test with a physical alarm

Replace the two TV caps of BSL1 by an instrumented route model. Before each fresh pair of private settings, condition on history and the shared cause. There are four possible traffic states: idle, left-to-right, right-to-left, both. In idle the classical outputs are local. In any active state allow arbitrary communication and setting-dependent outputs. The active rate may be one and may drift. The alarm is read concurrently, with no discarded trials. Require all possible communication to cross these monitored routes. A prechoice state is a route being enabled, not the event that traffic was useful. A bypass or an unmonitored setting-dependent activation invalidates the model.

For each active state j assume a fixed conditional alarm sensitivity s_j, unchanged between forced controls and live use, even conditional on prechoice history. A lower bound in live use by the corresponding control sensitivity suffices. The alarm may correlate with the actual outputs. Conduct 32 forced activations of each type, requiring all 96 alarms. This prices a sensitivity screen, not proof of the route model. With some s_j<0.8, passing requires all 32 controls of that particular type to alarm, probability at most 0.8^32 by conditional multiplication. No factor three is needed because the vector of control parameters is fixed. If all s_j≥0.8, proceed with the following soundness argument.

Let F denote the binary alarm, S the signed event score of [1016](../phase-1016-unknown-phase-loss-test/FINAL-MEMO.md) UPL3, and λ=0.014. Multiply on every local trial by

    M = 1 + λ S − (λ/0.8) F.

S has conditional expectation at most zero on idle trials and at most one on active trials because the settings are fresh given the route state. Thus E M≤1 for any active rate. M≥1−λ/0.16−λ/0.8>0. Reject the monitored classical null only after passing controls and obtaining a terminal product at least 40. This gives false rejection ≤1/40 in the good-sensitivity case and ≤0.8^32 otherwise. Both are below 0.026. The idea is to bound the score directly rather than infer a TV cap. The same 96 alarms alone cannot exclude a second unmonitored link. An adversary could direct all forced activations through the instrument and use a bypass in live operation.

## IAC4 · CONDITIONAL · Joint power under the stated alternative

Keep all BSL2–4 alternative assumptions including the additional whole-record TV disturbance ≤0.00008 for each setting. Monitoring does not imply that bound. Assume control sensitivities ≥0.99999 and live alarm probability ≤0.00008 conditional on the past on target local trials, including false positives. No independence between S and F is needed. Use 17000 pilot and 4500 parity pairs, 78404 local pairs and 96 positive control cycles. Charge one pair-equivalent slot per control, giving 100000 total and 78404 concurrent live alarm bits. No additional time or particle cost of hardware setup is inferred.

On the good pilot event put H and P as in BSL4, μ=1−λ/0.16 and c=λ/0.8. Then

    1/M − 1/(1+λ S) ≤ c F/[μ(μ−c)].

Hence the conditional reciprocal moment is at most 1−H+P+c·0.00008/[μ(μ−c)]. The certificate bounds the resulting exponent above 7.425, giving miss probability below 40/1600 by the reciprocal product argument. Adding the 96 control failure allowance, pilot and parity failures gives total miss below 0.028. Joint false rejection under the union of the Gaussian and monitored classical nulls is below 0.026 by containment, retaining the trusted Gaussian controls of BSL3. Do not interpret this as a measured isolation probability.

## OPEN · What was not calibrated

Forced activations check sensitivity only within a fixed transferable traffic model. The nominal response disturbance, absence of bypasses, cost of concurrent sensing and target false-alarm rate require independent evidence. A next test is to replace the fixed control-to-live transfer assumption by concealed random interleaving or prove the remaining counterfactual obstruction. No claim of a loophole-free device follows.
