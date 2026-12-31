# CLOSED · A full-line thermal certificate

## Record check

[Design](DESIGN.md), [precedents](bibliography/), [DBR1–3](../phase-098-delayed-bath-record/FINAL-MEMO.md), [purification](../phase-097-lost-bath/FINAL-MEMO.md). Retain the same calibrated task, with more spectator counters and a frequency-dependent bath. No global approximation in operator norm to a tracial symbol is used.

## TDR1 · PROVED · A moving phase bound

For any gauge-invariant quasifree aperture symbol C and DBR2 parameters,

    |h| ≥ 1 − g² a r − (1−η)g a.

In the vector representation follow the unit vector path exp(it dΓ(B_k)) exp(−it dΓ(B)) ξ from 0 to g. Its derivative equals the left unitary times −i dΓ(Δ) times the right evolved vector. Multiplying the path by a scalar phase with derivative of its argument equal to the instantaneous expectation of dΓ(Δ) in the right evolved vector removes the parallel component. The squared speed is the variance of dΓ(Δ) in that vector. Its symbol C_t is a unitary conjugate of C, hence Wick expansion gives

    Var = tr[C_t Δ (1−C_t) Δ] ≤ tr Δ².

Indeed in a Δ eigenbasis distinct mode covariances are minus squared off-diagonal moduli and diagonal variances are Bernoulli. Summation gives the trace, bounded by the Hilbert–Schmidt contraction inequality. Trace-class truncations converge in observable norm. The endpoint distance after this phase choice is at most g sqrt(2ar) by DBR2. Half its square bounds the modulus deficit. Apply the same thinning bound as LBF2. The scalar phase is only a proof device, since calibration estimates both real coordinates of the actual gain.

## TDR2 · PROVED · Thermal leakage into an inaccessible copy

Use a full-line thermal multiplier F(ν)=1/(1+exp(ν/τ)) with dimensionless frequency ν in cycles per aperture relative to the edge and τ=k_B Θ T/h_P (Planck constant h_P). Compress to (0,1) to get C. Let b be the largest B eigenvalue with normalized real eigenvector f. Write J=C−I/2. Frequency symmetry gives <f,Jf>=0. Put U=exp(−igB). The discarded overlap satisfies

    |D|² ≤ 1 − max(0, sin(gb/2) − 4 ||Jf||² g(a−b)/2)².

Indeed D=det(1+C(U−1)) is also the determinant of the compression of U direct sum I to the isometry with rows sqrt(C), sqrt(1−C), by cycling factors. The complementary isometry has rows sqrt(1−C), −sqrt(C). Thus its squared modulus is det(1−L*L) for L=sqrt(1−C)(U−1)sqrt(C), by multiplying the compression by its adjoint in the corresponding order. The product is at most one minus any squared unit-vector matrix element of L. Test with output sqrt(2) sqrt(1−C) f and input sqrt(2) sqrt(C) f. The resulting element is

    (exp(−igb)−1)/2 − 2 <Jf,(U−1)Jf>.

The cross terms vanish by orthogonality. On the complement of f the norm of U−1 is at most g(a−b) by the remaining trace. This proves the bound.

For b₀=a(1−10a²/36) and K=(2a+πa²/2)/(2π b₀), one has ||Jf||² ≤ K²/τ. Indeed b≥b₀ by DBR3. The band integral kernel is bounded by a and its first derivative by the integral of 2π times absolute frequency on the band, equal to πa²/2. The eigen-equation bounds the endpoint values by a/b₀ and the derivative by πa²/(2b₀). Integration by parts yields |Fourier(f)(ν)|≤K/|ν| for zero extension. The squared norm before aperture compression is bounded by integrating K²/ν² times min(1/2,|ν|/(4τ))² using the logistic derivative. Splitting at ±2τ gives K²/τ. Thus high-frequency tails are included at every finite positive temperature.

## TDR3 · CONDITIONAL · Common trial budget

Use a=3/4, g=3, η=49/50 and any τ≥8, k=64, aggregate RMS angular cost below 946/T. Keep the ideal CD1 signal parity, independent stationary inputs, exact weighting and unit standard of DBR3. The [rational check](checks/) gives |h|>0.88, sufficient for the same 12000 calibration and 88000 unknown trials, with maximum squared risk below 83 per million. Even giving the discarded-bath adaptive parity comparator exact D and 100000 unknown trials, TDR2 in the DBR3 prior bound gives worst risk above 94 per million. The comparison holds for each fixed τ, with no temperature oracle for the delayed estimator.

Post-inspection arithmetic refinement. A cubic sine lower bound at g b₀/2 failed the 94 per million check (it gave above 91 per million). The alternating series through degree seven at the same argument below one certifies the displayed stronger value. No parameter or trial allocation changed. The check uses 3<π<22/7 and π²<10.

## Scope

This is a sufficient warm spectator region. The excess source and its signal readout are separate from that bath. There is no assertion of a common-temperature device or of optimal counter count. The comparison includes no peak-slew, storage during preparation, joint detector noise or active converter calibration errors. Next test whether the same separation survives the sharp edge or fails for cooler channels.
