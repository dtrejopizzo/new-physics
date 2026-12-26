# A control against all stochastic reassignments of the old reports

## Record check

13 December 2026, after inspecting the theory. Reviewed [design](DESIGN.md), [033-24–27](../../05-meta-and-planning/ROUTES-INDEX.md), [QN2–5](../phase-032-three-packets/NINE.md), [SVC2a](../phase-033-single-shot/CERTIFICATE.md), [SEV1–4](../phase-033-single-shot/TRIAL.md), [RCH3](CHANNEL.md) and [ROA2](ORDER.md). Literature and context searches included statistical comparison, binary decisions and positive processing. See [QA34b](bibliography/PRIORITY.md). The fixed detector, states, bins and clock are unchanged. The extra resource is access to a cell label already needed internally by the old lookup table.

## RTE1 · NUMERICAL · An 8 percent readout with finite thresholds

Take the three events of SEV2. The first is $\cos(2\pi u)\ge0$ for energy or momentum with $u=E/E_0=(p\ell_0/\hbar)^2$. The second is $4\le2\pi t/T<7$ on the incident time profile. The third is $-17\le x/\ell_0<-12$. Here $T=100$ ps, $E_0=h_{\rm Planck}/T$ and $\ell_0=\hbar/\sqrt{2mE_0}$. For $m=9.11\cdot10^{-31}$ kg the latter two intervals are approximately 63.66 to 111.41 ps and −516 to −364 nm. No truncation of the profile at T. These are output labels with the QM1 meanings, unrelated to the latency of digital logic.

Use each computed preliminary response $y_i$ of RCH3. Form the density
$$
 Y_i^{(8)}=I/3+\mathcal L((.08/.08741593)y_i).
$$
It is positive by the RCH3 margin. For each event B with integrated effect A(B), round $2^{20}\mathrm{tr}(A(B)Y_i^{(8)})$ to the nearest integer, ties to even, using the printed integrals of [SEV1](../phase-033-single-shot/experiments/visibility.txt). In [the code](checks/channel.py), the nine integrated entries for the three diagonals and three complex cross terms are applied to the QN1 coordinates with their overlap-dependent trace correction. Contract this row against the coordinate transformation in RCH3. This gives the mixed mass and the eight traceless coefficients. The resulting cuts have [digests and extrema](experiments/channel.txt), in QN2 order with the aggregate rejection last. To export a table concatenate all its cutoffs as unsigned three-byte big-endian integers as in the digest call. The three rounded comparisons cost below $2\cdot10^{-6}$ in probability per event on every nominal input. Indeed RCH3 bounds the uncorrected map error by $2.7\cdot10^{-8}(1+\sqrt{2/3})$ in Hilbert–Schmidt norm, and an effect has that norm at most $\sqrt3$. The integrated entries cost below $10^{-9}$ each by SEV1 and the sum of absolute state coordinates in the integrated representation is below ten by the inverse Gram bound. The remaining threshold rounding costs $2^{-21}$.

On each independent launch use the spectral cut and the chosen conjugate cut, comparing **two independent** uniform 20-bit integers with their respective thresholds by strict less-than. Output the two event bits. Use one incident signal, one reference, identical matching and depth schedule, original collection and failure, and no postselection. The layer schedule and model clock remain [QN3](../phase-032-three-packets/NINE.md), including separate flight. The output before processing needs 14 fixed-width bits instead of four for nine reports. If processing locally, two threshold tables require 345040 packed bits, all three require 517560 bits. The random draws cost 40 bits per trial. No detector latency or physical bandwidth for these electronics has been derived.

## RTE2 · PROVED · A signed witness measured with physical probes

Let D be the **nominal** seventh dual of the old nine reports. On the old reader every stochastic binary event with conditional probabilities $b_i$ has effect $B=\sum_i b_i E_i$ and
$$
 \operatorname{tr}(DB)=b_7\ge0.
$$
The statement covers all downstream random bit rules on those labels with shared, state-independent settings. It excludes access to any additional record correlated with the input or with the grouping. Measure the score by a linear combination of ordinary event frequencies over different, independently randomized preparations. No negative frequency is used to generate a sample.

Use the three unit templates $g_0=f,g_T,g_X$ as probes and write $D=S B_D S^\dagger$ in their order. For each lower entry $(k,j)$ with $j<k$ include the four normalized probes
$$
 (g_j+\xi g_k)/\sqrt{2+2\Re(\xi G_{jk})},\qquad \xi=1,-1,i,-i .
$$
Weight each basis preparation by the corresponding diagonal. For the two real phases use weights $\pm\Re(B_D)_{kj}(1+\Re(\xi G_{jk}))$, where the positive sign corresponds to $\xi=1$. For the other two use $\pm\Im(B_D)_{kj}(1+\Re(\xi G_{jk}))$, positive for $\xi=i$. Expanding shows the diagonals cancel within each pair and the intended lower and conjugate upper entries remain. There are 15 physical probes with no orthogonality assumption. A mixed-state replacement contributes its own mixed mass because the total weight is one.

## RTE3 · CONDITIONAL · Discrimination with bounded error

Use the decimal seventh row of [the receipt](../phase-033-single-shot/experiments/visibility.txt) corrected on the first diagonal to enforce trace one. Its weights have absolute sum below 25 (24.790042 to six decimals before this trace correction), with sum of squares below 140 by substitution using $|G_{jk}|<.004$. The printed impulse slopes change the signed statistic by less than .00001 from D by SVC2a and the additional ten-place rounding. For the actual **fixed** 20-bit decoder the nominal signed statistics computed on the full cells are about −.182245925 for time and −.121084205 for position. The unrounded .08 predictions are about −.182245903 and −.121084203. The slope check in the driver is independent of renormalizing any rejected trials. For comparison the spectral statistic is positive, about .50933. The conjugate events each separate the readers.

Assume a known preparation schedule hidden from the decoder, independent draws, exact probe states and common apparatus with uniform calibration error at most .0005 TV on the whole ungrouped law. Apply the frozen nominal decoder in both arms, allowing **any fixed stochastic rule** in the grouped arm. Grouping and sampling contract this error. Its signed contribution is at most $25(.0005)=.0125$. Allow another .0001 for numeric error, finite thresholds and the rounded dual. The grouped score is above −.013 and the full-record score below −.108 on each conjugate event. If only the nine-symbol law is calibrated, the grouped inequality still holds but the full-reader prediction can fail.

At 500000 independent launches per probe per pair compare the empirical score with −.06. The minimum margin exceeds .045. With the stated weight squares, Hoeffding bounds a wrong decision in either model by
$$
 \exp[-2(500000)(.045)^2/140]<5.3\cdot10^{-7}
$$
per comparison. Two axes and two arms together cost less than .0000022 by a union bound. Both arms can be computed from the same trials, provided the grouped rule uses only its allowed label. Keep a blinded calibration set covering the full joint response. A mismatch may arise from the clock, reference, preparation, spin coupling, counts or calibration. Account for any such additional error before claiming separation. No loss after counting is included. A common erasure flag and the physical transmission of Paper 02 are separate issues.

The 15-probe check can reject every stochastic decoder of the **specified** old grouping. It does not test all possible nine-way regroupings, the entire continuum recovery law, the much smaller [RPA3](PAIR.md) gap over one universal response state, or any hypothesis about electron constituents.
