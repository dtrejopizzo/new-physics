# CLOSED · Sharp loss under the message trace constraint

## Record check

[240-1](../phase-240-tilt-overlap/FINAL-MEMO.md) reopens by removing the passing partial trace constraint at fixed sender. [JFD5](../phase-224-joint-flag-decoding/DUAL-LOCALITY.md) concerns a different fallback alphabet. Use [SRG1](../phase-230-saturation-rigidity/FINAL-MEMO.md), [ACP1](../phase-226-channel-polar/FINAL-MEMO.md) and [FPT1](../phase-222-finite-phase-test/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## PPR1 · PROVED · A sharp comparison for arbitrary complex harmonics

Let H be the first Fourier coefficient in the signal angle of the unnormalized state on message qubit Q and late reference R in the late pass sector. Then Tr_Q H=0 by local trace preservation before transmission and independence of the reference from the signal. All early flags are summed here. For any finite R let P(H) maximize Re tr(U* H) over unitaries with Tr_Q U=0. Then

    (2/3) ‖H‖₁ ≤ P(H) ≤ ‖H‖₁.

Indeed, for each Pauli axis i retain only the off-diagonal blocks in that message basis by E_i(H)=(H−σ_i H σ_i)/2. Their separate polar unitaries extend on kernels and give a single off-diagonal unitary attaining ‖E_i(H)‖₁ against H. Each traceless Pauli term survives twice, so Σ E_i(H)=2H. Apply the triangle inequality and take the largest of the three. The upper bound is trace norm duality. For reference dimension two, SRG1's simultaneous singular bases give the converse representation: P(H) equals the maximum compressed trace norm over all message axes, since any allowed unitary is off diagonal in some basis as in [TFL1](../phase-239-tilted-flags/FINAL-MEMO.md).

For the fixed ACP1 sender write F for the sum of trace norms of the two other late harmonics. Full and restricted scores normalized by 1/(2√2) are 2(F+‖H‖₁) and 2(F+P(H)) by the independent pilot factor 1/√2. Thus the same fraction applies to the total, with the whole failure contribution retained.

## PPR2 · PROVED · Classification for Hermitian correlations

For two qubits with both partial traces zero and H Hermitian up to phase, remove that phase and write H=Σ T_ij σ_i tensor σ_j with T real. Let x≥y≥z be its singular values. Then

    ‖H‖₁=max(4x,2(x+y+z)),    P(H)=4x.

Real singular bases can be made proper rotations by signing the last singular value. They are realized by local qubit conjugations since exponentiating a half-angle Pauli generator implements any axis rotation. In these bases XX and YY commute with joint sign pairs a,b=±1 each once (the four joint projectors have trace one), and ZZ=−XX YY. The eigenvalues are ax+by−ab(±z). Summing magnitudes gives 4x when x≥y+z and 2(x+y+z) otherwise. Every planar compression projects T on the left to rank at most two, hence yields four times its largest singular value. This cannot exceed 4x and is attained by retaining a leading left direction. In particular the worst nonzero fraction 2/3 occurs exactly at x=y=z. [Exact controls](checks/price.py).

## PPR3 · PROVED · Attainment with no discarded flags

In the ACP1 trial measure one signal copy in the X basis. Its plus probability is (1+cos x)/2 for angle x. On early pass send the reference qubit unchanged on plus and apply a uniformly chosen nonidentity Pauli on minus. Use the ideal-pair basis of ACP1. All operations preserve the fixed rail charge, and local randomness can be purified locally. Send a maximally mixed qubit on early failure. Ignore the second signal. No outcome travels separately.

Let B denote the ideal Bell projector. Pauli images are orthogonal since their overlaps are normalized Pauli traces. The double pass input kB+(p−k)I/4 therefore yields

    H=(k/4)(B−(I−B)/3).

The white part is unchanged, mixed flags have maximally mixed local input and all double failures are signal independent. Thus F=0. The full normalized score is k and the restricted score 2k/3 by PPR2 since B=(I+XX−YY+ZZ)/4. This attains PPR1 for every b>0 in the model. In particular no fixed-sender lossless polar reduction holds. The full score is at most 1/2 and gives no advantage over bypass.

## PPR4 · PROVED · A necessary quadrature test beyond the counterexample

Let H_j denote each unnormalized late harmonic including failures, with signal-independent flag probabilities p_j. For every choice of phases φ_j,

    normalized score ≤ 1 + 2 Σ_j ‖Im(exp(iφ_j) H_j)‖₁,

where Im is the Hermitian imaginary part. Indeed each conditional output is a trace-preserving channel on the two signal copies: conditioning the independent resource on a late flag commutes with all early operations. By FPT1 the Hermitian part of the rotated input harmonic has eigenvalues ±1/4,0. Its image has norm at most 1/2 by applying positivity and trace preservation to the positive and negative parts. Multiply by p_j and sum, then use the trace norm triangle inequality. Hence harmonics Hermitian up to independent phases cannot beat one. This secondary test requires no zero message trace restriction on the decoder.

## OPEN

Determine whether a non-Hermitian harmonic can both force a strict polar loss and surpass the globally optimized planar benchmark. The fixed-sender example cannot decide that comparison. No unrestricted threshold or experimental advantage follows.
