# Electronic response prediction and falsifiers

## Record check

12 December 2026. Read [the prior protocol](../phase-004-global-modes/ELECTRONIC-TEST.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [device literature](bibliography/DEVICE-REVIEW.md) and [mathematical review](bibliography/MATH-REVIEW.md). The project and context distinguish input pulses, orbital transfer, operation bandwidth and readout. Here the independently fixed comparison includes the drive-to-coupling equation, terminal traces, a limited command and a clock. No device has been measured, fitted or identified as satisfying this model.

## DR12 · CONDITIONAL · Physical operating points

Assume the [specified response](DESIGN.md), a single spin-resolved coherent edge at zero temperature, no extra modes or holes, one copy per randomized label, ideal fermionic quasifree propagation, empty reset, identical 4/5 transmission and four unconditional charge words. For T = 100 ps use the original source band 0.5–20.5 GHz above the edge in energy divided by Planck's constant. The sign label plus has **negative** orbital covariance. The target is a binary decision. It is neither a sharp joint energy/time observation nor an estimate of a variance product.

Use the reflected conjugates of the three normalized [trial pairs](PULSES.md). The settings in this table include a small allowance above the [certified witness requirements](experiments/price.txt). A pole at the listed frequency is sufficient under the stated assumptions. These are calculated settings, not measured bandwidths.

| Pair | Pole setting GHz | Pole time ps | Step rise ps | Gate RMS GHz | Drive RMS upper | Peak b, u upper | Success |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 61 | 2.6091 | 5.7328 | 26.184 | 1.9980 | 3.243, 9.028 | 66.49181% |
| B | 85 | 1.8724 | 4.1141 | 35.391 | 1.9965 | 3.542, 12.404 | 66.69428% |
| C | 112 | 1.4210 | 3.1223 | 45.604 | 1.9925 | 3.857, 14.384 | 66.76230% |

Use $u=b+\theta b'$ computed from [DR1–DR2](CAPTURE.md), with $\theta=1/(2\pi f_{3\rm dB}T)$. Recompute for each setting. The response attenuates even harmonics above the pole. The drive pays for their recovery. A finite 160-sine expansion has a highest sinusoidal component of 800 GHz before windowing. The subsequent inversion, window and command jumps leave no hard frequency cutoff. The ideal line is a conditional model even when its pole and peak pass. Unknown additional poles, DAC spacing, complex-drive slew, voltage limits or saturation can disqualify these settings.

The coupling and equivalent command in inverse square root seconds are $10^5 b$ and $10^5 u$ respectively. Peak b = 3.857 would correspond to an instantaneous total escape rate at most $1.488\times10^{11}$ per second. A voltage prediction requires a measured transduction law for both quadratures. There is no adjustable unpaid carrier. Close both couplers at the terminal time, isolate and read the two stored charges, discard neither double captures nor misses, then reset and recheck the sources-off population. The readout and reset delay are not set by the pole. Readout loss before a stable charge result belongs to the confusion budget.

## DR13 · CONDITIONAL · Test at a common 112 GHz pole

Recompute all commands at this pole, keeping the RMS ceiling 2 and sufficient peak allowances (3.857 coupling and 14.384 equivalent command). Pair C and pair A use the same clock, copy count, source, sea, window, two complex controls, efficiency and four outcomes. A is an attainable strict-crossing comparator. The best rotation of the first two sines, success 55.372601%, is a lower-complexity additional control at the same ceilings. The entire ordinary-real plane class has the upper bound $p_s\simeq65.119819\%$ by EP4. The full feasible optimum at this budget is at least C's score and at most the ideal 66.873422%. The [threshold sequence](THRESHOLDS.md) determines its inverse curve. No claim that pair C optimizes this physical budget. No exactly retained mode is admissible. The ideal retention number is an external, more generous benchmark.

Blinded decision rule for the reflected settings: guess minus on 10 and plus on 11, 01 and 00. Predicted probabilities, rounded from [the enclosed words](experiments/wide.txt) with preparation labels exchanged, follow.

| Setting and preparation | 11 | 10 | 01 | 00 |
|---|---:|---:|---:|---:|
| C plus | 0.09102209 | 0.19536643 | 0.23889023 | 0.47472124 |
| C minus | 0.04579075 | 0.53061244 | 0.03965597 | 0.38394084 |
| A plus | 0.09081052 | 0.19836533 | 0.23446219 | 0.47636196 |
| A minus | 0.04689540 | 0.52820146 | 0.04030016 | 0.38460299 |

C exceeds the ideal half-gain threshold by over 0.0008214 in probability and A by over 0.0027049. A itself exceeds ideal retention by only 0.0000492. Use C for the primary test. A simple independent-count rival may retain almost the same contrast. Its connected count $P_{11}-P(n_1=1)P(n_2=1)$ vanishes. For C the predicted connected counts are both approximately −0.00346101. This test can reject independence. Other correlated mechanisms, including electronic cross-talk, require independent controls.

### Error accounting

Measure the impulse response, DC gain and phase at the **coupling**, including both cross-channel paths. Test both quadrature signs and a calibrated step, then verify the reconstructed response to the actual command including off-window transients. Measure shot-to-shot clock offset versus the Fermi-edge reference. Tomographically check the two captured profiles with known probes, their Gram and absolute transmission. Verify incident coherence including spectral edge, temperature, holes and loss separately. A finite-temperature sea plus an unchanged pure orbital need not be a contraction. A non-quasifree source requires direct word-distance bounds. Randomly interleave settings, reverse signs, repeat without the injected electron and look for drift or correlated resets. With no signal the laws coincide. For an artificial flat background $A=cI$ with admissible added orbitals, the coupling to the signal complement vanishes and Paper 02 bounds the optimum by $p_s$. Flat background is a model null, not a claim about the prepared sea.

For an observed two-mode covariance error $\le b_0$ in operator norm per label, the [trace-distance estimate](../../04-papers/02-optimal-capture-modes/main.tex) bounds success error by $5b_0$ for quasifree outputs. This follows by bounding each determinant change by $2b_0$ and the one-particle block in trace norm by $6b_0$, summing and halving. If the incident contraction differs by at most $\epsilon_s$ in the relevant compression, realized capture differs in operator norm by $\epsilon_r$, and additive stored background by $\epsilon_d$, then $b_0\le\eta\epsilon_s+2\epsilon_r+\epsilon_d$ by telescoping contractions using nominal capture for the source term. Include transmission error in $\epsilon_r$. An independently bounded probability r of any charge misclassification costs at most r. For example $b_0\le2\cdot10^{-5}$ and $r\le5\cdot10^{-5}$ give a systematic allowance 0.00015. These are demanding design tolerances with no empirical guarantee.

For pure gate timing offsets, zero extension gives $\epsilon_r\le \sqrt{\eta B}\,|\Delta t|/T$ by translation in $H^1$. If this were the only covariance error, the above sufficient norm budget for C would require $|\Delta t|\lesssim0.028$ fs (use 0.027 fs conservatively). This pessimistic worst-case bound is not a necessary jitter specification. Calibrating the actual word response or averaging a specified jitter law may give much larger tolerances. For waveform errors, under the same dynamics Duhamel's formula and contraction of the propagators bound $\epsilon_r$ by
$$
 \|b-\widetilde b\|_2
 \left[1+\tfrac12\|b\|_2(\|b\|_2+\|\widetilde b\|_2)\right].
$$
Indeed $\|W-\widetilde W\|_\infty\le\tfrac12\int\|bb^*-\widetilde b\widetilde b^*\|$. This prices errors *after* the transfer. Residual drive outside the aperture or a new Hamiltonian needs its own bound.

### Prospective sampling

For 30 million independent shots in each of the four setting-by-label cells, Hoeffding and a union bound give $8\exp[-2n(0.00030)^2]<0.037$ for any success-cell error exceeding 0.00030. Fix the rule before unblinding. Conditional on the systematic bounds, the predicted C margin exceeds twice 0.00030 plus 0.00015. Require the lower one-sided bound on observed C success to exceed 0.666801537024585 and require the difference against A to remain positive after both sampling allowances. This primary test alone does not establish A's tiny improvement. For a separate diagnostic family, the same data give $32\exp[-2n(0.00036)^2]<0.014$ for any of sixteen word errors. Propagate a word allowance q to the connected count by $5q$ using two sums of two probabilities and one joint probability. State separate error levels or combine by the union bound. Serial dependence, calibration uncertainty beyond the assumed allowance, inconsistent control counts or a failed step response prevent attributing success to the proposed mechanism. This protocol has not been run.

## DR14 · NO-GO · An ideal invariant fails at finite cost

Consider two tasks on the same time axis. Multiply *both* signal lines and conjugate the whole sea operator by the unitary multiplication $U_N(s)=\exp(2\pi iNs)$. This shifts the occupied edge together with the source relative to a fixed physical reference. Hold the detector clock, zero Hamiltonian and control price fixed. All spectral data of Paper 02 on the ordered lines, d and the ideal optimum are unchanged. If the clock also moves, the comparison disappears.

At C at most 3800 the original problem admits pair C. For the shifted problem DR3 gives $B<9800$. The source orbitals have norm at most one and derivative norm at most 13 by their original band. For either gate and label, integration by parts against the imposed carrier gives
$$
 |\langle g_j,U_Nu_\pm\rangle|\le(\sqrt B+13)/(2\pi |N|).
$$
At $|N|=1000$ each overlap is below 0.018. The two compressed covariances differ by at most $4\eta(0.018)^2$. Thus even with optimal decoding $p\le(1+5\cdot4\eta(0.018)^2)/2<0.503$. The same example works under $B\le 1700$. This is a mathematical separation in the ideal linearized channel. Such a large carrier shift is not assumed available in a solid-state device. It refutes sufficiency of the unpriced spectral data alone for finite-speed decisions. A joint representation including the generator, controller and resource rule survives this test as a hypothesis.
