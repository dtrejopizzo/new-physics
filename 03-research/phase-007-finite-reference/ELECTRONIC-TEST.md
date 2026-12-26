# Trading phase resources against response and reconstruction

## Record check

12 December 2026. Read [the receiver calibration](../phase-005-detector-response/ELECTRONIC-TEST.md), [spatial realization](../phase-006-modular-reconstruction/TRANSFER-TEST.md), [design](DESIGN.md), [instrument](INSTRUMENT.md), [reference audit](bibliography/PRIORITY.md), [device audit](bibliography/ELECTRON-REVIEW.md) and [routes](../../05-meta-and-planning/ROUTES-INDEX.md). The following tests were chosen after the calculations. Freeze them before taking any data. Both require validating an upstream operation in addition to earlier downstream calibrations. No device, performance trace or measured uncertainty is supplied.

## FQ13 · NUMERICAL · Required ladder sizes

Use the original absolute success thresholds $p_k$ and $(p_*+p_k)/2$ from the [ideal certificates](../phase-004-global-modes/experiments/certificate.txt). For fixed aligned success p the best d-level reference gives $1/2+(p-1/2)\cos(\pi/(d+1))$. For the optimized finite line, take the ideal limit $p_*$ as an unattained supremum. For the specified C drive use the [third pulse](../phase-005-detector-response/experiments/wide.txt). The entries are unconditional equal-prior probabilities, rounded for display.

| Aligned receiver | Absolute requirement | Minimum d | Success at d−1 | Success at d |
|---|---|---:|---:|---:|
| Ideal limit | Strictly above the retained optimum¹ | 14 | 0.664503693 | 0.665046965 |
| Ideal limit | At least 0.666801537 | 20 | 0.666656814 | 0.666849591 |
| Pulse C | Strict | 17 | 0.664768902 | 0.665076432 |
| Pulse C | Half gain | 31 | 0.666762982 | 0.666815851 |

¹ The strict test uses 0.6648688616805381734 to 0.6648688616805381735 and the half test uses the interval mean with G7's global endpoints. No rounded number is used to decide a crossing. The first two minima give necessary and sufficient dimensions for **some** finite pole by FQ3. The pulse minima apply only to that pulse. A different waveform at 112 GHz could reduce them. A dimension threshold is not a count of charge outcomes. In this model a d-level pure ladder uses d amplitudes and up to d+1 sector outcomes. There is no tag requirement for the final binary decision after correction.

[The rational check](checks/bounds.py) encloses $\pi$ using $16\arctan(1/5)-4\arctan(1/239)$, with 40 terms and the next alternating remainder. This identity follows by the tangent addition formula in the first quadrant. Evaluate the decreasing cosine on $[0,\pi/3]$ at the two endpoints by the degree 30 and 32 alternating truncations for $d\ge2$. At $d=1$ use zero. Strict monotonicity in d extends the [adjacent tests](experiments/bounds.txt) beyond the finite grid. The same script brackets the d = 25 reoptimization in [FQ11](COUNTEREXAMPLES.md) by 48 rational bisections, giving gaps above 0.00134659 with all tags and 0.00165715 with tags only on hits. The joint Fisher entries in the output are the suprema from FQ9 over all d at the indicated visibility requirement. They are not achieved at the first qualifying d.

## FQ14 · NUMERICAL · Finite joint witness

[The retention calculation](checks/retention.py) uses 22 terms in the same arctangent bound, a 24-place integer square-root enclosure and 60 rational balance bisections. It tests the resulting **fixed** t directly. At $r=4/5,\theta=1$, choose d = 161 and pure populations proportional to $(5/6)^{|i-80|}$. The nonzero endpoints enter every calculation. The [outward bounds](experiments/retention.txt) give $V=0.99585915355\ldots$ and $t=0.75045832440\ldots$. Choose the same pixel contrast $\sqrt{1-t}$ on both sides. The two tasks use fresh preparations with the same reference design.

- The C pulse gives 0.66692890075…, exceeding the half-gain target.
- Both Fisher components exceed 0.20394068135, compared with 0.20385659838 as an upper bound for the earlier experiment without a sector record. This advantage is small. No robustness to unpriced errors is implied.
- Deleting the labels of missed particles puts the same longitudinal information below 0.202619. Reoptimization cannot beat the aligned benchmark by [FQ12](PARTIAL-RECORD.md). The off-balance control $t=1/2$ has transverse information below 0.136104.

