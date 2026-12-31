# CLOSED · A fixed receiver with uncertain efficiencies
## Record check
[Screen](bibliography/). Reopen [1656 C](../phase-1656-disk-risk/FINAL-MEMO.md) under unknown stable common transmission t and single-dot capture c. Grid and reported box selected after analysis. Priority OPEN.

## BM1657A · PROVED · Physical coordinates
Keep the real mixer convention of [1655](../phase-1655-bank-law/FINAL-MEMO.md) and known rail phases. In the one-electron-per-output sector the amplitude on source and bath spins is, up to global sign, t I+(1−t) Swap. The exchange sign from fermionic reordering cancels the opposite port sign. Feed half a normalized maximally entangled pair into the bath. Label the retained pair of accessible spins (receiver and partner) in the orthonormal Bell basis obtained by applying I,X,Y,Z on the receiver half. Since Swap is half the sum of the four identical Pauli tensor products including identity, the output in that basis has lost-spin amplitudes (1−t/2)I and (t/2)σ_i acting on the source. Thus the basis is independent of t. Both other charge flags contract the source with the bath through the antisymmetric two-spin tensor, leaving the partner in a fixed unitary image of the source, weight t(1−t)/2 each by the normalized Bell contraction.

Use the central half-power scores throughout, with real identity-axis coefficient 3/5, unit imaginary complementary coupling signed by the Pauli trace and Pauli readout on corrected flags. In the Gram block an axis slope is twice the product of the identity and axis amplitudes times 3/5 plus twice the product of the two remaining amplitudes. The squared score weights the first two populations by 9/25 and the others by one. Adding flags gives slope b and raw second moment m
    b(t)=(8t−4t²)/5,    m(t)=(9+16t−8t²)/25.
The vacuum fallback has both quantities t. All three functions increase and b,m exceed t on [.496,.504] by substitution or factoring. With t in [l,T]=[.5−δ,.5+δ], δ≤.004 and c in [C,1], the ideal-pattern unconditional slope lies between
    lo=C² b(l)+(1−C²)l,    hi=b(T).
Raw second moments are at most m(T). No flags are dropped.

## BM1657B · CONDITIONAL · Bias paid inside the variance
Assume the same independent capture thinning, nondestructive checks, perfect Bell preparation, storage and coherent meter as 1655 D. Use N=50000, R=.17 and the square of 1656. Divide both readings by Ng with g=(lo+hi)/2. Write z=(hi−lo)/2, s for pointer variance and v=1/(4s). As in 1656 B, the common rotation gives second slope h with |E h−g|≤z+2v and Var h≤8v². The same derivative and symmetry proof applies because the Pauli amplitudes remain isotropic. The increase of the averaged second raw moment is at most (1−t)(16/25)(9/25)v≤v/8 by the identity-X population difference and the fixed rotation speed. Vacuum flags are invariant in squared score.

For a per-copy mean xB with |B−g|≤z the scaled squared bias contributes Nx²z²/g² at most, while subtracting the mean square in the copy variance saves at least x² lo²/g². For the second sum condition on the common angle. Subtract y² E h²≥y²(lo−2v)² in scaled conditional variance before adding common variance and bias. Here lo>2v on the scan. Thus with positive part [ ]+ and M=m(T), a uniform upper on N times summed mean square error after clipping is
    X=M+s/N+R²[Nz²−lo²]+
    Y=M+v/8+R²[N((z+2v)²+8v²)−(lo−2v)²]+
    U=(X+Y)/g²+8NR²·10⁻¹⁶.
The last charge uses 1656's incident-pattern check over 100000 windows. The Gaussian minimax lower L from 1656 A remains valid by restricting the nuisance supremum to t=.5 and granting full nuisance knowledge there. This compares worst risks over the box, not every matched point.

## BM1657C · NUMERICAL · Tolerance
[Exact scan](experiments/local.txt). With C=.99, δ=.001 and s=570, L≥3.387359 and U≤3.384510. The relative saving is at least 841 ppm. At δ=.0015 the bounds overlap for C=.99. With C=.995 and the same .0015 width the saving is at least 2851 ppm at s=560. No pilot copies were used. The prior hardware tolerances are assumptions, not inferred from observations. This is finite-budget robustness and does not establish consistency at fixed uncertainty, adaptive-bank exclusion or a macroscopic gain. Next price imperfect entangling gates and coherent depth. All gates OPEN.
