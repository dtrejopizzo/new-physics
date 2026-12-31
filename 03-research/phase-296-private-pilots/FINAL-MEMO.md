# CLOSED · A private occupation challenge against interacting analyzers

## Record check

[295-1](../phase-295-mask-twirl/FINAL-MEMO.md) reopens with all particle numbers. Use the bounded four-packet embedding and [SHC1–2](../phase-294-probe-calibration/FINAL-MEMO.md) for ideal expectations only. [Search](bibliography/). Priority OPEN.

## PPC1 · PROVED · Conditional reduction to classical rows

Use the MCT2 basis in each setting. The ideal readout on a word of four occupancy bits deletes the blocked bit in a mask setting and otherwise keeps all bits. Score the surviving singleton by the prescribed eigenvalue, zero on all other counts. Map invalid reports to zero. Count an error exactly when the reported score differs from this ideal score.

Allow a causal analyzer with arbitrary interactions, loss, false counts and quantum memory. It must commit each report before the next draw. Conditional on past classical history the fresh signal is a common four-mode state independent of the analyzer memory and of the current private draw. Under the null each such state is convex Gaussian. The analyzer can know the setting. It receives no side system distinguishing pilots and signals, no hidden partner of the signal and no phase key. The same instrument acts for both labels within each setting. The pilot preparer and sign randomization are trusted.

Independently randomize the four mode signs in the setting basis on signal trials. Distinct words have distinct sign characters, so averaging yields the diagonal ensemble with probabilities π_sw for setting s and word w. This preserves the ideal mean. By linearity with a fixed conditional memory state the actual score distribution is a mixture of precisely the response laws on the 16 pure occupation pilots for that setting. This is a statement about the current round only. All subsequent memory changes are allowed. Write δ_sw for the conditional probability of score disagreement on each pilot and Δ for their sum over all 48 pairs. No exterior-power assumption is made on the instrument.

## PPC2 · CONDITIONAL · Uniform false positive guarantee

Use N=100000 fresh private draws. Signal probability p=.76, with uniform setting. Each setting-word pilot has unconditional probability l=.005. Thus 24000 controls are expected, with no extra trials to meet quotas. Include vacuum and occupied Slater words up through four electrons. A single pilot disagreement vetoes rejection. On signals add

    X = reported score − m_s − 1.057/3,

where m_s is −5/8 on either mask and +5/8 on open. Pilots add zero. Reject only if the sum is positive and there is no veto.

The centered ranges align because the two eigenvalues of each mask block are −5/8 ± √89/8 and open reverses signs. Thus the common interval length is R=√89/4 and |X|<1.6. The ideal signal mean after uniform setting choice is (sum of ideal setting means − .432)/3. It is at most −g under the null and at least g at the SHC2 power point, g=.032/3.

Put t=.0076, a=tg−t²R²/8 and D=t·2.36/(1−1.6t). By the centered range bound in SHC3 the ideal conditional signal expectation of exp(tX) is at most exp(−a). An incorrect score changes this exponential by at most D by the mean value theorem. The signal error probability is at most Δ/3 since π_sw≤1. Multiply the exponential of the running sum by the no-veto indicator. Its conditional one-step factor has expectation at most

    1−p−lΔ + p(exp(−a)+DΔ/3) ≤ 1−b,
    b=p a/(1+a),

since pD/3<l. Iteration and Markov give size ≤exp(−Nb)<.046 with no limit on Δ. The cancellation prices corruption and its detection in the same round. The result holds even for an analyzer learning from earlier trials.

## PPC3 · CONDITIONAL · Power and resource boundary

Assume the ideal SHC2 common throughput box and target on every signal, and Δ≤ε=1/150000 at every history. Without the veto, apply the same argument to exp(−tX) to bound the left tail by exp(−N(b−pDε/3)). Add Nlε by the union bound for vetoes. The sum is below .05. The [rational check](checks/private.py) uses positive exponential partial sums and the geometric upper bound. [Receipt](experiments/private.txt).

This stringent error limit concerns the sum of 48 disagreement probabilities. Passing controls does not certify it. A noisy device can force inconclusive outcomes. Trial counts do not price electron number, preparation fidelity, phase-key isolation or hardware bandwidth.

## PPC4 · NO-GO · Label leakage

If an explicit pilot flag leaks, an analyzer can answer every pilot ideally and always return a maximal allowed score on signal trials, even for vacuum. Each signal then adds R/2−1.057/3>0, so rejection occurs with probability 1−.24^N. Even without leakage, a classical stochastic analyzer supplied with the dephased word can reproduce any response table. This test concerns the prepared state's Gaussian hull under trusted operations, not contextuality.

## OPEN

Quantify partial label leakage and imperfect pilot preparation by operational distances. Determine whether power can tolerate substantially higher disagreement without sacrificing uniform size.
