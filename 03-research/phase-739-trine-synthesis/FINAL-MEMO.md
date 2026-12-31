# CLOSED · Startup prevents matched trine synthesis

## Record check

[738-1](../phase-738-matched-plane-risk/FINAL-MEMO.md) grants arbitrary mode choice. [722](../phase-722-phase-contrast-optimum/FINAL-MEMO.md) prices a contrast optimum. Here we ask about overlap with prescribed modes and all tight frames, allowing detuning beyond the original cap for the obstruction. [Search limits](bibliography/README.md), [check](checks/load.py), [receipt](experiments/load.txt). The early cut, phase sample and numerical margins were selected after exploratory grids with floating point warnings. Only the decimal enclosures enter the argument. Priority OPEN.

## TSY1 · NO-GO · The three individual modes

Use dimensionless aperture [0,1], rested c(0)=0, c'=v−c, command 0≤v≤1, zero endpoints and slew at most four. Allow any absolutely continuous waveform under these caps, relaxing knot limits. Let w=c exp(−∫_t^1 c²/2) as in [720](../phase-720-low-carrier-disk/FINAL-MEMO.md), q=∫w² and allow an arbitrary phase. Match the pulse-2 weight q in [.10497155,.10497161] of MPR2 exactly (the interval only encloses the specified weight).

The command is pointwise bounded by min(4t,1,4(1−t)). This is pulse 2. The positive exponential convolution preserves order and any strict difference on a positive-measure set strictly lowers ∫c² and hence q. Thus the envelope is forced. For any unit target ψ the best squared normalized overlap even allowing arbitrary measurable phase is

    (∫ w |ψ|)²/q,

by triangle inequality and phase alignment. For the ordered MPR2 trine the upper bounds are .941, .574, .574 respectively. These concern squared overlap of one-particle modes, not information ratios.

Write u,v for the real envelopes of the orthonormal columns e₁,e₂ of MPR2 after carrier removal (v here denotes an envelope). Then the magnitudes are |u+v|/√2 and √((u²+v²−uv)/2) twice. The first sum has opposite signs at .3 and .4. Its analyticity implies a sign-changing isolated zero, preventing continuous phase alignment across it since w is strictly positive inside. For angle 4π/3 the target phase derivative at .66 is

    5 + (√3/2)(uv'−vu')/(u²+v²−uv) > 10.519.

This follows by taking the imaginary logarithmic derivative of exp(5ix)(u+exp(−iθ)v), x=t−.6. The denominator is positive there. Continuity gives an interval exceeding the cap ten. Conjugating the drive convention leaves the absolute-speed obstruction unchanged.

## TSY2 · PROVED · Frame-independent early energy bound

Take any probability ensemble of unit targets in the windowed plane S with average projector P_S/2. The uniform trine has this property by cancellation of the three roots of unity. Let p be a target's mass on [0,.3] and z the mass of its normalized detector mode there. Averaging p gives the integral of (u²+v²)/2 on that interval, above .2762. For any pairing of targets and devices, Cauchy–Schwarz on the interval and complement bounds squared overlap by

    F(p,z) = (√(pz)+√((1−p)(1−z)))².

This function is jointly concave. Expand F=1−p−z+2pz+2h(p)h(z), h(x)=√(x(1−x)). Since h''=−1/(4h³), the diagonal Hessian entries are negative and the determinant is nonnegative exactly when |4h(p)h(z)+(1−2p)(1−2z)|≤1. This is the dot product bound for two unit vectors. Extend by continuity.

For pole time τ in aperture units, τc'=v−c gives w≤c≤t/τ even allowing a nonzero initial command. With command starting at zero and slew four, w≤2t²/τ. Thus z is bounded by .3³/(3qτ²) or .8·.3⁵/(qτ²) respectively. At τ=1 these caps lie below the target average. Jensen and monotonicity toward the diagonal bound mean squared overlap by .936 and .837 respectively, regardless of phase speed, command endpoint or knot budget. In particular, reaching the **average early mass** at the specified load requires τ<.558 or τ<.260 respectively. These necessary tests do not guarantee exact synthesis. In fact a rested continuous output vanishes at zero while some tight-frame targets have nonzero endpoint value, precluding exact equality at any positive τ.

## Enclosures

Use [721](../phase-721-local-signal-comparison/FINAL-MEMO.md) Gram intervals expanded by one last unit as in MPR2. Explicitly U=6 sinc(3x), V=16x sinc(4x)sinc(x), u=U/√a, v=(V−rU)/√s with MPR2 notation and sinc(y)=sin(y)/y. Taylor remainders at |y|≤3 after degree 48 are below 1e−38 by the alternating tail. Decimal arithmetic at precision 48 with interval padding 1e−35 covers the series and operations on these bounded arguments. The spectral integrals give |U|≤6, |V|≤4, |U'|≤9, |V'|≤16. With √a>5, |r|<.1, √s>2.8, this gives |u|,|v|<2 and |u'|,|v'|<7. Thus the derivative of the mean energy density is bounded by 80 and the products w times target magnitude are Lipschitz with constant 40 using |w|≤1, |w'|≤1.5. This includes zeros by the reverse triangle inequality. The midpoint integral error is at most length times the Lipschitz constant divided by 4N. The computed w at a midpoint has additional error ≤1/N² by [FDB1](../phase-736-fixed-detuning-band/FINAL-MEMO.md) with aligned N=6000. Charge 4/N² in each overlap integral. All external scalar accumulation errors are below 1e−25 even allowing 1e−34 per step and 10⁴ steps with amplification 10⁴. The carrier derivative check uses the differentiated trigonometric formulas away from zero.

## Next dependency

These failures do not exclude different modes giving identical probabilities on the disk. Compare the reachable affine click rows directly, including the compressed sea and calibration, before inferring a risk penalty. No experimental validation, novelty or universal ceiling follows.
