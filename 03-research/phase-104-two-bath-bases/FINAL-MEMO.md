# CLOSED · A common hidden disk is more restrictive than separate phase models

## Record check

[Design](DESIGN.md), [sources](bibliography/), [SCI1–3](../phase-103-stored-interaction/FINAL-MEMO.md), [CD1](../phase-083-correlation-disk/FINAL-MEMO.md). The new observable is a second, incompatible bath basis. This is a trusted-signal steering test. Neither Bell locality nor Gaussianity alone is the tested hypothesis.

## TBB1 · PROVED · Classification in the repulsive gate range

Use the disk standard w=1. The signal axes measure the two anticommuting CD1 reflections and their planar rotations, with phase convention identifying unit conditional vectors with complex phasors. A common hidden disk means one setting-independent distribution of vectors z of norm at most one, arbitrary bath response probabilities depending on the setting and z (with extra randomness allowed), and conditional trusted parity mean Re(conjugate(u) z) for requested unit axis u. Any local hidden signal state has this form since each unit linear combination squares to identity. The standard is pure on the logical qubit, with the CD1 multiplicity left mixed.

Let the stored bath density have one-particle block ρ with diagonal entries A,B and off-diagonal r. Only equal-number blocks affect these records. Put U=diag(exp(−iα),exp(−iζ)) on that sector, with nonnegative angles and α+ζ<π. For every number-preserving bath measurement and all trusted axes a common model exists exactly when

    r=0 or α=ζ.

If either holds the number-dephased density commutes with the gate. Sample their common eigenvector, use its phase for the signal and its Born probabilities on the bath. This works even with degeneracies. Conversely, the occupation setting reports a word j whose conditional signal vector is the corresponding phasor u_j, among 1, exp(−iα), exp(−iζ), exp(−i(α+ζ)). Mean one along u_j forces z=u_j almost surely on that word. Put m=(α+ζ)/2, h=(α−ζ)/2, c=cos h. Along u=exp(−im) every allowed vector thus has projection ≤c, since cos m≤c.

In the other setting use the rank-one effect E onto a balanced superposition in the one-particle sector, with relative phase chosen so E_21 r exp(−ih)=|r|/2. Complete by its orthogonal partner and the other charge sectors. A passive two-mode rotation followed by counts realizes this basis. For this event write q for its unconditional probability and M for its unnormalized parity mean along u. The conditional branches have bath blocks ρ and UρU*, with cross block Uρ, by the equal rail populations of the standard. Hence

    q = tr E(ρ+UρU*)/2 = (A+B)/2 + c |r|,
    M = Re[exp(im) tr E Uρ] = c(A+B)/2 + |r|,
    M−cq = |r| sin² h.

The last expression is strictly positive in the remaining case. Other outcomes contribute zero to this linear contrast and remain in the denominator. Both settings are needed because SCI3 simulates each separately. This proves the equivalence in the stated angle range.

## TBB2 · PROVED · Robust inequality

Let f be the probability of negative parity in the occupation setting when using axis u_j for word j. For any common model and any t>0,

    M − (c+t)q ≤ f/t.

Indeed couple both hypothetical bath responses conditionally on the hidden variable, and include the occupation word j. The mean square distance from z to u_j is at most 4f by expanding the square. The projection excess on the other event is at most this distance before squaring. Cauchy–Schwarz gives M−cq≤2 sqrt(q f), then complete the square. The axis may be selected after the bath response if the trusted apparatus implements only the specified observable without extra signaling to the state. This requires additional signal retention or equivalent trusted readout. It is not a spacelike Bell experiment.

## TBB3 · PROVED · The centered cold stream supplies coherence

Use the two real SCI1 modes e,o with exact common capture intensity 0.96 and initial empty auxiliary register. For two modes |r| equals the modulus of the off-diagonal one-body contraction since hopping annihilates the other sectors. On (0,1) first replace e by the constant 1. The sharp negative-frequency projector P gives

    |<o,P1>| = sqrt(2)/(2π) ∫_0^1 sin(2πx) log((1−x)/x) dx.

To verify, multiply its Fourier multiplier by exp(ε ν) on ν<0. Integration over y in (0,1) of 1/(ε+2πi(x−y)) gives a difference of logarithms divided by 2πi. The real part tends to 1/2 and drops out by orthogonality. The imaginary part gives the displayed modulus, with L² convergence by Plancherel. The integral is at least 2/π since the log has the sign of 1−2x, its magnitude is at least 2|1−2x| by integration of the derivative of artanh, and the resulting linear sine integral is explicit.

The unnormalized ramp differs from 1 by norm sqrt(2δ/3). Its real symmetry ensures orthogonality to o, so replacing P by P−I/2 in the difference costs at most half this norm. Normalizing the ramp only increases the absolute contraction. Finally a thermal full-line multiplier at dimensionless temperature τ differs from the sharp step by L¹ norm 2τ log 2 by direct integration. Both normalized Fourier amplitudes are bounded by one by Cauchy–Schwarz. Thus

    |r| ≥ 0.96 [sqrt(2)/π² − sqrt(2δ/3)/2 − 2τ log 2].

At τ≤1/200 the bracket is positive. For any centered thermal multiplier the contraction is purely imaginary by real modes, orthogonality and reflection of frequency about zero. Its sign cannot change on this interval, so the phase in TBB1 is available from the Fourier convention and calibrated gate angles. At exact half filling C=I/2 the contraction is zero and the common simulation returns. The continuum lower bound is for empty initialization. Arbitrary coherent initialization could change it.

## Boundary

This rejects a common hidden signal state with trusted axes, not a general classical device with access to the measurement choices. It certifies neither an advantage for all unknown disk states nor an origin in electronic substructure. Next price a randomized test with every failure retained.
