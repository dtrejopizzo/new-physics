# CLOSED · Causal loading at a calibrated transmission

## Record check

[702-1](../phase-702-finite-mode-buffer/FINAL-MEMO.md) admits loading. [005 DR1–2](../phase-005-detector-response/CAPTURE.md) already gives the terminal inverse and energy identity for a doublet. Here the target is a nonorthogonal filled-line contraction. [Search](bibliography/README.md). Transmission, tolerances and Young parameter were selected after risk scans. [Rational check](checks/load.py), [receipt](experiments/load.txt). No novelty or hardware verdict.

## FSL1 · CONDITIONAL · Exact one-pass loading law

Use [702](../phase-702-finite-mode-buffer/FINAL-MEMO.md) with [56,120] input band and both rails independent in hardware. In units of L, let T be its single-rail 24-row filter into the orthonormal cell basis. Write sqrt(η)T y=∫R(t)y(t)dt on [−5,5] with η=.90. Use 24 initially empty memory levels per rail. In the ideal passive Markov model with no internal rotation their one-body equation and outgoing field are

    x′=−bb* x/2+b y,     y_out=y−b* x.

The derivative of ||x||² is |y|²−|y_out|². Inverting the output relation and solving backwards gives a unitary map of the field plus memory, hence a number-preserving CAR transformation by applying the same map to annihilation modes. This assumes a single chiral input per rail and arbitrary simultaneous complex controls. Filled input is allowed.

Let D(t)=I−∫_t^5 RR* and solve W′=RR* W^{−*}/2 backwards from W(5)=I. Differentiation gives WW*=D≥.10 I since T is contractive. The locally unique solution extends across the interval by the uniform inverse and norm bounds. Then b=W^{-1}R satisfies W′=Wbb*/2, making W the terminal propagator. Terminal memory equals W(−5)x_initial + sqrt(η)T y. The initially empty levels supply the vacuum term required by the contraction. No separate bank of preloaded signal modes or second vacuum bank is required. The two 24-level banks are mixed and read at the end. This uses a programmable vector coupling, not 48 independent spatial incoming fields.

For any finite-action realization in this model, the same propagator identity implies

    ∫||b||² = −log det(I−ηTT*).

Indeed ||b||²=tr(D^{-1}D′). A target with any unit singular value cannot be loaded exactly at finite action since the terminal propagator stays invertible. T itself is strictly contractive by FMB4. The deliberate attenuation gives explicit conditioning without resolving its smallest defect eigenvalue.

## FSL2 · PROVED · Peak, slew and command energy

In the original carrier convention the FSF1 amplitude is F=1_[16,160] * ρ. Its second frequency moment is 144 times (88²+144²/12+variance of ρ). The last variance is below 9 by evenness, normalizer greater than 1/2 in z=ν/2 and bounding the second moment integrand by z² on [0,1] and z^(−6) beyond one. Since F²≤F, the impulse derivative has squared L² norm at most this moment divided by 2π. Each entry of R′ is an overlap with a translated derivative of that impulse. Bessel's inequality for the 24 cell functions bounds ||R′||² pointwise by 200000 including η. Integrating the same inequality with the derivative first restricted to the two cells gives the same bound on ∫||R′||² by Fubini since their total length is one. Translation continuity in L² gives continuous R′. Both R and R′ vanish at the buffer endpoints by compact support.

Set w=||b||². From b′=W^{-1}R′−wb/2, at an interior positive maximum of w we have w³≤4||R′||²/.10 by taking the real inner product with b. Thus ||b||<15 and ||b′||<3000 using the same cubic bound for the global maximum. Integrating the square of b′+wb/2 cancels its cross term by the zero endpoint traces. Therefore ∫||b′||²≤200000/.10. The action is below 24 log 10 <56. For a first-order coupling line with dimensionless lag .001 and command u=b+.001 b′, the peak norm is below 18 and integrated squared norm below 58 per rail. This command vanishes at the endpoints. Physical coupling and command scale as L^(−1/2), derivative as L^(−3/2), lag as .001 L. The pole is a sufficient design point. A simultaneous limit on command slew is not included.

## FSL3 · PROVED · Perturbation independent of memory dimension

For another coupling c join b to c by a straight line in control space. At any intermediate point write its coupling as a, variation h=c−b and terminal propagator W_a. With zero initial memory and a unit field y, the variation of terminal amplitude is

    ∫ W_a h (y−a*x/2) − (1/2)∫ W_a a h*x.

This follows by differentiating the linear evolution, justified by the absolutely convergent time-ordered series with integrable coefficients along the segment. The first term has norm ≤||h||₂ because W_a is contractive and the scalar factor is the average of input and output, each of norm at most one. The second is ≤||h||₂/2 by contraction of the field-to-memory map and ||x(t)||≤1. Integrating along the segment gives operator error ≤1.5||h||₂. Thus a per-rail L² coupling error ≤1/15000 suffices for operator error e=10⁻⁴. The same command error suffices for a matched lag and rest initialization by unit L¹ gain. Require isolation after the buffer and include any residual coupling through readout in the same bound on an extended interval with nominal zero coupling.

## FSL4 · CONDITIONAL · Filled-line risk including attenuation and mismatch

Allow distinct passive errors on the two rails, no cross-talk before the analyzer and empty initial memories. Their direct sum differs from the attenuated target in operator norm by ≤e. The filled background factor after the independent phase drives is a contraction before capture. The 48-output error therefore has Hilbert–Schmidt norm ≤sqrt(48)e. Its background trace after capture is at most t=(.00759+7e)² since the nominal trace is ≤η×64×10⁻⁶. The sea stays rail diagonal. The rank-one excess packet has squared norm ≤η+2e by comparing two contractions. These estimates require the error bound on the whole incoming line, not just the positive signal band.

Divide the signed update by η. Before thresholding the nominal mean is restored. The operator perturbation changes each projected packet score by at most (5/4)2e before division by expanding its quadratic form. By FSF3, the displaced counts beyond the first have mean ≤t. For the total count second moment use its largest Bernoulli component of mean ≤η+2e (the largest eigenvalue of the actual covariance is bounded by η+2e since the entire input covariance is a contraction and the loaded map differs by e). The independent remaining counts have mean ≤t, so E N²≤η+2e+3t+t².

For the driven spectral tails in FSF3 sum the two orthogonal squared norms before taking a square root, replacing 2C/32³ by sqrt(2)C/32³. Here C=.801×15/(4×.19996)+3×.801²+.801³. With δ=4/(7×4^7), the FMB3 reference error and the causal line tolerance, the calibrated effective error is bounded by

    ε=.000048+2δ+1.415 C/32³+.0001415+(t+2e)/η.

Use FRSQ4 with μ=.187, W_max=40/31, bias B=(5/4)(3/32768+W_max ε) and second moment V=(25/16)W_max²(η+2e+3t+t²)/η². In FRS2 use 2B||z||≤βμ||z||²+B²/(βμ) for estimation error z and β=.18. The identical induction with coefficient 2−β gives joint risk at most

    4[V/((1−β)μ²×50001)+B²/(β(2−β)μ²)] < .009805.

This preserves energy RMS below .10 ℏ/L for two streams of 50000 emissions under the phase 701–702 assumptions. Calibration of η, the lock box and the microscopic validity of the Markov line are assumed. The budget pays for the drift reference but not verification of those extra assumptions.

## OPEN

Price preparation and verification of empty memories coupled to a filled lead, thermal contamination, and finite readout time. A finite command norm alone does not establish that the required accuracy or reset can be realized.
