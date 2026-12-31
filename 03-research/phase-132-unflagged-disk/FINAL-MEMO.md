# CLOSED · Destructive measurements suffice

## Record check

[TCF1–3](../phase-131-thermal-charge-flag/FINAL-MEMO.md), [CD1](../phase-083-correlation-disk/FINAL-MEMO.md), [CAL1](../phase-127-causal-loading/FINAL-MEMO.md), [sources](bibliography/), [rational check](checks/). Route 131-1 reopens at finite sample size. Priority OPEN.

## UFD1 · PROVED · Uniform squared error

Assume independent identical trials of TCF1 with known lower specification λ≥0.99, arbitrary unknown noise occupation q and matched phase conventions. Write D=λ² and d=0.99². Use 35000 trials for each of two orthogonal CD1 Majorana products on the full Fock space. Each is measured as a signed product of two compatible Majorana pair parities. The charge diagonal part contributes zero since the product complements every string. Thus the two sample means V have expectation D t and total variance ≤2/35000. This uses pairing-capable readout.

Use the other 30000 trials for four ordinary occupation counts each, grouped into 15000 independent pairs of total charges. With x=N−2 and y=N′−2 average the kernel

    K=1+3xy/4−(x²+y²)/2.

Its mean is 1−Var N−(E N−2)²/4=D by TCF2. Its range is [−6,1] by the 25 cases in the check. Thus E(1−K)²≤7(1−D). Clip the mean to [d,1] obtaining B. Its mean squared error is ≤7(1−d)/15000 by projection and independence.

Project V/B onto the closed unit disk. Projection cannot increase distance to t. Conditional on B the centered numerator V−Dt has zero mean by sample splitting, so the squared risk is at most

    (2/35000 + 7(1−d)/15000)/d² = 12682/183386511 < 0.000070.

This is a worst-case upper bound on mean squared Euclidean error, not a confidence radius. No charge flag, discarded trials or independent calibration run is required.

## UFD2 · PROVED · Finite aperture instance

On four sharp-sea lines take g equal to the CAL1 normalized length-40000 sine packet centered at positive frequency 1 in fixed time units. Take the input orbital to be its normalized projection onto positive frequencies. The negative mass of g is at most π²/40000² by the residual norm around 1. CAL1 capture with initial independent fair memories therefore gives λ≥0.999(1−π²/40000²)>0.99. The remaining independent components combine filled negative modes and fair memories. This is a finite-slew receiver with extended incident wave packets. It assumes ideal source preparation and readout. A proper-subset rival has risk one by TCF1, while a receiver with all four signal rails is outside that comparison.

## UFD3 · NO-GO · Hidden phase randomization

An unreported fair π flip on the first rail conjugates each complement matrix unit to its negative on half the trials. The averaged input equals the center for every t. This preserves every charge statistic, including the transmission calibration, and defeats even collective measurements after independent flips. Antipodal averaging restores minimax risk one. Thus a phase reference or independent coherence tests remain indispensable. Next price such tests without assuming the same unknown disk as its own standard.
