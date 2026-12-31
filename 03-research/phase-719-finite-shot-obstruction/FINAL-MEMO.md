# CLOSED · A finite shot exclusion for the high carrier disk

## Record check

[718-1](../phase-718-ringdown-clock/FINAL-MEMO.md) leaves finite conditioning open. Earlier route searches include qubit simulation and spectral tails. [Search limits](bibliography/README.md). The numerical region and logarithmic refinement were selected during analysis. These are dimensionless stress parameters without a laboratory fit. [Exact arithmetic](checks/budget.py) and [receipt](experiments/budget.txt). Priority open.

## FSO1 · PROVED · Common transcript mass for a continuum

Keep the filled-line experiment of RDC2 with independent preparations, an initially empty dot per shot and classical filter memory. Fix the nuisance or reveal it to the receiver, independently of the unknown disk parameter z. For each realized history and setting, let w be the real terminal kernel, q its squared norm and s the squared norm of its orthogonal projection onto the two positive-frequency signal orbitals. Reality gives s≤q/2 by Plancherel. The ideal conditional click probability is

    q/2 + s tr(R_z P),

where R_z is the two-dimensional disk density of PLM2 and P the projection onto the normalized projected vector in signal coordinates (arbitrary for s=0). This follows by inserting the filled sea plus the signal covariance into the terminal occupation. Since q≤1, simulate by a coin of weight s followed on success by the signal-plane projective test P. Otherwise output a click with probability q/[2(1−s)]. Classical readout errors can be appended unchanged. Blanks use only parameter-independent outputs. Thus an unrestricted signal-plane receiver with the same known classical response can simulate this record. The resource cost of actually implementing P is outside this comparison.

If s≤b<1 uniformly, pad the signal branch to weight b by sometimes running the common branch on success. Use independent flags across shots. With probability (1−b)^N no signal test occurs. Conditional on this event the entire adaptive transcript, including the chosen controls, is independent of z by induction. Under the uniform prior on the unit circle the conditional mean squared complex loss is at least one, since the prior mean is zero. Even revealing the flags cannot remove this contribution. Therefore

    inf_est sup_|z|≤1 E|estimate−z|² ≥ (1−b)^N.

This bound holds also for randomized policies and early stopping by padding. It does not assume the dot physically makes a random projective measurement.

## FSO2 · NO-GO · A 100000-shot region

Use aperture duration T as the time unit, rescaling coupling by √T and angular frequencies by T. Take pole time T and physical drive v after gain and clock distortion, so c'=v−c on [0,1]. Assume 0≤v≤1, continuous piecewise linear with at most 16 interior slope changes and |v'|≤4. Allow arbitrary knot positions, perfect calibration and any initial filter value in [0,1] known from classical history. The linear equation keeps 0≤c≤1. This includes a subset of the 718 designs with rescaled pulse amplitudes, and permits unrestricted timing within these caps.

Use the doubly constrained family of RDC2. Before modulation, the two orthonormal templates have angular spectra within [−32,32] and zero jets through order two at both aperture ends. The interpolation proof of CLK2 and RDC2 works inside any two disjoint open positive subbands of (0,32) with even extension. Thus this is a nonempty class. Take carrier L≥400. For any normalized complex combination j of templates, Plancherel gives ||j^(k)||₂≤32^k. Fourier inversion and Cauchy–Schwarz give ||j||∞≤√(32/π)<4.

Write D=exp(−∫_t^1 c²/2), w=Dc. On open linear cells |c'|≤1, |c''|≤5 and |c'''|≤5. Differentiating gives

    w'/D = c' + c³/2
    w''/D = c'' + 2c²c' + c⁵/4
    w'''/D = c''' + 4c(c')² + (5/2)c²c'' + (9/4)c⁴c' + c⁷/8.

The respective absolute bounds for w derivatives are 3/2, 29/4, 191/8. Only w'' among these first two derivatives jumps, by D times the change in v'. Thus total jump magnitude is at most 128. Integrate the overlap of w with exp(iLt)j three times by parts. All outer boundary terms vanish by the template conditions. Interior terms use only the w'' jumps. Applying the product rule and the unit-interval L¹ to L² bound yields

    L³ |overlap| ≤ 128·4 + 191/8 + 3(29/4)32 + 3(3/2)32² + 32³ = 308863/8.

Maximizing over normalized combinations bounds the projection norm itself. Consequently s≤b=(308863/8)²/400⁶. At N=100000 even 1−Nb exceeds 0.96. For comparison the constant zero estimator has worst risk one. To reach worst risk at most 1/2 requires

    N ≥ log(2)/(−log(1−b)) ≥ (1−b) log(2)/b.

The second inequality follows by integrating 1/(1−x) up to b. Integrating the first eight terms of the geometric series for 2/(1−x²) from zero to 1/3 gives a strict rational lower bound for log(2). Rounding up gives at least 1904731 shots. This is necessary only. It does not certify feasibility there.

## Next dependency

This excludes a specific high-carrier architecture even with perfect calibration. The absolute risk bound does not compare every relative Fisher ratio. Test a lower carrier and a source selected for substantial in-window norm with the same real control caps. Determine whether the finite-device bottleneck lies in aperture concentration, frequency mismatch or signal-plane access. No universal ceiling follows.
