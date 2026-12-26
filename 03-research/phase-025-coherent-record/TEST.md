# A test with five active total excitation sectors

## Record check

12 December 2026. Read the [design and inputs](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 024-18, [preparation bound](../../02-foundations/COMPOSITE-MOTION.md), [QT1](../phase-023-reference-limits/TAGGED.md), [DA1](../phase-024-delayed-axis/DECISION.md), [DF1–DF4](../phase-024-delayed-axis/FOCK.md) and [DI2](../phase-024-delayed-axis/INTERNAL.md). Record, context and literature checks are in the design and [priority audit](bibliography/). Searches also screened restricted channel discrimination and entanglement-assisted displacement sensing including [arXiv:1004.0888](https://arxiv.org/abs/1004.0888) and [arXiv:2402.18809](https://arxiv.org/abs/2402.18809) at abstract level. The resource comparison is related to those questions. No claim of first discovery. Constructions and additional controls after the two step choices are exploratory.

The cutoff and margins were chosen after inspecting the [charged scores](CHARGED.md). No device data have been used. The [zero-reference](NO-TOKEN.md) and [temporal](TEMPORAL.md) controls have different inputs and readout laws.

## WE1 · NUMERICAL · Incident probabilities and the tail

For the prescribed mixed motion, balanced pure reference, $\eta=0.8$ and independent fair sign and axis, the [rational enclosures](experiments/charged.txt) give these probabilities, rounded to nine decimal places. Each row other than the last uses a delayed axis. The ceiling on successful reports is four except where stated.

| Access before reporting | $h=0.04$ | $h=0.8$ |
|---|---:|---:|
| Motion and reference, record ignored | 0.516548022 | 0.629898600 |
| Number preparation known | 0.516558936 | 0.687418221 |
| Best classical description of any ensemble | 0.526196567 | 0.766383173 |
| Measure total number, then spectator, then rest | 0.526196567 | 0.771059605 |
| Joint, only two reports | 0.520753595 | 0.745689225 |
| Joint, active only through sector five | 0.526201044 | 0.781939325 |
| Joint, no cutoff | 0.526201044 | 0.783616147 |
| Axis known early, optimal classical or joint | 0.529339574 | 0.796454322 |

The [calculation](checks/charged.py) factors $l=e^{-v}\sqrt{w_s w_t}$ from each gain with $w_n=v^n/n!$. All branch tests in (1) and (5) are exact rational comparisons after squaring positive quantities. The remaining roots are enclosed by integer square roots on a $10^{-62}$ mesh, the exponential by its alternating sums at degrees 41 and 42. The omitted success increment past 26 is bounded by
$$
 \frac{\eta}{4}\left[2-e^{-v}\sum_{n=0}^{25}w_n(1+K_n^2/2)\right]<10^{-27}
$$
by unitarity and WC1. This bound includes sector 27, which uses signal level 26. A finite receiver guesses fairly beyond its cutoff and keeps all incidents. These scores are exact through the stated cutoff within rounding. For the separate failure output we do not count another successful label.

**WE4 · NO-GO · Failed numerical target.** The first check asked whether five active sectors exceeded the full block-first optimum by 0.012 at step 0.8. It failed. The difference is about 0.010880, while the unrestricted receiver clears 0.012. The retained assertion at cutoff five tests 0.010. This was an additional diagnostic, not the phase decision rule. The floating grid in [the design](DESIGN.md) was replaced by the proof in WC3.

## WE2 · PROVED · Spin controls and resource loss

A degenerate two-state spin could label $A,B$ if its free evolution is identical on the two basis states and arbitrary spin operations are available inside each sector. The purification assumes coherent preparation **across** a two-quantum gap of the motion. An active source can in the model rotate $|0,A\rangle$ to the equal superposition with $|2,B\rangle$ by a two-state rotation extended by identity. The classical source uses the same gap to prepare the two rays of WC2. Neither preparation follows from a passive conserved readout. The drive and preparation axes must be locked, with no side channel to the readout. The marginal motion has $\Delta X^2=3L^2/2$, $\Delta P^2=3\hbar^2/(2L^2)$ and zero centered covariance, by the diagonal number-state moments. Every extension retains these values, including after an individual fixed displacement. The preparation product is $3\hbar/2$ throughout.

**Memory and reference controls.** Ignoring the spin gives the first row. Dephasing the purification in its $A,B$ basis gives the second row. Measuring the spectator in the complex conjugate basis of WC2 equation (3) gives the best classical row. Independently scramble the phase of the standard and discard the phase label to obtain chance for all three and for the joint device by WC6. These are tests on fresh runs.

If the readout must commute with energy and the spectator has a splitting $\delta\hbar\omega$ in the $A,B$ basis, take the excitation generator plus $\delta|B\rangle\langle B|$ on the same domain. For noninteger $\delta$, its two ladders have disjoint spectra, so the invariant effects are block diagonal in $A,B$. The specified purification then gives exactly the number-flag optimum. Across all extensions the two diagonal blocks give a classical ensemble and the optimal two flags are realizable, so even reoptimization gives no coherent gain. This sharp statement assumes exact invariance under **all** time translations. It is not a finite-duration line-width estimate. An integer splitting can introduce new degeneracies, and a driven spin rotation can itself supply a further clock. Neither is included in the neutral-spin pricing. Compare the [spin and oscillator precedents](../../00-references/coherent-record/).

## WE3 · CONDITIONAL · Incident count prediction

Assume a single isolated transverse electron mode with a harmonic length $L=100$ nm, and no other coupled degrees of freedom except the specified spin and standard. Take translations $\pm80$ nm or impulses $\pm0.8\hbar/(100\ {\rm nm})$. The small control uses $\pm4$ nm or $\pm0.04\hbar/(100\ {\rm nm})$. Only one of the four drives is applied on any incident. The signal and standard each have frequency $\omega=\hbar/(m_{\rm eff}L^2)$ and the same energy spacing, with mean occupation 1 for the signal and 0.5 for the reference before the shift. Verify the actual gap and spin splitting. No effective mass has been inferred. The source, oscillator exchange, protected spin, spectral selectivity and charge-zero pointer operations are requirements on the platform. There is no measured feasibility or gate-time assertion.

For the main trial implement WC1 on $s=1,\ldots,5$, using a common four-symbol pointer and reporting a fair corner on the rest. An invariant implementation may resolve total s first but must preserve the internal four-dimensional amplitudes until the block measurement. Test also the ordered local protocol (5), both flagged controls and the early-axis comparison. Independent erasure at probability 0.2 is scored by a fair guess. Commit the label before revealing the axis. Do not select successful trials. For the small step the predicted excess over the classical ceiling is about 4.48 per million incidents. It is a scale control, outside the resolution below.

For $h=0.8$, collect 400,000 independent blinded incidents, balanced across the four drives in randomized order. Let $\widehat P$ be the fraction correctly identified. For a fixed receiver the independent bounded trial inequality gives
$$
 \Pr(|\widehat P-P|>0.0035)\le 2e^{-2(400000)(0.0035)^2}<0.000112 .
$$
Assume separate calibration limits the error in its mean and the uniform change of the rival ceiling to at most 0.001 each. A sufficient condition is that each conditional final-law total variation error be at most 0.001, uniformly for the alternatives being tested. This must cover source, timing, label leakage, dephasing, missed levels, preparation correlations, reference visibility, block selectivity and retention. Calibration on a single rival cannot certify such a uniform bound. A one-sided crossing requires
$$
 \widehat P-0.0035 > 0.771059605311940+0.001 .
$$
The prediction at cutoff five clears the line even after both adverse systematic shifts and both sampling allowances since $0.010879>2(0.0035+0.001)$. A measured fraction more than 0.0045 from 0.781939325 challenges the specific realization on the assumed calibration. The probability statement concerns the prespecified main comparison only. Correlation, adaptive reruns and additional tests require their own accounting.

For a separate sensitivity diagnostic, replace a fraction $1-\xi$ of the **joint answers alone** by independent fair guesses. Its excess over chance scales by $\xi$. The full receiver needs $\xi>0.93923839$ at step 0.8 to clear the ideal classical cap (rounded sufficient threshold). A common reference attenuation instead scales *both* advantages by WC6. Mixing the input with an uncorrelated spin generally retains orbital sign information and does not act as random replacement of the answers.

## WE5 · PROVED · A bound from measured populations

**Additional record check.** 12 December 2026. After the first full replay, reviewed [the design supplement](DESIGN.md), routes through 025-20, [the earlier trace test](../phase-023-reference-limits/SIGNAL.md), [finite calibration](../phase-021-finite-probes/TRANSFER.md) and the affine bounds WC3–WC4. Searched project, context and external records for trace distance of pure states, signal leakage, projection and continuity of ensemble bounds. The [Watrous lecture search](https://cs.uwaterloo.ca/~watrous/TQI-notes/TQI-notes.20.pdf) gave no exact text match for “pure states” and lecture 3 was inaccessible. The elementary two-projector estimate used here is derived below. This sensitivity check is separate from priority for the comparison.

For $0<h\le0.8$ keep the reference and all actions fixed as specified in WC1, but allow arbitrary incoming motion, including coherences and populations outside the code. Compare against either unrestricted classical labels or the ordered protocol of WC4. Denote the respective ideal success cap for the prescribed input by $P_*$ and write $p_j$ for the actual marginal populations before the displacement. Put $\epsilon=1-p_0-p_2<1$ and $\beta=|p_0-p_2|/2$. Then the actual success of that rival obeys
$$
 P\le P_*+\eta\sqrt\epsilon+\frac{\eta\beta}{\sqrt2(1-\epsilon)}. \tag{8}
$$

**Projection.** Purify the entire pre-drive state, including any label, then project the signal onto levels 0 and 2 and normalize once. The overlap is $\sqrt{1-\epsilon}$. The difference of these two pure-state projectors has trace zero and squared Hilbert–Schmidt norm $\operatorname{tr}[(P_1-P_2)^2]=2\epsilon$. Its only possible nonzero eigenvalues are $\pm\sqrt\epsilon$. Pulling any conditional success event back to an effect between zero and identity therefore changes its probability by at most $\sqrt\epsilon$. The erasure is input independent. This comparison projects a mathematical state once before the experiment, with no physical discard. It preserves the classical form of a classical register, with possibly changed label probabilities. The ordered comparison admits arbitrary extensions of the projected marginal by WA1.

**In-code populations.** The projected population of level zero is $r_0=p_0/(1-\epsilon)$ with $|r_0-1/2|=\beta/(1-\epsilon)$. For the classical comparison, WC3 supports the sum of the pure gains at the balanced point by an affine function of r independent of phase. The slope magnitude is at most $\sum_s(l+|m|)/(2\sqrt2)\le 1/\sqrt2$ by the two unit columns and Cauchy–Schwarz. Taking the mean uses only $r_0$, without requiring zero average coherence. The ordered comparison has a separate affine support in every sector. In WC4 the absolute slope in y for the scaled score is at most $A=l+|m|$, since both optima have $|u|\le A$. Converting $y=2r-1$ gives the same slope bound per sector as above, including the WC3 tail. Every sector-specific decomposition averages to the same projected input. Summing then multiplying by retention proves (8). No bound on leakage conditional on each hidden flag was needed.

## WE6 · CONDITIONAL · Sensitivity of the count test

Keep the coherent implementation error of WE3 at 0.001. Allow the rival a further 0.001 in non-preparation errors, with (8) added separately for its source imperfections. At the large step the following rounded upper allowances follow by squaring the positive roots in (8).

| Rival | Maximum leakage | Maximum half imbalance | Additional success allowance |
|---|---:|---:|---:|
| All classical flags | 0.00001 | 0.005 | 0.005359 |
| Ordered block-first | 0.000001 | 0.0005 | 0.001083 |

For each comparison add the last column to its own ideal cap and the 0.001 rival allowance when testing the lower confidence endpoint. The respective total costs including two sampling margins are 0.014359 and 0.010083. They are smaller than the five-sector margins over the two ideal ceilings, greater than 0.015556 and 0.010879 respectively. Thus the same count design retains a predicted crossing for either corresponding bound. These population tolerances are assumptions. Their certification needs independent input calibration with its own error allocation. The estimate allows an arbitrary distribution of leakage across hidden flags, but no extra reference in the unobserved degrees of freedom.
