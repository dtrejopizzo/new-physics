# CLOSED · A switchable, causally stored phase pulse

## Record check

[Design](DESIGN.md), [optical and electronic context](bibliography/), [BCD1–3](../phase-109-branch-channel-disk/FINAL-MEMO.md), [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [SBC3](../phase-100-single-bath-counter/FINAL-MEMO.md). The stored disk input, auxiliary capture and density coupling are separate resources. Both the modes and the unitary differ from SCI1. WSC3 concerned the old receiver.

## CPS1 · PROVED · A continuum contrast with bounded control

On x in (0,1) measured in units T take the pair

    f_±(x)=sqrt(2) sin(πx) exp(±8πi x).

The squared envelope has Fourier harmonics 0 and ±1, so these are orthonormal. Store the real cosine and sine combinations e=(f_++f_−)/sqrt(2), o=(f_+−f_−)/(i sqrt(2)) with common intensity λ=0.96 and empty initial register by CACT1. Assume an independent stationary incident stream with Fermi multiplier at the centered edge, dimensionless temperature τ=k_B Θ T/h_P between zero and 1/8. Only its one-body density enters the moment calculations. The modes f_± are carrier bins, not hard frequency projections.

Outside offset |u|≥2 the normalized envelope's Fourier intensity is bounded by 1/[2π²(u²−1/4)²] by integrating the sine. The one-sided tail beyond 2 is thus at most 1/[6π² 2³ (15/16)²]. For the positive carrier, frequencies above 2 have occupation at most exp(−16); below 2 use the tail bound, denoting their sum by δ. Frequency reflection gives occupation at least 1−δ for the negative carrier. After capture the mean difference of register occupations n_−−n_+ is at least λ(1−2δ)>0.95. Each real mode has mean λ/2 by symmetry.

The capture column R has pointwise norm ≤2 and derivative norm ≤18π by the product rule on the two carriers. The dimensionless coupling has norm ≤10, derivative norm below 800 using the CACT1 inverse bound 5 and derivative formula of SCI1. A first-order pole time T/1000 needs peak drive below 11 in inverse square-root aperture units. Integrated action is 2 log 25. The physical coupling derivative scales as T^(−3/2).

On the next interval of length T apply the repulsive Hamiltonian divided by ħ equal to (2π/T) sin²(πt/T) n_1 n_e. Its peak slope is 2π²/T². On the occupied control branch the bath unitary is V=1−2n_e. Conjugation negates the e field and leaves o fixed, so the carrier occupations swap. This is an involution, not an approximation to the earlier sine-kernel gate. The input disk must remain stored throughout. The phase setting A reads the sign V by counting e and measures signal X. The branch setting B reads n_−−n_+ and Z=1−2n_1. Read the carrier basis via a relative quarter-phase and balanced hopping on the bath. The difference is zero for both empty and double occupation, with no postselection. For BCD1 a zero is equivalently a randomized sign in expectation.

A conservative timing is T capture, T interaction, T relative phase, T balanced rotation and two T slots for the SC2 parity converter. Apply a sin² envelope for each rotation of absolute angle ≤π/2 with peak at most π/T and slope π²/T². The mixer acts on the one-particle sector by an off-diagonal Pauli generator with area π/4. Inactive stages may idle. Counting and reset latency are additional. Assume control isolation, no unintended memory loss and an available phase reference up to the error budget below.

## CPS2 · CONDITIONAL · Weak certification with possible history dependence

Use private fair inputs ±1/9 on the disk and fresh independent choices A with probability 4/5 and B otherwise after interaction. No input tags or future choices reach a putative parent. Score A by the input sign times the two measured signs. Score B by the carrier difference times Z. These scores lie in [−1,1]. In A, measuring V cancels the conditional sign exactly since V²=1. In B, the two equally populated signal branches give opposite differences by the swap. Thus the ideal means are 1/9 and at least 0.95, respectively. No signal axis depends on the bath label.

For the null, assume conditional on history the observed trial law is within total variation ε=0.002 of some BCD1 common instrument with the specified private inputs and trusted axes. For power, assume the same distance to the target trial law. These are separate hypotheses. They include control, readout, preparation and missing-event errors jointly, with missing events assigned a fixed legal output. The test requires independent verification of this trust envelope, especially input isolation. The null bound follows by support of the disk,

    E score ≤ sqrt((4/45)²+(1/5)²)+2ε < 0.223.

Under the target the mean is at least 4/45+0.95/5−2ε > 0.274. Reject above 0.248 over 25000 trials. The smaller gap is at least 0.025. Conditional Hoeffding gives either error at most exp(−25000 × 0.025²/2)<0.001 by iterating the bounded conditional exponential moment. This is a trusted instrument test. The conclusion does not exclude arbitrary classical communication or untrusted measurements.

## CPS3 · CONDITIONAL · Estimation with the remaining 75000 trials

For fresh copies of one unknown w with |w|²≤1/72, use only A with uniform independent choice of X or Y. Multiply the parity by V. Estimate w by averaging twice this corrected sign along the chosen coordinate and projecting to the disk. The ideal conditional mean is w by cancellation. Assume the complete conditional law at each requested axis stays within ε of the target, uniformly over w and histories. Each coordinate of the averaged conditional mean has bias bounded by 2ε. The centered martingale average has mean squared norm at most 4/75000 by orthogonality of increments. Minkowski and nonexpansive projection bound worst squared error by

    (2/sqrt(75000)+2 sqrt(2) ε)² < 172 per million.

Run this block regardless of the test outcome. This is an unconditional risk guarantee within the alternative model. It is not learned from a successful test. The 25000 weak probes include the source standards used in the test. No additional empirical detector calibration is included. A device with unrestricted unknown gain outside this envelope is not covered.

For the nominal identical gate and capture, discarding the bath multiplies w by D=1−λ=0.04. Even with all 100000 samples, exact knowledge and any per-shot signal POVM with classical adaptation, the SBC3 prior bound gives

    4/[100000 D²/(1−D²/72)+288π²] > 1310 per million.

This comparator is downstream of the same compulsory pulse. It does not cover altered apparatus that leaks additional information to the signal, or a receiver bypassing the gate. The [rational check](checks/) certifies the margins.

## Falsification and next dependency

The pulse deliberately converts an otherwise accessible phase into an environmental correlation. Bypassing it and measuring ideal X,Y directly already achieves risk at most 4/100000. Also, A alone has a classical phase explanation. The test uses B to exclude a common instrument across choices and does not prove that excluding it is necessary for A's advantage. At tracial filling the swap difference vanishes. These controls rule out inferring a universal advantage or a violation of ordinary preparation uncertainty.

Next remove oracle precision on the receiver response and compare reconstruction with a calibrated reference using the same shot budget. Physical feasibility of the storage lifetime, tunnel control, symmetry-breaking conversion and density pulse remains open.
