# CLOSED · A reset constraint differs from a public cadence

## Record check

[814 CST1–3](../phase-814-clock-stagger/FINAL-MEMO.md) compares two fixed schedules. [807 MVR2](../phase-807-moving-reference/FINAL-MEMO.md) randomizes the order of standards. Here the sampling times themselves are private. [811 HDR2](../phase-811-harmonic-drift/FINAL-MEMO.md) supplies finite harmonic support. [Search limits](bibliography/README.md), [checks](checks/timing.py), [receipt](experiments/timing.txt). The signed lag construction and the no-guard comparison were developed during analysis. Priority OPEN.

## PVT1 · PROVED · Exact single-channel point boundary

One acquisition receives one fresh captured copy of the first-harmonic phase experiment. Choose a classical query (including paid pilots) and its time, with at least R>0 seconds between centers. These choices may be private and adaptive. Allow finite quantum memory, no reference tap or extra sensing between acquisitions. Keep a fixed positive score response T as in CST1. A single predetermined real phase trajectory is Ω-Lipschitz throughout the run. For point sampling, scalar and continuous field consistency are possible exactly when

    ΩR < π.

Time and acquisitions both tend to infinity. For each fixed subcritical ΩR the construction needs total time only a constant times the number of acquisitions times R. That constant need not stay bounded near π. In contrast, a public cadence R with private query assignment has threshold π/2: adjacent pairs suffice below it and independent fair ±π/2 increments interpolated linearly on the public grid erase all first harmonics at and above it by MVR3. These are different resource models.

The positive result also holds for equal translated nonnegative unit-mass averaging windows of width w<R, as the averaged phase is Ω-Lipschitz. For these windows the converse below suffices at Ω(R−w)≥π. The intervening finite-width region remains open.

## PVT2 · PROVED · One hidden trajectory defeats all adaptive schedules

More generally allow at most K synchronized inputs at each acquisition, all with the same requested phase. Set d_K=πK/(K+1). If Ω(R−w)≥2d_K, every strategy has signal-independent output under a single admissible prior. Here w=0 includes point sampling.

Use a fixed hidden grid of spacing b=d_K/Ω, starting before any windows. Give its first knot a uniform phase and use independent increments uniform on the K+1 equally spaced points from −d_K to d_K. Interpolate linearly. The real lift has slope magnitude ≤Ω. Between every pair of consecutive sensing windows the unsampled gap contains an entire grid cell since it has length at least 2b. For any fixed transcript, expand the unnormalized conditional state in its time-ordered phase characters. The last nonzero charge has magnitude at most K. A full cell immediately in the preceding gap contributes its entire independent increment to this phase average, and nothing to earlier averages. Its characteristic function kills the term. If the first charge is the last nonzero one, use the initial angle. This argument holds at each fixed realized choice of times, including time choices from earlier measurements: the instrument branch is linear in each input and its decision kernels at that transcript do not depend separately on the unknown trajectory. Integration over branches therefore preserves equality for coherent receivers as well. A uniform scalar target gives worst circular reward at most 1/2 and uniform guessing attains it. Two separated fields give the field obstruction. No physical reset of the oscillator between frames is used.

## PVT3 · PROVED · Private long lags recover the hidden correlation

Take ΩR<π. Choose integer n≥2 large enough that ΩR/n<π/(n+1). Set Δ=R/n, L=n+1 and λ=cos(π/L). In each disjoint time block consider M equally spaced hypothetical centers, with

    η=(1−1/M)cos(ΩΔ)−λ>0.

Only two of these centers are actually sampled. Write z_i for the unit clock phasor at center i (including its window average inside the exponential) and C_j=M⁻¹ Σ_{i=0}^{M−1−j} Re(z_{i+j} conjugate(z_i)), with C_j=0 for j≥M. Then C₁≥λ+η, but that lag is forbidden. Use the nonnegative polynomial

    Q(θ)=M⁻¹ |Σ_{i=0}^{M−1} z_i exp(i i θ)|²

where the index in the exponential multiplies the imaginary unit. At the L roots of exp(i L θ)=−1, λ−cos θ≥0. Average (λ−cos θ)Q(θ) on those roots. A frequency j has average zero unless L divides j, when the average is (−1)^(j/L). Pairing opposite frequencies gives

    Σ_{k≥1} (−1)^k [2λ C_{kL}−C_{kL−1}−C_{kL+1}] ≥ C₁−λ ≥ η.

Every lag on the left is legal since L−1=n. Write its coefficients as b_j and Z=Σ_{j<M}|b_j|(M−j)/M. This is positive by the inequality. Draw j with probabilities proportional to those summands, then draw a uniform starting center among M−j choices. Assign target and pilot fairly to the two selected times and multiply the normalized CPF3 target score by the conjugate normalized pilot score and sign(b_j). Conditional on the predetermined clock path the mean is the requested unit ratio times a real number at least η/Z. Second moment is 16/T². One must average the signed products before normalizing. Dates of consecutive block starts can be separated by MΔ+R so even the worst boundary spacing is legal.

For B blocks scalar squared chord loss is at most 64 Z²/(BT²η²) by normalization. The positive unknown multipliers also permit the independent edge construction of [779 LPM2](../phase-779-local-pair-minimax/FINAL-MEMO.md) as in MVR2, giving field consistency at fixed range h. This argument uses no distributional assumption on the clock. It does require the clock path to be fixed independently of the private time choices. The polynomial grid is a proof device, not free access to intermediate samples.

## PVT4 · NUMERICAL · No-guard timing comparison

Repeat the CST3 comparison changing the frame period to R=5g and the second channel delay to 4g. Keep Ωg=π/3, w=g/4 and T=2/5. There are 12500 consecutive frames with centers jR and jR+4g (shift the origin by w/2). Both channels individually have reset spacing R. No inter-pair guard is inserted. Use disjoint frame pairs with randomized target order. Only the two inner readings, separated by g, enter the estimator. Charge both copies in both frames. Over 12500R time and 100000 electrons the same normalization bound gives circular reward at least 117/125.

Any synchronized receiver with up to two copies per acquisition, a common query at that acquisition, and minimum spacing R loses all signal under PVT2 since Ω(R−w)=19π/12>4π/3. This includes privately randomized and adaptive timings, even with coherent processing. A single channel with this reset restriction is also covered. The score difference is at least 109/250 in this model. It is not a binary success probability. The physical advantage is access to a shorter gap between different queries on separate channels. A receiver permitted different simultaneous queries or independent asynchronous channels is outside the converse.

The schedule is a timing specification. A device must permit a fresh query every R per channel, the indicated stagger, identical coupling, hidden reference and the stated trace after all losses. For a bounded phase gate of CST2 the hidden controller can subtract an integer multiple of 2π at window start to put that initial phase in [−π,π], using the same lift shift throughout that window. This preserves the accumulated phase modulo 2π and requires a local wrap with no exported record. Then F=π+Ωw suffices in CST2. This is an additional hardware hypothesis. No such controller, physical reset time, or independent response calibration has been established. The receipt verifies the Fourier coefficient identity on finite grids and the arithmetic, not device readiness.

## OPEN

For two synchronized copies, private timing succeeds at least up to ΩR<π by ignoring one copy. The no-go starts at Ω(R−w)≥4π/3. Determine the synchronized optimum and the cost of short windows before interpreting a hardware comparison.
