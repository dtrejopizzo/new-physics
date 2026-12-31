# CLOSED · A statistical price for the fourth direction

## Record check

[FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) fixes the source. [1151](../phase-1151-diffuse-pair-price/FINAL-MEMO.md) prices known-source payoff. Change the decision task to estimating the unknown complex multiplier z of the head-to-tail block, |z|≤1, keeping all diagonal blocks fixed. This disk extension includes phase rotations and mixtures with fair dephasing. [Checks](checks/) and [screen](bibliography/).

## CCB1152A · PROVED · Labelled source obstruction

Take N independent copies with fresh signs, even granting the receiver their labels. Use t=δ/128 and a=3/4. Conditional on a sign triple u, put B=I+Σ u_ij C_ij/8 on three rails, C_ij the symmetric matrix units. Then 5I/8≤B≤11I/8 by the triangle inequality. In the [Jordan ensemble](../phase-1082-coherent-purity-frontier/FINAL-MEMO.md) the head and coupled tail, identifying the register via V, have matrix

    [ H      z* X* ]       H=aB,   X=t(BC_23+C_23 B)/2
    [ z X      L   ]       L=bB

tensored with I_D/(3D). Remaining blocks are unchanged and decoupled. Each sign has probability 1/8 since B has trace three and the uncoupled rail mean is tracial. Set R=X H⁻¹ X*. Positivity at z=1 gives L≥R by Schur complementation. Put m=Tr R/3. Then

    m ≤ K t²,   K=2(11/8)²/(3a(5/8))=121/45

by the Hilbert–Schmidt triangle inequality and ||C_23||²_HS=2.

A purification is the vectorized block row factor with top row (√H,0,0) and bottom row (z X H⁻¹ᐟ², √(1−|z|²)√R, √(L−R)), restoring the tensor normalization and appending identical remaining factors. Multiplying by its adjoint gives the state. Use duplicate orthogonal flags for the signs with amplitudes 1/√8. Its overlap with the z=0 purification is at least 1−K t² |z|² since 1−√(1−s)≤s.

Thus for any common downstream experiment, including noisy aperture collection, collective processing and adaptive reports, total variation between 0 and z is at most

    √(1−(1−K t² |z|²)^(2N)) ≤ √(2NK) t |z|.

Indeed pull any decision effect back to the purifications. The two pure projectors differ by a traceless rank-at-most-two operator with eigenvalues ±√(1−overlap²), by squaring and tracing. Tensor overlaps multiply. Bernoulli's inequality gives the last step. No parameter-dependent side channel or source purification is supplied.

## CCB1152B · NO-GO · Fixed-budget detection

At δ≤1/10 and N≤100000, even equal-prior discrimination of 0 versus a known unit multiplier has success below 79% by the last bound and (1+TV)/2. Thus simultaneous false alarm and miss rates ≤5% are impossible there. This concerns detecting coherence, not guessing the original signs. It does not follow from a small payoff alone.

## CCB1152C · PROVED · Continuous minimax order

For squared complex error take h=min(1,1/(√(8NK)t)). Testing 0 against h by nearest estimate costs squared error at least h²/4 on mistakes. Since TV≤1/2, worst risk is at least h²/16. Conversely with full source access discard signs. Measure the Hermitian off-diagonal swap with lower block C_23 tensor V and its adjoint, zero elsewhere, then on independent copies its quadrature with lower block multiplied by i. Both have norm one and act within the encoded fixed particle sector. Their expectations are 4t Re z/3 and 4t Im z/3 by tracing the averaged blocks. Split N≥2 as evenly as possible. Rescale sample means by 3/(4t) and project onto the disk, which cannot increase distance to its points. Risk is ≤6(3/4)²/(Nt²) by independence and bounded variance. Use zero if this exceeds one or N=1. Hence full-source risk has order min(1,1/(Nt²)) uniformly in D. The lower bound survives arbitrary common restrictions. Achievability uses known V and unrestricted source measurements.

## Next decision · OPEN

Test whether a physically priced aperture can attain the continuous rate with unknown calibration. This family cannot by itself settle a universal ceiling, a macroscopic Fisher ratio, or reconstruction of arbitrary Pauli partners. Priority pending.
