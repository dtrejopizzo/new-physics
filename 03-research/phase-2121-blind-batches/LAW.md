# Finite collective advantage with training on the unknown state
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OM2104B](../phase-2104-output-mixing/LAW.md), [RB2108](../phase-2108-radial-bias/LAW.md), [SB2112](../phase-2112-short-batches/LAW.md), [PD2115](../phase-2115-paired-drift/LAW.md), [CG2116](../phase-2116-common-gain/LAW.md), [BF2120](../phase-2120-blind-fusion/LAW.md). The weights, affine intercepts, batch sizes and second circumference were selected after exploration. Independent review and priority remain open.

## BB2121A · CONDITIONAL · Finite theorem
All 100000 preparations have the same unknown incident qubit. Keep the local ball |s|≤100000^(−1/4), the full stationary bath box and the classical adaptive one-copy comparator of OM2104. Use the three retained modes and the two filters of SB2112 at their respective efficiencies. No known pure probe, blank bath measurement or access to discarded ports. Use 4000 copies for training with opposite loader axes and 96000 for coherent data. With the conditions in E–F the worst projected Bloch RMS satisfies the following outward bounds.

| Capture | Coherent length | Batches | Collective upper | Adaptive individual lower |
|---|---:|---:|---:|---:|
| .9 | 600 | 160 | .01440232 | .014410 |
| .9 | 1200 | 80 | .01420531 | .014410 |
| 1 | 384 | 250 | .01363257 | .013640 |
| 1 | 1200 | 80 | .01328627 | .013640 |

The lower bounds are RB2108's, which even allow known calibration preparations. The receiver uses additional coherent hardware. This is a finite local separation for a different estimator from BF2120's nine-stream asymptotic construction. It gives neither its convergence rate nor a full-ball optimum.

## BB2121B · PROVED · Training observable
Write z=gb/(9/160) in [1,4]. Use 2000 copies in each of two opposite longitudinal settings with the same filter as the data. The two relevant occupation pairs are (010,001) and (110,101). For pair i let d_i be its summed central diagonal mass and f_i its real central off-diagonal entry at z=1. In OM2104B these entries are e(9/160)(1−L/2−eL/4) and e²L(9/160)/4. At either setting there can be signal dependence, but after balancing, the mean off-diagonal is z f_i and mean summed mass is d_i by affinity. Only the longitudinal coordinate enters these blocks. No randomization of the state to a supplied reference is required.

Let E_i exchange the two words in its pair and vanish elsewhere. Define

    H = sum_i 4 f_i²/d_i,      U = sum_i 2 f_i E_i/(H d_i).

The spectral measurement uses a real balanced mixer on modes 2,3 and occupation counting, retaining the first occupation to assign the weight. In both sectors the fermionic sign for adjacent 2,3 hopping is positive. Other words score zero. These are calibrated operations, even though the incident state is unknown. Among linear combinations of the two exchanges with balanced mean z these weights minimize balanced second moment: Cauchy gives 1=(sum 2f_i w_i)²≤H sum d_i w_i² with equality for the stated weights.

## BB2121C · PROVED · What is learned
For the training mean Ubar the expectation is z and its variance is at most (W−z²)/4000 with W=1/H. Indeed the average second moment is W by disjoint support and the average of squared means is at least the square of their average. The inequality permits the two populations to differ. All copies are independent. The realized scalar gain G=A+C Ubar uses A=6.31 at .9 or 5.55 at 1 and C=−.27 in both. No denominator clipping or separate estimate of g or b is used. The replay bounds |G|<16 and RMS gain below 6.3. Equal products can still have different optimal gains. The affine rule only needs to control the resulting bias on this bounded ball. It does not identify the full bath at zero or impose the derivative regularity of BT2119.

## BB2121D · PROVED · Finite product polynomial
Use the fixed three nominal score channels and outer frame of SB2112. Let x=|s|², c the common data translation multiplier, t(c) the nominal mean trace response and K(c,x) the data second moment upper bound of CG2116C. Return the data vector times G, undo the outer rotation and project onto the incident ball. By training independence the pre-projection real-line squared loss is bounded above by

    x − 2x c t(c)(A+Cz)
      + K(c,x) [(A+Cz)² + C²(W−z²)/4000].

