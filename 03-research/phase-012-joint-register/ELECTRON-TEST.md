# A finite falsifier for the joint simulation

## Record check

12 December 2026. See [design and post-inspection choices](DESIGN.md), [JT4](JOINT-TARGET.md), [JR1–JR4](DECODER.md), [JR12](ALL-PLANES.md), [independent control](INDEPENDENT.md), [DR1–DR3](../phase-005-detector-response/CAPTURE.md), [DR13](../phase-005-detector-response/ELECTRONIC-TEST.md) and [apparatus review](bibliography/DEVICE-REVIEW.md). The test concerns a fixed classical decoder of one simultaneous two-counter readout. No claim of a direct arrival timestamp, secondary energy spectrometer, hardware priority or observed result.

## JR14 · CONDITIONAL · active resources

Use the two full-line states of [JT1](JOINT-TARGET.md), one excess electron above a zero-temperature spin-resolved, noninteracting, linearly propagating filled channel. Use independent trials, fresh empty storage, fixed edge and phase clock, coherent arbitrary complex commands on two levels, no internal drive or return path and resolved terminal charge. $T=100$ ps, $\eta=4/5$. Use the direct J pair of [witness.py](checks/witness.py) with readout axis $(0,1,0)$ in that basis. This sets a different plane from C. Every run has one of 11, 10, 01, 00. No background subtraction, conditioned coincidence or discarded trial. Use source-off and filled-rail controls separately. Orthogonal gates do not imply independent counts.

In $s=t/T$ write the gate row g, $R=\sqrt\eta\,g^*$ and $D(s)=I-\int_s^{1/2} RR^*$. Solve $W'=RR^*W^{-*}/2$ backwards with $W(1/2)=I$. The coupling column $b=W^{-1}R$ and command $u=b+\theta b'$ realize the target under the causal [DR1 inverse](../phase-005-detector-response/CAPTURE.md). Here $\theta=5/(112\pi)$ includes every carrier component, $D\ge I/5$ and the pole frequency is 112 GHz. The pole time is 1.421 ps and the calibrated 10–90 percent step rise is about 3.12 ps. This fixes an operating point. It does not optimize the response or time the final charge integration. Gate endpoint zeros cancel residual response. Command jumps are allowed in this model.

The [receipt](experiments/witness.txt) gives joint command RMS below 1.963, coupling peak below 15.164 and command peak below 45.867. The peak bounds are conservative triangle inequalities. If $u_k$ are the two-component sine coefficient vectors after orthonormalization, $G=\sqrt2\sum_k\|u_k\|$, $G'=\sqrt2\sum_k k\pi\|u_k\|$, then $\sup\|b\|\le2G$ and $\sup\|b'\|\le2G'+(2G)^3/2$ by DR2. Multiply the dimensionless coupling and command bounds by $10^5\,{\rm s}^{-1/2}$ for this aperture. The highest sine component is 160 GHz before nonlinear inversion and windowing. The pole is not a hard cutoff. No transfer from command amplitude to electrode voltage, amplifier saturation, duty cycle, additional filtering, reset duration or laboratory timing precision has been established.

## JR15 · NUMERICAL · raw and reported predictions

Keep the raw rows and use $v=0.11$, with strictly positive density margin $1-v/V_J>0.048$ relative to the centre law for the complete target. This lower operating point was chosen **after** certification. The word probabilities are

| Input | 11 | 10 | 01 | 00 |
|---|---:|---:|---:|---:|
| positive preparation label | 0.13592943 | 0.40097040 | 0.18369279 | 0.27940738 |
| negative preparation label | 0.13592943 | 0.18369279 | 0.40097040 | 0.27940738 |

The positive label has negative covariance. Raw optimal sign accuracy is 60.86388 percent, compared with 66.76230 percent at original C under the same RMS ceiling. The full simulated primary joint record has optimal sign score $(1+v\,{\rm TV}_{\rm ideal})/2$ or about 50.5855 percent. This decrease is required by the chosen simulation. The classical channel cannot improve the raw readout. The separate marginal rival gives exactly 50 percent. Neither the raw accuracy nor the visibility is a fraction of the entropy of the incoming state.

