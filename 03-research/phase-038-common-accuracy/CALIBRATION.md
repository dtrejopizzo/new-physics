# What knowledge of calibration buys

## Record check

13 December 2026. Compared [the design](DESIGN.md), [XME1](../phase-037-marginal-error/EIGHT.md), [XMA3](../phase-037-marginal-error/ERROR.md), [ALT2](../phase-035-alphabet/ASSIGNMENT.md), [ALF1–2](../phase-035-alphabet/TRIAL.md), [RTE2–3](../phase-034-full-record/TRIAL.md), [context](../../01-context/) and [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 037-30. Searched for common decoder, arbitrary replacement, contamination, two-point testing and contraction. See [prior work](bibliography/). The lower comparison and its choice of contrast followed inspection. It changes the information available to the decoder in 037-29. The raw disturbance radius and all coherent controls stay fixed.

## JXB1 · PROVED · Two replacement devices

Let M be a finite nominal raw POVM. Assume the admissible neighborhood includes, for each raw cell i, the normalized POVM
$$
 M^{(i)}=(1-\delta)M+\delta\,e_i I,\qquad 0<\delta<1,
$$
where $e_i$ denotes a point mass. Each lies in the uniform TV ball of radius $\delta$. A frozen encoder and decoder, of any message size, give an event probability $d_i\in[0,1]$ conditional on raw cell i. This includes all private randomization. The rule has no side information on the true device and is used once.

Take a nonzero traceless Hermitian contrast H, $D=\|H\|_1/2$, $R=\|M(H)\|_1/2$. Use states $\rho=H_+/D$ and $\sigma=H_-/D$. Orient the contrast so the ideal event effect A has nonnegative trace against H. Let a be the retained fraction of the ideal event and take a state-independent background. Put $w=\max d-\min d$. If worst TV is e, comparing the two extrema replacements on the **same** state gives $\delta w\le 2e$. Now choose the minimum replacement on $\rho$ and maximum on $\sigma$. Both experiments must separately meet the same bound, even though they can have different calibrations. Their predicted event difference is at most $[(1-\delta)R/D-\delta]w$. Therefore
$$
 \frac{a|\mathrm{tr}(AH)|}{D}
 \le 2e+\left[(1-\delta)R/D-\delta\right]w,\qquad
 e\ge\frac{\delta a|\mathrm{tr}(AH)|}{2\max\{\delta D,(1-\delta)R\}} .
$$
For the negative bracket use $w\ge0$ and for the positive bracket use $\delta w\le2e$. No independence of device error and output cell is presumed in the full class. The proof uses a subset of devices with a state-independent classical replacement. It cannot be applied to a reader that estimates the device from extra launches or receives calibration information.

## JXB2 · CONDITIONAL · A strict price on this apparatus

In QN1 use the real cross coherence between $g_T$ and $g_X$, namely the seventh slope alone, v equal to the seventh basis vector. Its packet coefficient matrix has lower entry $(3,2)$ and its conjugate equal to one in one-based indexing, with first diagonal $-2\Re m_{TX}$. By the Gram upper bound and triangle inequality $D\le1.005(1+.004)<1.01$. Use the union of the sixteen energy bins selected by the fifth mask of XME1, read from low to high.

    1001010101001011

Its [rounded response](../phase-037-marginal-error/experiments/eight.txt) in this direction is .521613153 within $10^{-9}$. The [raw computation](experiments/common.txt) gives half absolute sum between .148921298946 and .148921298947 before ALT2 errors, hence $R<.149$. Rejection is included. With $\delta=.0005$ and $a=.08$,
$$
 e\ge\frac{.0005(.08)(.52161)}{2(.149)}>.000070 .
$$
Both requests include this spectral event by relabeling. This applies even to a frozen reader with **all 8626 raw values**. The [nine-label calibrated reader](CERTIFICATE.md) achieves below .000025 on all axes. Thus at .00005 the two calibration regimes make opposite feasibility predictions in the model. Calibration knowledge is a resource. Its acquisition cost was not paid here. With only a narrower physical noise family the replacement devices may cease to be admissible.

## JXT1 · CONDITIONAL · Three finite controls

Keep the matched orbital, fixed spin, loss and [LF4 schedule](../phase-030-local-readout/FILTER.md), including the modeled 13 ps control sequence after flight with .5 ps slots at $T=100$ ps. The coherent schedule specifies neither readout latency nor a measured bandwidth. No extra 4/5 erasure is added. Indexing the bright cells needs 25875 stored bits at three bits each. Send one four-bit word with nine valid values, including rejection. Hide the request until after this step.

Use the three [ALF1 events](../phase-035-alphabet/TRIAL.md) with their SEV1 responses, and compare independent uniform twenty-bit integers by strict less-than to the [printed cutoffs](experiments/common.txt). For both pairs use the spectral event $\cos(2\pi u)\ge0$. Add either $4\le 2\pi t/T<7$ or $-17\le x/\ell_0<-12$. The time window is about 63.66–111.41 ps. For $\ell_0=\hbar/\sqrt{2m(h/T)}$ at $m=9.11\cdot10^{-31}$ kg the position interval is about −516 to −364 nm. These refer to the incident laws. Store 540 bits for all three rows. Use 40 fresh bits for a requested pair or 60 for all three. Rejection also generates outputs.

These direct binary inverses are a separate finite rule. They need not match a clipped continuous rule on every event. By the ALF1 rounding argument each event costs below .000002 in nominal error, including the $2^{-21}$ rounding allowance, the SEV1 event errors, Gram transfer and the raw response error. Maximum conditional oscillations in units of $2^{-20}$ are 389635, 361239 and 245298 respectively. Add at most $.0005(389635)/2^{20}$ for drift. All three errors remain below .000188. These controls alone cannot certify the complete continuous laws.

Repeat the fifteen physical preparations and signed weights of RTE2 at .08. The nominal computed energy, time and position scores are .509333363, −.182246396 and −.121084080. Negative weighted scores are allowed because they combine distinct preparations. Every individual probability is nonnegative. The old phase 032 table has nonnegative conjugate scores at nominal calibration by RTE2. The absolute weight sum is below 25 and the sum of squared weights below 140. Allow .0125 for unknown drift and .0001 for numerical and dual errors. The old scores exceed −.013 and both proposed conjugate scores are below −.108.

Fix the cutoff at −.06 for each conjugate score. Use 500000 independent incidents per preparation per request, 15 million in total, exact probes, a randomized schedule and stable calibration. During validation evaluate both groupings on the same raw trials and isolate their downstream words. The union bound for four one-sided deviations is $4\exp(-2(500000)(.045)^2/140)<.0000022$ as in ALF2. Include additional source and clock uncertainty before interpreting real counts. This compares particular groupings. It cannot establish a universal lower bound or an electron constituent. No trials were run.
