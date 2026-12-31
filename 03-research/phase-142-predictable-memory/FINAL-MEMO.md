# CLOSED · Current assignment matters

## Record check

[Exogenous precedent](../phase-087-blind-interleaving/FINAL-MEMO.md), [internal probes](../phase-140-internal-memory-probe/FINAL-MEMO.md), [charge bounds](../phase-141-complex-memory/FINAL-MEMO.md), [GS review](bibliography/), [check](checks/). Route 141-1 reopens with feedback from earlier records. Priority OPEN.

## PDM1 · CONDITIONAL · Predictable drift

Take n=50000 fixed-order fresh pairs as in FMG1. Keep the matched source channel fixed. Before each fresh input and choice a controller may use the full past to select a complex dephasing multiplier γ_i of modulus at most one. Require the pathwise mean of g_i=Re γ_i to be at least 0.95 in the chosen control frame. This differs from the stationary modulus promise of ACM2. Conditional on history the same channel acts on any current logical input, without extra side information or a retained quantum environment. Independently conjugate by X as in IMP2, forgetting the coin to realize the real multiplier. Independently draw a probe with probability p=0.1. Always record both local charge flags. Put w₀=0.99. The probability w of first charge two lies in [0.98,1] since the four flip probabilities sum to 2(1−λ)≤0.02.

On a probe with eligible first charge use IMP1 and retain the sign product S. The second input supplies only its charge. Set L_i=(1−S)/(p w₀) and otherwise L_i=0. On data pairs choose either axis uniformly and set V_i=12 Z e_axis/(1−p), where Z is the FMG3 sign or zero and e_axis is the corresponding coordinate unit vector. On probes set V_i=0. Their predictable means are

    E_i V_i=g_i D² h,       E_i L_i=w(1−g_i)/w₀.

The second moment of V_i is at most 24/(1−p) by the w²/6 flag probability. That of L_i is at most 2(1−g_i)/(p w₀²). Since the two scores never fire together, the average of V_i+D² h L_i minus its average predictable mean has mean squared norm at most

    [24/(1−p)+0.1/(p w₀²)]/n < 0.0236²

by orthogonality of martingale differences. Its predictable mean averaged over the run differs from D² h by at most 0.05/99<0.00051. This is why calibration centered on the rare negative probe sign is useful. No independence of the two sample means is assumed.

## PDM2 · CONDITIONAL · Safe normalization

Let G=1−average L_i. If G<0.92 return zero. This event requires more than 198 negative eligible probes. Their conditional probabilities q_i=p w(1−g_i)/2 sum to at most 125 on every path. For cumulative count K, (3/2)^K exp(−Σ q_i/2) has expectation at most one by successive conditioning. Since ln(3/2)≥0.4 by integrating the midpoint tangent of 1/x, the exceptional probability is below exp(−16)<2^(−16).

Compute B by the RDI2 kernel on all 25000 disjoint groups of two total charges. Their joint law remains a product because each conditional charge law is unchanged by control, including probes. ACM2 with c=0.04 gives root mean square error below 0.0016 for B². On success project average V_i divided by G B² onto the disk. In the numerator subtract GD²h using PDM1, then use |G|≤1 on success for the charge term. The unconditional squared risk is below

    (0.02571/(0.92·0.99⁴))² + 2^(−16) < 0.00087.

This is a strict separation from [FMG1](../phase-138-finite-memory-gap/FINAL-MEMO.md), which permits perfect knowledge of the input channel. The small certified margin is specific to the idealized logical operations. The full budget is 100000 source slots.

## PDM3 · NO-GO · A setting leak

If the controller sees the current probe designation, let probes always have g=1. Compare data at g=0.95,h=1 with data at g=1,h=0.95. Every slot meets the stronger pointwise floor. All data states after direct storage coincide by PMS1. On probes the first sector and local X outcome have identical laws, and the second charge is independent of that outcome since tracing each charge block kills complement terms. Thus the prescribed records agree exactly. Equal prior squared risk is at least 0.05²/4, precluding consistency for these records. This floor alone does not refute the finite 0.00087 comparison. Retaining a second logical quadrature on probes changes the experiment. Next test removal of the common real-axis promise and quantify loss under arbitrary unpredictable phases.