For a finite single-bit test use the two central labels of [JT2](JOINT-TARGET.md). Mark event A if the reported energy divided by h is 5.5 GHz and the angular time is in the upper semicircle $0<\theta<\pi$, or 15.5 GHz in the lower semicircle $\pi<\theta<2\pi$. Keep all relative weights. Everything else including the simulated null is the complement. This test can be implemented directly from the four raw words. For $r_0=(a,b)^t,r_1=(c,d)^t$ the two adjacent projected rotor vectors, its ideal effect has scalar and vector parts
$$
 w_A=(a^2+b^2+c^2+d^2)/5,\qquad
 d_A=(2(ab+cd),bc-ad,a^2+c^2-b^2-d^2)^t/5
$$
by integrating the two semicircles at efficiency 4/5. The middle component is half the signed probability difference called $d_A$ in JT2. Given word i, output A with probability $w_A+v\,d_A^tr_i$ using the **inverse** vectors of JR1.

Use one independent uniform 20-bit integer from zero through 1,048,575 on each trial. Output A if it is strictly below the listed cutoff.

| Raw word | 11 | 10 | 01 | 00 |
|---|---:|---:|---:|---:|
| Cutoff | 263103 | 282001 | 225875 | 97452 |

[Exact rational rounding](checks/event.py) compares against the [target](experiments/target.txt) and [witness](experiments/witness.txt) receipts. Substituting coordinates within $10^{-12}$ in the formulas above moves each probability less than $20\cdot10^{-12}$. Indeed each product of two unit-bounded coordinates changes by at most $2.001\cdot10^{-12}$, each effect coordinate by at most twice $10^{-12}$ and the inverse components have magnitude below nine. The 20-bit rows then give total error below $10^{-6}$ each. The [event output](experiments/event.txt) predicts rounded probabilities 0.20747939 and 0.19584941. The unrounded difference is **0.01162990**. Retain raw word counts even when no event is reported. This finite binary test constrains one necessary part of the continuous-law prediction. It cannot by itself certify the whole kernel.

## JR16 · CONDITIONAL · calibration and rejection

Two levels of validation have different costs.

1. **One finite contrast.** Require absolute systematic bias in each binary event at most 0.00025 in addition to digital rounding. For instance assume each of the two pure-state captured covariances is within $10^{-5}$ in operator norm of its ideal two-by-two value, both source-on captured states remain gauge-invariant quasifree, charge confusion has probability at most $10^{-4}$ and any additional classical sampling bias is below $0.00008$. The two marginal changes are at most the covariance error and both determinant changes at most twice that error by telescoping columns of contractions. Each single-only word changes by at most three times that error. The total variation bound is thus at most five times the error before charge confusion and classical bias. These stringent values are assumptions for a falsifier. Under equal counts of one million independent trials per preparation, the probability that either sample proportion differs from its expectation by more than 0.002 is at most $4e^{-8}<0.0014$ by the bounded Bernoulli tail derived in [ET4](../phase-011-temporal-aperture/ELECTRON-TEST.md). Reject the nominal calibration if the measured difference is more than 0.00451 away from 0.01162990. A phase-insensitive zero-difference alternative has a disjoint band with the same error assumptions. Blind the label order, repeat a same-input control, retain the timing and word logs and check for label-dependent electronics. Serial drift invalidates the independent tail.
2. **Whole-code calibration.** Use four independently trusted pure tetrahedral probes and [the affine TV bound](bibliography/DEVICE-REVIEW.md#controls-for-the-promised-code). At 20 million independent trials per probe the probability of any empirical raw law deviating by TV over 0.0005 is below $56\exp(-10)<0.0026$ by the union over nontrivial subsets. If the largest observed TV to the nominal word laws is at most 0.0005, this certifies a uniform 0.002 TV bound at this confidence by affine interpolation on the code, subject to trusted preparations, clock and stationarity. A fixed kernel inherits that bound. By JR4 the perturbed calibrated law then permits a reprogrammed ideal visibility above 0.11. This last statement is one of **existence**. A finite estimate of the true effects supplies only approximate programming. Probe error must be independently bounded and deducted from the calibration budget. These 80 million calibration trials are distinct from the two million sign trials.

Temperature, holes, interactions, extra modes and dwell dynamics could all change the effective POVM. A stationary device linear on the input code can still be tested by the second method. Identifying the microscopic reason for a mismatch requires an independent electronic model. The 11 background and separate charge calibration are decisive for the claimed passive realization.