This is a witness, with no claim of a minimal d. The [independent checks](INDEPENDENT.md) use a different temporal receiver and exercise the sector and angular laws directly.

## FQ15 · CONDITIONAL · A matched electronic test

Assume an independently prepared fresh reference, a uniform common phase in the sender rails, ideal sector-preserving conversion, a calibrated local clock and the downstream instruments of phases 005 and 006. Randomize preparation and setting in blocks. Keep all trials, including reference readout failures and the two endpoint sectors. Estimate the conversion map independently using six rail antipodes and blank controls. Test sector probabilities on population inputs and complex interference on equatorial inputs. Repeat after deliberate within-sector dephasing and after deletion of the classical record *after* phase correction. These operations must be distinguishable. A classical phase readout unrelated to the signal does not in general implement the specified instrument. Independently bound leakage out of the rail code, nonuniform twirling, label confusion, spin mismatch and conversion-induced heat. Check independence of retention on calibration states and outcome strata, including failure tags. Allow no time or detector postselection.

**Temporal test.** Use a sine ladder at d = 64 in both arms. Use the A and C waveforms, 100 ps aperture, 112 GHz command pole, common joint RMS cap 2, transmission 4/5 and the fixed decision rules, reset and filled-sea controls in [phase 005](../phase-005-detector-response/ELECTRONIC-TEST.md). The reference front end and the downstream pole are separately priced. The first receiver predicts $1/2+V(p_A-1/2)$ and the second 0.667427256218… with $V=0.998832226832\ldots$. Their difference is $V(p_C-p_A)>0.00270$. The original retained ideal benchmark is a separate mathematical target. At d = 31 the C margin above the midpoint is only about 0.0000143, too small for the following illustrative design.

For each input require an independently validated total systematic error at most 0.00010 in the success probability. For instance split this into 0.00004 in trace distance of the normalized classical-quantum output of the front end and 0.00006 in worst conditional total variation for the downstream word law and confusion. The sum follows by measurement contraction and the triangle inequality, including out-of-code events as errors. Average pure-input count laws as in FQ2. For 50 million independent trials in each of four setting-by-sign cells, Hoeffding and a union bound give $8\exp(-6.25)<0.016$ probability of any sampling error above 0.00025. Predeclare the C lower sampling bound above the original midpoint and positive C−A contrast after both sampling allowances. The C margin exceeds $2(0.00025)+0.00010$. Report separately any bound on the ideal model after systematic subtraction. Serial correlation or failed calibration invalidates these error levels.

**Spatial discrimination of rival models.** Use the two d = 5 mixed references of [FQ10](COUNTEREXAMPLES.md) at matched spectrum, charge law, phase law, efficiency and trial counts. Set L = 200 nm, equal lobe weights, opposite overlap signs, two half-cell pixels and three equal angular bins as in [phase 006](../phase-006-modular-reconstruction/TRANSFER-TEST.md). Select the positive-overlap pixel and the arc centred at zero. Score the joint event of that pixel, that arc and sector 2 **per incident trial**. For the two x-axis input states its probabilities from FQ4 are
$$
 P_{\pm}=\frac{\eta}{30}(1\pm v_2\sqrt{A_3}),\qquad
 v_{2,A}=1,\quad v_{2,B}=1/2,\quad A_3=27/(4\pi^2).
$$
The difference between signs is about 0.0441 versus 0.0221. On deleting the sector labels, the sign contrasts summed across all sectors must agree. Opposite y inputs have zero contrast in this chosen event. Population inputs check sector imbalance independently. The same references predict identical temporal success $1/2+(p_C-1/2)/5$ with pulse C. For full reconstruction also estimate all joint probabilities on six antipodes and the centre and test the affine law. A single event contrast cannot certify the full Fisher matrix.

For the primary four spatial event cells use 200,000 independent shots per cell, sampling tolerance 0.0035 each with joint tail at most $8e^{-4.9}<0.060$, and independently bounded systematic error at most 0.0005 per event. The predicted contrast gap exceeds four times the combined per-cell allowance. Reject the identical-contrast rival if the observed gap exceeds 0.016. Report separate error levels for additional diagnostics. A reproducible absence of the predicted contrast under verified operations would challenge the conversion model or the assumed reference preparation. A noisy uncalibrated record alone would not distinguish them. The required conserving conversion, d-level source and label storage remain experimental dependencies. No claim of faster electronics or a general uncertainty law follows.
