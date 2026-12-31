# CLOSED · Monitored relaxation and analog folding

## Record check

[563-1 and 563-2](../phase-563-blind-delay-screen/FINAL-MEMO.md) reopen with an explicit conditional setting law. [Search limits](bibliography/README.md). Monitor threshold, noise levels and tolerances chosen after design. This is a classical stochastic controller model in normalized units, without a measured noise spectrum.

## TDC1 · CONDITIONAL · Refresh despite memory

Model a voltage in units of one folding period by a linear dissipative mode with relaxation time τ>0, offset μ and equilibrium variance S². Assume the Gaussian transition over Δ has the form

    X_next = a X + (1−a) μ + σ Z,    a=exp(−Δ/τ),    σ²=S²(1−a²),

with independent standard normal Z fresh after commitment. For instance the solution of dX=−(X−μ)dt/τ+√(2S²/τ)dW has this law: multiplication by exp(t/τ) gives a deterministic exponential kernel on each new Brownian increment interval. Independent Gaussian step sums have variance equal to the integral of the squared kernel, yielding the stated variance by mean-square convergence. This is a physical hypothesis about the controller. No assumption of a uniform initial phase or independent successive voltages is required.

Map X to s=32 min(y,1−y), y=X modulo one, then permit an increasing absolutely continuous distortion of [0,16] onto itself with derivative between 0.99 and 1.01. Its choice may be predictable, independent of the fresh noise. Hold the resulting analog scale throughout one probe. With σ≥0.4 the conditional total variation distance of s from uniform is below 0.06. Indeed at any fixed preceding history the wrapped transition has Fourier amplitudes exp(−2π²σ²n²), from the normal characteristic function (integration by parts gives φ'(t)=−tφ(t) for a standard normal). The series is absolutely convergent and identifies the density by trigonometric polynomial density. Half the integrated absolute deviation is at most Σ_{n≥1} r^(n²) ≤ r/(1−r), r=exp(−2π²·0.4²). Folding pushes uniform to uniform and cannot increase variation. Distorting the uniform law changes it by at most 1/99 by the inverse derivative bound. The [check](checks/thermal.py) adds these bounds. Mixing over unobserved histories preserves them. The controller has no source feedback, so this works also conditional on spectral energy.

For any requested innovation level c<S this requires Δ≥−τ log(1−c²/S²)/2. At S≤c no finite interval attains it. As a concrete normalized example S=1 and Δ=τ log 2 gives a=1/2 and σ²=3/4. A conservative schedule adds 32Δ per spectral shot if refresh cannot overlap probing. The controller must keep the stipulated transition law between samples, for example by choosing Δ at least the probe duration and holding a separate sampled output. Neither settling time nor implementation of the folding circuit is demonstrated.

## TDC2 · PROVED · A finite innovation monitor under that law

Use 1000 calibration transitions with the same known a, fixed unknown μ and same σ as during probing. Record the 1001 endpoints with deterministic absolute error ≤0.003 in voltage units. Reject calibration on overflow. For each step compute Y_i=X_i−aX_{i−1} and form 500 differences D_j=(Y_{2j}−Y_{2j−1})/√2, using the measured values for the actual rule. Without readout error the D_j are independent N(0,σ²) even with an unknown initial voltage. Each measured difference deviates by at most 4·0.003/√2<0.01. The same absolute bound holds for the root mean square by the triangle inequality.

Pass if measured rms ≥0.50. When σ≤0.40, passing requires true rms ≥0.49. When σ≥0.60, failing without overflow requires true rms ≤0.51. Each error probability is below 0.0001. For σ=0 the first case is immediate. Otherwise the sum of squared standardized differences has moment generating function (1−2t)^(−250) for t<1/2 by Gaussian integration. Optimizing Markov with t=(1−1/v)/2 at v=(49/40)² or (51/60)² gives exponent 250(v−1−log v). Integrating (x−1)/x from one to v lower bounds it by 250(v−1)²/(2 max(1,v)). The [receipt](experiments/thermal.txt) uses rational exponential partial sums. The interval between 0.40 and 0.60 is a power indifference region. Calibration estimates innovation strength within the model. It cannot establish Gaussianity, coefficient stability or the analog transfer function.

## TDC3 · CONDITIONAL · Combined test

Reserve 1000 transition slots before 40000 spectral, 10000 pilot and 49000 direct attempts. This counts 99000 electron or pilot attempts plus 1000 controller intervals. Probe refresh and the initial endpoint read remain separate operations. Require calibration pass and both original flag tests, and at least 3479 direct clicks. Keep the BDS3 fine-stage and discrepancy assumptions, CSW independent inputs, pilot transfer and alternative quality. Assume no monitor overflow for the power bound.

If σ≤0.40, false certification is bounded by the monitor pass probability alone. Otherwise TDC1 gives the required conditional screen bound even after the monitor. For outside mass ≥0.000204 the spectral flag probability is conditionally at least 8/40000 given previous shots by BDS3, so coupling by successive uniforms gives the same lower binomial domination. The pilot case remains as in CSW2. In the remaining null case the direct mean is ≤0.066999. At σ≥0.60 the clean alternative mean is ≥0.077328 with the same two audit failure bounds totaling 0.0004 by the pair union argument. The [calculation](checks/thermal.py) uses the CSW3 tail exponent at 0.071 with 49000 trials. Both direct tails are below 1/240. The initial rounding to 1/220 was insufficient for the combined power proof. The tighter bound with unchanged rule gives 1/240+0.0004+0.0001<0.005. Soundness uses the maximum over the population cases, also below 0.005.

## TDC4 · NO-GO · An upstream monitor does not certify analog delivery

Keep the exact voltage process and monitor. Insert an unmonitored quantizer after the fold, rounding s onto a grid of spacing 16/2^b for integer b≥1. All calibration transcripts have the same law. At a fixed exact fine scale 16, shifting u by 2^b leaves every coarse and fine controlled phase identical for every realized grid value. An arbitrarily distant translation by a multiple therefore passes the spectral audit as often as a clean packet. This violates the TDC1 transfer assumption while evading every observation of the upstream voltage alone. It does not prove equality of direct time records.

## OPEN

Test whether the delivered scale can be bounded by a physical transfer law or whether independent incident-energy control is needed. The analog controller, fine pointer and pilot response have not been experimentally validated.
