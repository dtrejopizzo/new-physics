# CLOSED · Harmonic certification of a reset aperture

## Record check

[1003](../phase-1003-physical-transfer-envelope/FINAL-MEMO.md) route 1003-1 reopens with finite frequency tests. Preserve PTE1–4 and [1002](../phase-1002-stationary-orientation/FINAL-MEMO.md) SO1002C except for replacing the scalar pole and matrix tolerances by a certificate for the composed linear plant. [Design](DESIGN.md), [search](bibliography/), [exact program](checks/grid.py), [receipt](experiments/grid.txt). Thresholds selected after bounding the derivative energies. There are no measured device data here.

## STC1 · PROVED · A finite test with memory and gain bounds

Use original dimensionless units. Let G be the causal real two-component convolution measure from the intended coupling c to the realized coupling before carrier modulation. Thus if the actuator maps command c+c' by transfer H, the tested transfer is Ĝ(ξ)=(1+iξ)H(ξ), using the unnormalized Fourier transform of the impulse response. Require a finite matrix measure with variation measured in operator norm. Start at rest, with c supported on [−6,6]. For each permitted plant require

* total variation ≤2 and variation on [12,∞) ≤10⁻⁵,
* one common real orthogonal O for the four commands, with ‖Ĝ(kπ/12)−O‖op ≤0.0001 for k=0,…,31 and ≤0.02 for k=32,…,127.

Use complex matrix norms including measurement uncertainty. Real impulse responses supply negative frequencies by conjugation. The same O must work throughout calibration and science. The certificate permits arbitrary variation between harmonics consistent with the measure bounds. The conditions are nonempty: the nominal first-order command response H=O/(1+iξ) gives G=O δ₀. To exhibit genuine dispersion, G=O[(1−a)δ₀+aδ₁] with a=1/25000 satisfies both bands and the memory bound, realized by parallel direct and delayed first-order paths.

Periodize the intended c with period 24. Let c_k be its Fourier coefficients normalized by 1/24. In one period the squared discrepancy from O c is exactly

    24 Σ_k ‖(Ĝ(kπ/12)−O)c_k‖².

This follows by integrating each coefficient against the finite measure and applying Parseval. By STC2, 24 Σ |kπ/12|⁶ ‖c_k‖² ≤1.1² and the unweighted energy is log 4 <1.184². The middle band starts above 8 and the unmeasured tail above 32. The norm of the discrepancy multiplier on the latter is ≤3. The three disjoint bands therefore give squared error at most

    (1.184·0.0001)² + (1.1·0.02/8³)² + (3·1.1/32³)² < 0.000162².

For times in the current aperture only delays ≥12 can bring in an earlier periodic copy. For each such delay the L² norm on the aperture of the shifted previous copies is at most 1.184, since the aperture is shorter than a period and prior supports are disjoint. Integration against variation bounds the reset versus periodic discrepancy by 1.184·10⁻⁵. No periodic physical input or additional shots are needed for this comparison.

The exact PTE1 capture contraction then gives a science cell error below 0.00028184 including the PTE3 timing term 0.75·0.012². Reference cells require no timing term. With the PTE4 thermal bound Θ≤0.0025, the same block assumptions, reset, efficiency and controls, the orientation and science proof gives worst mean absolute error below 0.082 on the continuous θ family. The 100000 trials include the orientation stage. The transfer bounds are prior engineering specifications. Obtaining them experimentally is not charged or established here.

## STC2 · PROVED · Exact derivative budget

Write p=(a,b) for the real and imaginary polynomial profiles in y=t/6 of the nominal baseband row. Here a=(1−y²)³ and b is either 3ya or 12y²a, up to sign. Set S=∫|p|² over [−1,1] and

    h=1/4+(3/(4S))∫_{−1}^y |p|²,    c=√(3/(24S)) p h^(−1/2).

Each profile vanishes to order at least three at both endpoints. Thus c and its first two derivatives patch continuously to zero, including in the periodic extension. Its third weak derivative is the piecewise ordinary derivative with no surface measures. Define P₀=p and P_{j+1}=h P_j'−(j+1/2)h'P_j, using y derivatives. By induction the jth y derivative of p h^(−1/2) is P_j h^(−j−1/2). Consequently

    ‖c'''‖² = 3/(4 S 6⁶) ∫ |P₃|²/h⁷ dy.

The linked program integrates the polynomial numerator exactly on 32 equal intervals, dividing by the seventh power of h at each left endpoint, a lower bound by monotonicity. The resulting strict upper bounds are 0.2200 for the odd reference and 1.2046 for the even science row. Both are below 1.21. All derivative and spectral norms here refer to the coupling before the known carrier.

## STC3 · NO-GO · No finite grid can replace delay information

Remove only the tail variation condition. The composed plant O δ₂₄ has unit variation and agrees exactly with O at every grid harmonic, even beyond the tested band. After reset it delivers zero coupling throughout the window. With a vacuum auxiliary and no extra leakage the transcript is independent of θ and minimax absolute risk is one. This is a causal delayed first-order actuator on the actual commands.

Even changing to any finite set of frequencies with positive tolerances cannot certify recovery without extra restrictions. For m frequencies place the fractional parts of the m-vectors n·24ξ/(2π), n=0,…,K^m, into K^m equal subcubes of the unit cube. Two fall in the same subcube. Their positive index difference times 24 gives a delay at least 24 and phase error at most 2π/K at every tested point. Choose K larger than 2π divided by the smallest tolerance. This counterexample preserves passivity of the delay and the command transfer gain bound. Its failure is temporal access, not loss of spectral amplitude.

## OPEN · Experimental scope

The three numerical bands are sufficient conditions, not accuracy estimates for a fabricated receiver. Independent sign transfer, unknown nonlinear memory, in-trial variation and finite-shot identification of G are outside this theorem. A useful next test is whether direct time-domain calibration of the four actual commands can remove the independent tail assumption at a competitive total resource cost. Independent priority review remains open.
