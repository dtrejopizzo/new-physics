# CLOSED · Reference coherence selects a minimax exponent

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the continuous [DT1341](../phase-1341-diffusion-threshold/FINAL-MEMO.md) signal and spectator, known pulse and signed covariance parameter c in [−1,1]. On every independent preparation append a fresh reference of known density σ on finitely many nonnegative integer oscillator levels. The reference and signal rotate by the same uniform angle θ on the full circle before mixing. A level j acquires phase exp(−ijθ), with a common scalar phase suppressed. The reference bypasses the pulse. The oscillator labels are excitation energies, not different electron numbers. No other system reveals θ. Allow arbitrary joint POVMs including collective readout after n trials.

## RO1342A · PROVED · Classification and attainable rates

Let k be the smallest positive odd integer with σ_{j+2k,j} nonzero for some j. In its absence the exact minimax squared risk is one (proved below). Otherwise, for fixed σ the minimax squared risk has order n^(−1/k).

For achievability undo the known two-lane evolution, then measure the balanced Gaussian record Y,Z of the signal. This inverse is allowed mathematically and does not imply feasible control. Conditional on θ the centered normal output has covariance 3.5 I plus the rotation of 2cJ in the clockwise convention of [RL1339](../phase-1339-repulsive-lanes/FINAL-MEMO.md). Put W=Y+iZ. Its second moment is 4ic exp(−2iθ). Differentiating the Gaussian generating function exp(u² E[W²]/2) gives the 2k moment as (2k−1)!! times the kth power of this second moment.

Measure the reference by a phase POVM on levels j,j+2k. In angle φ with normalized uniform measure use identity density plus the matrix unit |j⟩⟨j+2k| times exp(iφ) and its adjoint term. Eigenvalues in the block are zero and two, and integration yields identity. The conditional mean of exp(iφ) equals the conjugate of σ_{j+2k,j} times exp(2ikθ). Thus the real part of

W^(2k) exp(iφ) / ((2k−1)!! (4i)^k conjugate(σ_{j+2k,j}))

is unbiased for c^k. Conditional independence and bounded Gaussian covariance ensure uniformly finite variance for fixed σ,k. Average n copies, clip to [−1,1] and take the real odd root. The root map has Hölder constant 2^(1−1/k) of order 1/k by concavity on each half-line and Jensen across zero. Jensen on the squared error gives the asserted upper order. This construction cancels the phase for each angle separately.

## RO1342B · PROVED · Matching collective obstruction

Before the pulse give an oracle the displacement x in the coherent-state mixture of the signal, together with its conditional quantum reference. This dominates the output experiment at fixed v=14 by preparing the displaced vacuum and appending the independent spectator. In Lebesgue measure the unnormalized matrix density of this oracle is

M_c(x)=∫ f_c(R_θ⁻¹ x) U_θ σ U_θ* dθ/(2π),

where R is clockwise rotation, U the reference rotation and f_c the centered normal density with covariance sI+2cJ, s=5/2. In polar coordinates its angular dependence is a constant times exp(b sin(2α+2θ)), with b=c|x|²/(s²−4c²). The prefactor exp(−s|x|²/(2(s²−4c²)))/(2π√(s²−4c²)) is even in c. The difference for c and −c therefore contains only harmonics ±2 times odd positive integers. Moreover an odd power m of the sine contains only such orders up to 2m. Angular integration selects the level difference of each matrix entry.

If k is absent M_c=M_{−c} exactly, including at the endpoints. Their equal-prior squared risk at ±1 is at least one by averaging the two losses, attained by zero uniformly. Otherwise all Taylor terms of the difference below order k vanish. For 0<a≤1/8, each rotated density and its first k parameter derivatives are bounded in absolute value by C_k(1+|x|^(2k)) exp(−|x|²/(2·2.75)), since eigenvalues lie between 2.25 and 2.75 and each differentiation contributes at most a quadratic polynomial with bounded coefficients. Hence the Hilbert–Schmidt norm of M_a−M_{−a} obeys this bound times a^k up to a fixed constant by Taylor remainder. On the support of the diagonal of σ, both matrices dominate

