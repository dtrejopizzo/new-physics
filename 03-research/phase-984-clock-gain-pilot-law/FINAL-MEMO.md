# CLOSED · Calibration exponent for a translated aperture and common loss

## Record check

[983](../phase-983-rare-coincidence-exponent/) assumes known transfer. [327](../phase-327-transfer-ambiguity/) studies upstream ambiguity, [516](../phase-516-paid-pauli-separation/FINAL-MEMO.md) a structured exchange score and [927](../phase-927-paid-transfer-tomography/) a growing transfer matrix. Here the estimation target stays in the source clock. [Design](DESIGN.md) and [search limits](bibliography/). No priority claim.

## CGP1 · PROVED · Resource law

Use RCEG1 and RCEG6 with known sign of the stationary sea and a known strictly positive occupation floor on [0,1]. Allow a common unknown efficiency η in [η₀,1], η₀>0, modeled by independent vacuum loss on both output rows. An unknown delay τ in [−D,D] with fixed D>0 shifts every input wave by T_τ u(t)=u(t−τ). The sea is unchanged. The unit aperture may be centered at any commanded time in [−D,D] on each fresh trial; thus physical row shapes in source coordinates lie in a fixed larger interval. Response, signed amplitudes, slew and row synthesis are as in [982](../phase-982-spectral-tail-transition/). No other transfer uncertainty is assumed.

Charge N trials total, including blanks and at most P≤N/2 independent trusted one-electron pilots in [1,3], with their source origin known. Choices may be classical and adaptive, without coherent storage or entanglement across uses. The unknown signal (an arbitrary gauge-invariant excitation independent of the sea) must be the same on every signal use. The target is z=Im H_ab for the original source, not the delayed output. For each profile let α be the exponent of 983, i.e. min(1,1/p)/2 for exp(−c x^p), or min(1,γ)/2 for sharp depths with limiting log-depth ratio γ and W_N≥1. Assume log(P+1)/log N tends to λ. The minimax expected absolute error over signals and transfer parameters satisfies

    R_(N,P) = N^(−min(α,λ/2)+o(1)).

The estimator can be chosen independently of the profile given the floor. The converse holds even revealing the profile. For bounded P risk is bounded away from zero, including unlimited blanks. The threshold P=N^(2α+o(1)) concerns preservation of the exponent, not a sufficient prefactor for a fixed error at 100000 trials.

## CGP2 · PROVED · A two-pilot clock without a complex reference row

Fix a real smooth nonnegative nonzero aperture bump c₀ supported in (−1/8,1/8), scaled small enough for all detector caps by the one-dot inverse. Its unitary Fourier transform is nonzero throughout [1,3] by positivity of the cosine on this support. Choose an interval J inside [1,3] of width b>0 so that b(2D+1)≤1. Set p(ω)=|ĉ₀(ω)|² 1_J and m=∫p>0. Pilot spectra are ĉ₀ 1_J divided by √m, multiplied by the two phases exp(±iω(D+1)). If desired replace 1_J in the amplitude by a smooth nonnegative interior taper and use the corresponding normalization in the formulas. The theorem uses the indicator, with no duration constraint on pilots.

At commanded center zero the single click excess over blank is η F(L±τ) in suitable order, where L=D+1 and

    F(s)=|∫ p(ω) exp(iωs) dω|²/m.

This follows by positive-band addition and the common loss. For 1≤s≤2D+1 the double integral gives F≥m cos(1)>0 and

    −F'(s)=∫∫ p(x)p(y)(x−y) sin((x−y)s) dx dy /m
           ≥ (sin 1) ∫∫ p(x)p(y)(x−y)² dx dy /m >0.

The last bound uses s≥1 and the sinc minimum on [−1,1]. Thus the ratio F(L+τ)/F(L−τ) is strictly decreasing with derivative magnitude bounded below on the compact delay range. This avoids a phase wrapping choice and eliminates η.

For P≥2 allocate floor(P/2) to each pilot and floor(P/2) fresh blanks to this step, leaving at least N/4 other trials. Subtract the blank sample mean, clip each excess to [η₀ m cos(1),1], invert the ratio after clipping it to its attainable interval, then divide one excess by its fitted F and clip to the gain interval. All operations are Lipschitz on these ranges. Bounded Bernoulli variance implies expected absolute errors O((P+1)^(−1/2)) for both quantities. For smaller P use fixed guesses. Pilot preparation and clock synchronization at the source are trusted resources.

