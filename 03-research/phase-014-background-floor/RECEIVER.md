# A lower-background pulse triple and a falsifiable control

## Record check

12 December 2026. Read [design](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [MIXED](../phase-013-charged-record/MIXED.md), [charged apertures](../phase-013-charged-record/DRIVE.md), [original off control](../phase-013-charged-record/SOURCE-OFF.md), [BF1–BF2](FIXED.md) and the [priority review](bibliography/PRIORITY.md). Searched for the cap, fixed yield, equal-pair readout, pulse control and off rate. Preserve q, v, the aperture, the first two transmissions and the drive ceiling. The third transmission is adjustable in both arms. Two independent calculations give the probabilities using the [sine certificate](checks/certificate.py) and the [time integral](DIRECT.md). No laboratory data are used.

## BR1 · NUMERICAL · Searching the controls

The [search program](checks/search.py) starts with the 63 signed integers and third transmission of MIXED in millionths. It uses the same 21 real sine amplitudes per column as [013](../phase-013-charged-record/checks/extend.py), odd coefficients real and even ones imaginary. Three real columns are orthogonalized in order. The pre-rotation pair and third gate are denoted x,y,z. Resolve $(x\pm i y)/\sqrt2,z$. Give the third level transmission t. The proxy for squared command RMS is CD2 (2). Restrict this **search** to reflection symmetry. [BV1–BV3](ROTATION.md) test all rotations of the chosen equal pair. [BG2](DUAL.md) ranges over all complex columns.

The following changes came after inspecting the numerical trials. The quantities are dimensionless. Preserve the differences between price proxies, decoder relaxations and certified constructions.

| Search trial | What happened |
|---|---|
| Reuse the four sets 11*,100,010,001 | Log-sum-exp penalties at squared price target 3.999 gave radius 0.1329252 and maximum load 1.0015800. The iterate fails both constraints. At 4.019 the estimated off rate was 0.37871316, above the fixed-parent floor of BF2. |
| Seven affine densities | Free the difference of 111 and 110 and an affine mirror pair 101,011. One relaxed price trial at 3.9997 had a negative coefficient minimum and excessive load. At 4.016 the estimate 0.37895348 still did not beat BF2. A trial outside the constraints says nothing about all such rules. |
| BF1 cap with conservative supply | Initially bounded mean f and g relative to the B coordinates, using 1.22 and 2.8 as proxy thresholds and omitting the positive cap price. A proxy near 4.010 gave 0.3753632 before the surcharge. These thresholds lack a feasibility guarantee. |
| BF1 with evaluated central supply | Require the central supply proxy to exceed 1.02 and use its exact positive-part identity. This gave the selected table. |
| Vary the positivity majorant | Replace M by $0.8M+0.2N$ in the nonnegative-g region and seek supply 1.003. The best of three exploratory outputs was near 0.369832 before certification. Retain the stronger result. |

Only the selected search trajectory is a registered replay. The discarded figures are diagnostic notes. A preliminary print loop reused the name of the sea matrix for a word, causing a type error on the next input. Its interrupted comparison was discarded. A first assembly of the certificate stripped indentation on a print loop, corrected before any results were accepted.

**Replaying the selected trajectory.** For any candidate compute the five projected rows and two transverse components as in BF1. Compute $\ell(\bar X)+\delta_B+\delta_A I_0(g/a_g)$ as an objective, taking just the central pair for the last term. This is a screening approximation. The constraints include the cone margins, transverse sign, integrated capacities and B supply from BF1. Use the maximum, smoothed by log-sum-exp, of zero and scaled signed violations with multiplier 12. Three decreasing smoothing scales are $2\cdot10^{-4},10^{-5},4\cdot10^{-7}$. Central differences at $10^{-6}$, inverse BFGS updates, backtracking and at most 150 steps per scale use binary64. No random seed is involved. Price targets 3.999, 4.014 and 4.022 are successive exploration parameters, with the gates rounded to millionths and reorthonormalized. The last proxy exceeds four. The proxy is only a sufficient bound. Acceptance requires the exact model price or a valid tighter ceiling. The [last output](experiments/search.txt) supplies the input to BR2. The search may be platform sensitive.

## BR2 · NUMERICAL · Certified allocation at a specified gate

Use TABLE and TAU in [certificate.py](checks/certificate.py), with $t=491479/10^6$. These integers, the basis $\sqrt2\sin(k\pi s)$ for $1\le k\le21$, the phase prescription above, Gram–Schmidt and [CD1](../phase-013-charged-record/DRIVE.md) uniquely specify the pulse and causal command. The pole is 112 GHz on a 100 ps interval, $\theta=5/(112\pi)$, with the same zero traces, carrier and initial vacuum memory. The allowed line has a 1.421 ps pole time and about 3.12 ps 10–90 percent step rise. Neither fixes the charge integration time. The squared-price proxy gives RMS 2.005491 rounded upwards. Using the left inverse survival matrix on each of 56 intervals and Jensen on the integrated determinant logarithm gives
$$
 C<512.087502,\qquad U<1.999633<2,\qquad
 \|b\|_\infty<6.683,\qquad\|u\|_\infty<11.702 .
$$
Here b denotes the physical coupling, u the command and C its pre-pole derivative cost, all in CD1 conventions. Multiply the amplitude numbers by $10^5\,{\rm s}^{-1/2}$. The peak is an upper estimate in the model, with no asserted calibration of a device.

**Arithmetic.** The [output](experiments/certificate.txt) uses the interval core of the [013 certificate](../phase-013-charged-record/checks/mixed.py) and its [sine and price justification](../phase-013-charged-record/MIXED.md). The fixed-point denominator is $10^{340}$. Operations enclose both signs, logarithms and trigonometric remainders. The aperture Gram and central projections use [JT4 enclosures](../phase-012-joint-register/experiments/target.txt). The physical laws come from all principal occupation minors and their complements at the four spanning inputs, an opposite pole and the source-off control. The y-reflection follows exactly from the paired gates and real pre-rotation matrices.

Apply BF1 to this different calibration. The two cost residuals are in $(0.0047384,0.0047385)$ and $(-0.0193566,-0.0193565)$. The five positivity floors all exceed 0.001. The transverse gain exceeds 0.0336 and the smaller transverse margin exceeds 0.024. The central B supply exceeds 1.02006. Thus the exact optimum exhausts both 101 and 011, using a fraction about 0.98033 of the available central density. The 110 load is forced on the negative-g cap. No word with 000 can report.

**Remainder.** The polynomial integration and paired positive parts match [BF1–BF2](FIXED.md). Use the same 18 pairs, cosine terms through degree 62 and 258 respectively and $10^{-41}$ integration allowance for each projection. The omitted centre mass is below $1.309\cdot10^{-6}$. For a sharper bound use $g_0>1$, $g_x,g_z<0$, $-a_g>0.4$ and $0<v^2(g_x^2+g_z^2)-g_0^2<10$ from the certificate. In BF1's tail notation the negative trace for the positive part of $-g$ has magnitude at least $D_j$ and $\lambda_+\le10d_j^2/D_j$. Hence the omitted A load is bounded by
$$
 \sum_{j\ge18}100 d_j^4/D_j^3
 \le \frac{100\cdot2\cdot12^4}{8\cdot15\cdot17^{15}}<1.21\cdot10^{-14}.
$$

| Quantity per window | MIXED with its best decoder | Selected pulse with its best decoder |
|---|---:|---:|
| Integrated-only minimum | 0.3781433069 | 0.3694574051 |
| Extra cost of the full law | 0.0000002175 | 0.0000543184 |
| Full-law off minimum | 0.3781435244 | 0.3695117235 |
| Load of 111 | 0.83204376 | 0.87375090 |
| Load of 110 | 0.00042042 | 0.01146334 |
| Load of each 101 and 011 | 1 | 1 |
| Load of each 100 and 010 | 0.51432670 | 0.54382305 |
| Load of 001 | 0.69609081 | 0.31008227 |

The resulting rate lies between 0.3695117235020090 and 0.3695117235020093. The difference from BF2 exceeds 0.0086318. Less off mass passes through 001 and the 100,010 pair, partly offset by more through 101,011. The original grouping gives a weaker comparator than the optimal decoder. The [direct integration](DIRECT.md) checks these predictions. The digits express calculation accuracy within the model.

## BR3 · PROVED · What improved

By BF1 and the interval inequalities the selected pulse beats **every** stochastic postprocessing of the specified MIXED calibration, under the same admissible hardware ceilings. This compares different triples of pulses and different third transmissions, one fixed receiver per arm. Both realize exactly the same unnormalized operator-valued law on the entire incident code, including failure. Consequently the decoded signal discrimination and every statistic of this law are identical. The reduction concerns the absence of the extra electron. In particular it does not increase Paper 02's sign success, which concerned an optimized two-mode measurement with a different loss. The two rates here are minima over decoders of specified receivers. [BV1](ROTATION.md) also prices all bases of the selected equal pair. Global gate optimality of the pulse remains OPEN.

## BR4 · CONDITIONAL · A binary electronic comparison

Randomly interleave the two triples, with zero intentional excitation, the same Fermi edge and pole, verified empty memory, conserved phase reference and fixed terminal occupation readout. Calibrate leakage, extra excitations, thermal occupancy, loss and word confusion independently. Test the report bit by comparing an independent uniform 20-bit integer against these strict upper cutoffs. Include all triggers, including 000.

| Raw word | Reoptimized MIXED | Selected pulse |
|---|---:|---:|
| 111 | 872461 | 916194 |
| 110 | 441 | 12020 |
| 101 or 011 | 1048576 | 1048576 |
| 100 or 010 | 539311 | 570240 |
| 001 | 729904 | 325145 |
| 000 | 0 | 0 |

This is nearest rounding of the integrated probabilities. The error on any total probability is at most $2^{-21}$ by normalization. The comparison predicts approximately 0.37814366 against 0.36951181, or about **86 fewer accepted reports per 10,000** source-off windows. With independent stationary trials, 500,000 windows per arm give simultaneous absolute sampling errors at most 0.003 except with probability at most $4e^{-9}<0.000494$ by Hoeffding. With additional independently bounded errors of at most 0.001 per arm, a positive difference survives even the adverse sum $2(0.003+0.001+2^{-21})$. Prespecify a model failure if an arm departs from its ideal prediction beyond that arm's total allowance. Drift, correlated shots or an unverified systematic budget invalidate this calculation.

As positive controls use the six logical poles and the oblique input of [BD1](DIRECT.md). Verify the raw word probabilities, and require total report probability $m+v\,d\cdot r$ including $m=0.44781448\ldots$ at both sign poles. Check the conditioned firmware against the density of BF1 over the retained angles and energy blocks. A 20-bit total-report comparator alone cannot certify the full directional law. The exact model has saturated B loads. No stability radius against arbitrary laboratory errors is claimed. Readout, reset, electronic implementation of the phase-coherent gates and production of the calibrated code remain experimental dependencies.

## BR5 · CONDITIONAL · A sufficient perturbation radius after recalibration

The saturated decoder of BR4 is a poor place to infer robustness. This supplementary check changes the **decoder** to create slack. Keep the true target and veto. Assume both arms satisfy the hardware constraints independently and each actual charged word has every Pauli coordinate and its off probability within $\epsilon=5\cdot10^{-9}$ of its own nominal value. Assume stationary, genuinely affine on-state laws. Allow retuning to the exact perturbed calibration, with no symmetry assumed of the perturbation. Then the selected arm can still achieve less than 0.37146, while the MIXED arm requires more than 0.378143 for the same complete law, if feasible.

Work first on the nominal selected arm. In BF1 replace b by $0.9b$ and a by $a+0.00006$, recompute the three other densities and split the pairs using the resulting H. This gives strictly positive room on the four individual words 111,100,010,001.

* On $g\ge0$, the F density now exceeds $0.001(1-0.9/1.02)-1.334(0.00006)>0.000037$. On $g<0$ use the larger old cap margin 0.0029 before subtracting the same amount. The G density increases by at least $0.457(0.00006)>0.0000274$ everywhere.
* The C mean exceeds $0.001-0.255(0.00006)>0.000984$. The transverse margin remains above 0.024, since $B_y-b_c C_y>0$ and the two baseline margins from BR2 exceed 0.02426 before subtracting $C_y a_c(0.00006)$. Thus each C density exceeds $0.15(0.000984)$.
* Reflection still cancels the odd terms. Using the table and coordinates of BR2, the F load is below $0.874+0.1(0.854)<0.96$. Both B loads are 0.9. Both C loads are below 0.565, G below 0.368 and A below 0.012.

Let R be the right inverse of the nominal four-column matrix on the four words just named. It has rows f, $c\pm Y/C_y$ and g, where the notation means adding or subtracting the fourth-coordinate functional divided by $C_y$. By [BV3](ROTATION.md) the maximum absolute row sum is below 210. If E is the perturbation of these columns, the corrected inverse $R(I+ER)^{-1}$ has norm at most $210/(1-4\epsilon\cdot210)$. For every target direction the sum of all seven nominal densities is below 20 by the centre equation and the smallest charged weight above 0.052. The residual vector from perturbing all columns therefore has maximum coordinate below $20\epsilon$. Cancel it using only the four selected rows. Each correction has magnitude less than 0.0000211, preserving pointwise positivity on these rows and every capacity after integration. A and B are unchanged by this final correction. Complementary failure is still a valid stochastic output.

The nominal extra price is $-0.1\delta_B+0.00006m\delta_A$. Add at most $7\epsilon$ for off-law drift and $0.0000211m$ for the corrective loads since perturbed off probabilities sum to at most one on these words. Using BR2 gives less than 0.37146. For MIXED use the one-score lower witness of [CB3–CB4](../phase-013-charged-record/SOURCE-OFF.md), whose one-norm is below 2.1. Its price falls by at most $7(1+2.1)\epsilon$ from above 0.3781432. This proves the separation.

This is a conservative mathematical neighborhood, far tighter than the empirical tolerance of the binary check. An estimate with uncertainty does not by itself supply the exact retuning. Neither the existence of such calibration precision nor the largest permissible radius is claimed.
