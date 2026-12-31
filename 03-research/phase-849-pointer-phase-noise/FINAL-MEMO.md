# CLOSED · A collective gap under correlated phase kicks

## Record check

[848](../phase-848-collective-disk-limit/FINAL-MEMO.md) CDL2–4 give the ideal instrument and a total variation tolerance. Here the physical noise acts on the meter between uses, and the response correction consumes slots. [847](../phase-847-disk-information-ceiling/FINAL-MEMO.md) DIC2 is the oracle comparator. [Search limits](bibliography/), [exact checks](checks/noise.py), [receipt](experiments/noise.txt). No priority claim.

## PPN1 · PROVED · Batch moments with an unknown phase path

Keep CDL2's spin-one input, ideal basis rotations, shifts and counts. Set n=20,b=7, with 55 pointer positions from −27 through 27. Between successive electrons apply diagonal unitaries exp(iδ_j K), K the pointer position. Within a batch the classical phase path may have arbitrary correlations. Paths are iid across batches, independent of inputs, initial pointer and trial type. Let φ_i denote the sum of kicks before electron i, φ₁=0. Define

    λ = E[(1/n) sum_i cos φ_i],    λ ≥ l = 999/1000.

This is an assumed lower bound on the path-averaged first harmonic, not a statement of measured performance. For example independent symmetric increments with mean cosine at least 1−1/10000 suffice since (1−u)^j≥1−ju. With arbitrary correlations, an almost sure bound |φ_i|≤0.04 also suffices. The unitaries model phase noise, not loss or pointer reset.

No populated path wraps, so the dynamics through final readout agree with translations on the infinite integer line on the reachable subspace. This allows continuous Fourier angles even for non-grid kicks, without interpreting a fractional shift of the finite Fourier grid. For each X history each kick contributes only a phase. Orthogonality after tracing the electrons leaves the same K distribution as CDL2. Deferred Y measurements remain equivalent to immediate measurements because later operations act on other systems.

In the infinite-line Fourier representation a kick translates the angle. Conditional on a path, tracing the pointer averages product rotations over its initial Fourier probability density, with successive angles θ+φ_i up to a common sign convention. This follows by multiplying the shifted Fourier wave function by the corresponding spin rotations and integrating the final diagonal. The initial density is even with

    c=E cos θ=14/15,    d=E cos² θ=(1+c·13/16)/2.

Write U=sqrt(2) K/n and V=sqrt(2) sum_i Y_i/(nc), where Y_i are the spin outcomes. Then E U=x and E V=λ y. The conditional second moment of Y_i is 3 cos²(θ+φ_i)/4 + sin²(θ+φ_i)/2 plus a mixed term. In this disk the mixed term vanishes: the two adjacent entries of Y have opposite signs, and multiplication by the sums of the neighboring Z eigenvalues makes the entries of {Y,Z} equal, cancelling the opposite input coherences. Thus E Y_i²≤3/4. The mean square of any shifted cosine over θ is ≤d since d≥1/2 and the sine-cosine average is zero. By Cauchy–Schwarz and conditional independence, E Y_i Y_j ≤ y² d/2 for distinct positions, even with correlated kicks. Therefore

    n Var U = 3/2 + 2b²/[(4b−1)n] − x²,
    n Var V ≤ 3/(2c²) + [(n−1)d/c² − n λ²] y².

## PPN2 · PROVED · Calibration including all slots

Use 250 independent pilot batches. In each initialize the pointer in the equal coherent superposition of positions 0 and 1. Supply twenty known X eigenstates of eigenvalue zero so the shifts act trivially. At a uniform independently chosen position i read the pointer fringe in the plus/minus basis after its preceding kicks. The conditional mean sign is cos φ_i. Charge the entire batch even after readout. The pilot model requires the same phase-path law for these idle shifts as for signal shifts and a trusted pointer basis. There is no assumption of access to realized kicks.

Project the sign sample mean to [l,1] to obtain L. Its expected squared error is at most (1−λ²)/250 by contraction. Independently use 4750 signal batches. Average U,V across them, divide the V average by L and project the pair onto the disk. Conditional on L the second-coordinate noise has zero mean, so no cross term with the calibration error survives. For total N=100000, the risk times N is at most

    C + y² H/l²,

    C = (20/19)[3/2 + 2b²/((4b−1)n) + 3/(2c²l²)],
    H = (20/19)[(n−1)d/c² − n l²] + 400(1−l²).

Here we dropped the negative x² term and bounded the entire nonnegative variance by using L≥l before collecting the signed y² coefficient. Exact arithmetic gives H<0 and C<3.587. The oracle lower bound for any individual adaptive measurement with all 100000 inputs available as signals is above 3.94/N by DIC2. The gap is therefore greater than 8.9 percent in worst risk even with these 5000 pilot slots charged. It is a bound on minimax risks, not pointwise dominance at every signal. The comparison grants persistent coherent memory only to the collective arm.

Each batch requires preparation, 19 coherent storage gaps and a final readout (one random-cut readout for pilots). The 55-level meter embeds in six qubits. The joint shift pulses of CDL4 retain their stated norm and slew in the model. Initialization, detector calibration in other bases, transport to storage, and errors outside the phase class are unpriced.

## PPN3 · NO-GO · Fitting the correction does not certify the envelope

Suppose a pass rule relies only on the 250 random-cut fringe signs and independent random cut indices. Compare no kicks with a process applying π in the first gap with probability 1/1000 per batch, zero otherwise. Then λ=1−2·19/(20·1000)<l. With probability (999/1000)^250≥3/4 no pilot batch suffers the kick, so the whole pilot record on that event has the ideal law. Any rule passing with probability at least 0.95 on the ideal law therefore passes this out-of-class example with probability at least 0.7125. This rules out a 5 percent false-pass test with that power from these pilots alone. It does not imply the example destroys the estimation advantage.

The bound in PPN2 uses the envelope twice, including clipping L. Indeed a conservative fixed L=1 would incur bias squared at most 10^(−6) under the same promise. The pilot schedule is a feasible paid correction, not an optimal allocation or evidence that fitting is necessary.

## OPEN

Derive a gap under a broader empirically verifiable phase class or a cross-check on signal batches. The conclusion is a conditional resource comparison in a stored-electron model. It is not a calibrated device demonstration, advantage over collective alternatives or test of electron substructure.