## CGP3 · PROVED · Why gain error is not divided by the dark response

Center subsequent measurements at the estimated delay. Conditional on pilot data the residual translation is e=τ−τ_hat. The signal covariance becomes T_e H T_e* with unchanged band. On that band ||T_e−I||≤3|e|, so the target changes by at most 6|e| since the covariance is a contraction. This argument does not differentiate any rapidly varying detector waveform.

Process the remaining signal and blank groups using RCEG6 with unit nominal efficiency. After removing only the known row synthesis scales, the observed singles are those of A'=ηA and H'=η T_e H T_e*. Pair terms all scale by η², including the excitation four-field term. Thus the signal-minus-blank identity, its real polarization and its small-band-leakage estimates hold for the primed quantities. The quasifree blank anchor lower bound is multiplied by at least η₀. In particular the same data estimate the actual signed denominator, rather than dividing by an estimated efficiency at the start of the unstable inversion. The entire RCEG6 rate holds for η times the translated target, uniformly over the pilot data. Using N/4 or more trials in fixed proportions does not change the exponent. Divide the clipped result by the estimated efficiency only at the end. The reciprocal is Lipschitz with constant η₀^(−2), so the final risk is at most

    N^(−α+o(1)) + O((P+1)^(−1/2)).

This uses common stable loss, not independent fluctuations between settings.

## CGP4 · PROVED · Pilot necessity under any adaptive schedule

There is a smooth positive-band unit orbital g with nonzero derivative of z under translation at some time. Indeed choose a smooth packet with nonzero z using the two independent band overlap functionals (their independence follows from analytic continuation of the two compact pulse transforms). The translated target tends to zero at infinity by Fourier decay and is differentiable by bounded band. Apply the mean value theorem and translate the packet to place a nonzero derivative at zero.

Compare zero delay with source g to delay h with source T_(−h)g, at identical efficiency and background. The entire outgoing signal states are identical, as are blanks. Yet the source targets differ by at least c|h| for small h. On any common history the same selected single-electron pilot f has output pure injection overlap in absolute value at least cos h for |h|≤1, by removing the carrier 2 and using the remaining frequencies in [−1,1]. Appending the same independent sea, loss and readout cannot decrease the resulting classical affinity below this value: for the induced pilot POVM sum the Cauchy–Schwarz bounds on its matrix elements. This holds also for classically randomized choices conditioned on shared history.

By backward induction with the remaining pilot allowance the transcript affinity is at least (cos h)^P. A signal or blank step costs no affinity and a pilot consumes one allowance. Choose h=c₁/√(P+1) with c₁ small enough for the delay interval and target derivative. The affinity stays away from zero uniformly, hence total variation stays below one by a fixed margin. The common-part two-point bound gives risk Ω((P+1)^(−1/2)). In particular the source clock cannot be learned from the stationary blank alone.

## CGP5 · PROVED · The extra timing freedom does not bypass the spectral converse

Fix τ=0 and η known for this lower bound. Pilot choices and blanks are identical in conditional law under the two signal alternatives. All signal rows lie in the fixed interval [−D−1/2,D+1/2]. In RCEG2 the L¹ row bounds grow by a constant and each Taylor remainder acquires at most a fixed base to power n from the time radius. The corner derivative identity is unchanged. In STT4 the same enlarged interval multiplies each restricted increment bound by at most a fixed base to power j+1, absorbed in its D constant (unrelated to the clock radius). The tail trace grows by the interval length, and the order-2n approximation to 2i(t−r) in RCEG3 has the same exp(O(n))/(2n)! error with changed constant. Its target gap on the original pulses is unchanged. Thus the rare-cell and affinity proof still applies for 0≤γ<1, including fixed depth ≥1; the occupied floor is available. The label argument remains unchanged for exponent 1/2. This gives the independent spectral lower bound and completes CGP1.

## Limits

The spectral exponent 1/4 at a Gaussian background requires pilot exponent at least 1/2 under this clock uncertainty. At exponential occupation exponent one is needed for the pilots; this can include a vanishing fraction such as N/log N. Neither is an absolute shot recommendation. Frequency-dependent transfer, finite pilot timing accuracy, setting drift, independent review and priority remain open.