m(x) I = C_σ exp(−|x|²/(2·2.25)) I

for a strictly positive constant: lower-bound the density pointwise and integrate the rotated reference to its diagonal. Zero diagonal rows vanish by positivity.

For positive matrices A,B bounded below by mI, X=√A−√B solves √A X+X√B=A−B. Taking the Hilbert–Schmidt pairing with X gives ‖X‖₂≤‖A−B‖₂/(2√m). Thus

∫ ‖√M_a−√M_{−a}‖₂² dx ≤ C a^(2k),

since 1/2.75 exceeds 1/(2·2.25). The square roots are unit vectors in the space of square-integrable matrix fields. Multiplication by a measurable effect on the left gives the oracle probabilities by tracing, and likewise for joint effects on products. Their overlap is real nonnegative by positivity, so the n-fold vector distance is at most √(nC) a^k. Outcome total variation is bounded by this distance by applying Cauchy–Schwarz to sums and differences of the two measured vectors, or by the two pure-state trace distance. Taking a=δ n^(−1/(2k)) with fixed δ≤1/8 small enough makes TV at most one half. Wrong sign costs at least a², giving worst risk ≥a²/4. This proves the exponent for arbitrary collective measurements without assuming a Gaussian decoder.

## RO1342C · PROVED · A two-level reference at finite separation

Use the equal superposition of levels zero and two, one excitation on average per trial above ground. This has minimal level count and minimal bandwidth for the parametric rate. Arbitrarily small nonzero admixture also attains the order with a deteriorating constant, so one excitation is not a minimum mean cost. Use ideal electronics. In the harmonic target of [FS1340](../phase-1340-fixed-strength/FINAL-MEMO.md), directly decode the balanced lane records as in RL1339B. The signal record conditional on θ is exactly the one used in RO1342A. For k=1 the statistic is twice the real part of W² exp(iφ)/(4i). Since the reference outcome has zero second angular harmonic, the statistic has second moment E|W|⁴/8 ≤ 114/8 by the normal fourth-moment formula (trace 7, squared covariance trace ≤2·3.5²+8). Clipping the average after 100000 independent shots gives harmonic root risk below 0.012.

The restricted oracle also keeps the reference. In the harmonic target it can be simulated from the unrotated single reduced output of RL1339A by drawing θ, rotating that lane and preparing the rotated reference. Indeed both harmonic blocks commute with common rotations and the spectator is isotropic. Thus even with 200000 independent first-lane records and fresh references the harmonic root risk is above 0.03 by RL1339B. This oracle receives twice as many references.

Take g=1, L=100000 and the smooth FS1340 pulse. Its purified single-pair error ε≤20000/L²+72/L³ holds conditionally for every angle and survives appending the reference. Hence actual joint root risk ≤0.012+634ε and restricted root risk ≥0.03−896ε. The [rational check](checks/local.py) verifies a squared-risk factor above four. This is an ideal readout with a known reference on every pair, two lane electrons per shot, no calibration drift, and the extremely long cubic duration. No realistic implementation follows.

## RO1342D · NO-GO · Energy or dimension alone

Equal superpositions on {0,1}, {0,2}, {0,4}, {0,6} give respectively blindness, order n⁻¹, blindness and order n^(−1/3). Dephasing the successful reference in its energy basis preserves all energy statistics and destroys identifiability. Independent uniform reference rotations do the same. The mechanism uses relational coherence and admits a classical latent displacement description of the signal. It is not a nonclassicality witness.

## OPEN

Price unknown coherence, alignment and pilot preparation. In particular the argument assumes a fixed reference independent of n with known complex off-diagonal entry. Determine the threshold as this coherence vanishes or jitters relative to the signal. All gates remain open.