The expression is affine in x. Write the rectangle of g,b in bilinear corner weights. Both t and z are linear in those weights, z taking values 1,2,2,4. K is quadratic, including the separate same-batch angle and independent-batch terms of SB2112B. In the four ordered draws i,j,h,l, use i for t, i,j for K and h,l for the gain moments. Summing by upper-coordinate counts and dividing by the two binomial multiplicities yields degree (4,4) Bernstein coefficients. The replay uses integer denominators, with denominator of W retained. For each coefficient in c shift about one and bound all nonconstant terms in absolute value at radius .003. No extrapolation from a finite grid is used. The data-only degree is at most 70. Training has no earlier-angle gates.

## BB2121E · PROVED · Memory and duration
Keep the short schedule of SB2112 or change to 80 batches of 1200 with circumference 1152 and the same 1024 modes per pointer. In both cases V=25/4. The long schedule changes spectral spacings, initialization and readout scale consistently. For it the maximum balanced conditional mean is below 68 with the CG2116 larger generator bound. At half-width 576 the distance to the edge is at least 508. The checked Gaussian exponent exceeds 97, so the noncentral tile norm sum remains below 10^(−19) as in SB2112D. The omitted frequency weight on either side starts at exponent at least 88 with successive ratio at most 6/7. Thus the two-sided weight per pointer is below 14 exp(−88). The three-pointer normalized truncation costs at most √(84 exp(−88))<10^(−18) in vector norm. More precisely exp(88)>10^38 gives that bound with slack; adding the two tile terms gives less than 2·10^(−18). With squared loss bounded by 600 on the central cube, telescoping over 80 batches costs less than 10^(−10). The replay uses the combined norm allowance. The wider cube changes the label displacement bound to 60·2^(−36)/m using |G|<25. The same conservative bound covers the short schedules.

All four schedules use 30 persistent pointer qubits and the LR2114 line layout, with the training mixer replacing pilot operations. This is a logical resource count. The 1200-site schedule requires longer uninterrupted coherence at fixed arrival rate, and the same total diffusion allowance per batch. Use SB2112F with the appropriate m and actual initialization, pulse and readout durations. No fixed GHz clock is assumed.

## BB2121F · CONDITIONAL · Error contract
As in CG2116 the data translation coefficients are multiplied by the same fixed c in [.997,1.003] before any modular reduction. Other basis and training errors are charged separately. The inherited degree-34 contraction and error budget of CG2116E apply to the unmodified nominal data generators. The extra risk from their approximation is at most 10^(−8), since G is independent of the angle expansion and its second moment below 6.3². Include independent centered logical Gaussian diffusion of variance at most 1/4 per pointer per batch. Add PD2115's paired storage errors with δ=7·10^(−6) under its timing and independence assumptions. In its bias and variance bound replace 384 by half the actual circumference. The raw upper RMS before this correction is below .015 as checked. Include LR2114's finite offset and one total residual variation allowance of .00002 over the whole procedure. Arbitrary loading, local synthesis or drift outside this contract is not covered.

## BB2121G · NUMERICAL · Certificate
[Program](checks/control.py), [output](experiments/control.txt). The training lines bound W and the maximum absolute U. Each pair of cap lines gives center then edge. Entries after the batch length are the upper polynomial in billionths, upper total squared loss in ten-billionths, RMS ceiling in hundred-millionths and lower benchmark in millionths. Exploration at .9 with a nominal lower-corner gain 6.04 and slope −.20 failed the short-schedule raw coefficient screen. The final coefficients were checked over the full rectangle. The separation is small and subject to independent verification.

## BB2121H · OPEN · Remaining question
The gain depends on a calibration statistic formed from the same unknown source, with 4 percent of the copies dedicated to it. Can that statistic be obtained simultaneously with the collective score record on every trial without destroying the advantage? A joint disturbance and covariance bound is required. The macroscopic and hardware gates remain open.
