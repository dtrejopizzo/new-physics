# CLOSED · Soft pilot penalties with imperfect privacy

## Record check

[296-1](../phase-296-private-pilots/FINAL-MEMO.md) reopens for imperfect inputs. [Search](bibliography/). Priority OPEN. Retain the bounded four-packet settings, charge words and causal commitment rule of PPC1. All numerical design parameters below were chosen after exploring moment bounds.

## SPP1 · PROVED · Charge-sensitive second moments

Write Y for the ideal raw setting score under uniform settings and H=3 E Y. From [SHC1](../phase-294-probe-calibration/FINAL-MEMO.md) the Gaussian bound sharpens to H≤.4(1−s) with s the one-charge probability. Indeed the Pfaffian argument acts only on pure even Gaussian components, whose total weight is at most 1−s. Odd components contribute zero to H.

Let R=√89/4, M=(R−1.25)/2, B=M+1.25. The mask eigenvalues are M and −B. On one charge the sum of the three squared score operators is twice the sum of the two disjoint mask squares, hence bounded by 2B². On two charges each mask deletes its blocked particle if present. On its scored subspace K²=I−1.25K. Thus the two mask squares sum to at most 2I minus 1.25 times the summed score. Open pairs, vacuum and charges above two give zero. Therefore with c=.142 and k=2B²−2,

    E (Y−c)² ≤ V(H,s) = (2+ks−1.25H)/3 − 2cH/3 + c².

These are moments of classical readouts, including the private sign average. At the SHC2 target with the stated common throughput box H>.464 and s<.25 because surviving pair mass exceeds .75. Thus V<.85. On the null V(.4,0)<.51 is used only at the extremum of the combined moment objective below.

## SPP2 · PROVED · Conditional leakage transfer

For each history and setting i compare the actual signal input to the mixture of actual pilot inputs with ideal dephased signal weights π_iw from PPC1. Include all analyzer-accessible side systems and memory. Assume the uniform setting average of trace distances (half trace norm) is at most ε=.0005. This is an input assumption, not estimated by passing pilots. For example deviations of the signal and weighted pilot preparations from their common ideal mixture add by the triangle inequality. The report law then differs in averaged total variation by at most ε since any event pulls back to an effect between zero and identity and its expectation difference is bounded by the positive part trace. A direct conditional report-law bound also suffices.

Use t=.012, L=1.03 and p=.7. Draw a signal with probability p and uniform setting. For each of the 48 pilots let y be its ideal score and U the largest possible score of that setting (M masked, B open). Assign unconditional probability

    l_iw = (2ptL/3)(U−y).

The sum is below .3: each mask has two copies of each nonzero eigenvalue among its words, and open has two of each opposite eigenvalue. Spend the remainder on a dummy zero increment, consuming a slot. No pilot is needed at maximal y. Its hypothetical response still enters the power assumption. Pilot labels and random choices remain private subject to the leakage model.

Multiply a running factor by exp(t(reported score−c)) on signals. On a pilot multiply by 1/2 if the reported score exceeds y, otherwise by one. Reject if the product exceeds one at N=100000. Map invalid reports to zero as before. No error permanently vetoes rejection.

Since |Y−c|<2, both exponential signs have slope magnitude bounded by tL and second derivative by t²L. Thus leakage costs at most ptLRε in either conditional factor expectation. Write d_iw for the chance of an upward pilot error. The additional forward expectation due to pilot response errors is at most

    (ptL/3) Σ π_iw (U−y) d_iw ≤ Σ l_iw d_iw / 2.

This is cancelled by the penalty. For the reciprocal, let Δ sum the probabilities of any score disagreement over the 48 conditional pilot laws. The signal response costs at most ptLRΔ/3, and the reciprocal pilot penalty at most 2ptLRΔ/3. These bounds require neither independent detector errors nor a linear scattering model.

## SPP3 · CONDITIONAL · Finite risk

Taylor expansion bounds the ideal forward signal expectation by 1+t(H/3−c)+Lt²V(H,s)/2. This increases with H and after substituting .4(1−s) decreases with s by the checked slope. For the reciprocal use H>.464 and V<.85. With Δ≤.001 at every power history, the forward null and reciprocal target conditional expectations are each ≤1−b, respectively with

    b = p[t g − Lt²v/2 − tLR e],
    (g,v,e) = (c−.4/3,.51,ε) or (.464/3−c,.85,ε+.001).

Iteration and Markov give errors at most exp(−Nb). The [exact certificate](checks/soft.py) gives exponents 3.611552 and 3.164672, both sufficient for errors below .05. [Receipt](experiments/soft.txt). No Δ restriction applies to size. The allowed aggregate disagreement for power is 150 times the PPC3 allowance. It remains a conditional guarantee for the same high-throughput state and ideal reference score.

## SPP4 · NO-GO · A two-percent flag

Take the saturating Slater input to the common analyzer in SHC1. Give the analyzer an orthogonal signal-only flag on an independent .02 fraction of signals, never on pilots. This realizes distance .02. Report ideally unless flagged, then output the maximum. No penalties occur. The unconditional mean log increment divided by t is at least p[.98(.4/3)+.02(M+1.25/3)−c]. The independent scaled increments have range below four including dummy zeros. The SHC3 range bound with R>2.3 gives nonrejection probability at most exp(−441/1280), so false rejection exceeds .25. This is a failure of this test at that radius, not an optimal leakage threshold.

## OPEN

Can one certify a leakage radius using experimentally accessible isolation controls, or remove reliance on trusted side-channel isolation by an independent architecture? The gap between the sufficient radius and the flag attack remains open.
