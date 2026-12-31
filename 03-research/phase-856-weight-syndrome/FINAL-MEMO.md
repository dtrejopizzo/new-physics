# CLOSED · Correcting a directed population walk

## Record check

[855](../phase-855-diagonal-spin-pooling/FINAL-MEMO.md) DSP1 permits dephasing of completed carries. DSP4 allows a fixed drift floor even for rare jumps. Here protect the stored weight at each pause without measuring its full value. [854](../phase-854-balanced-reference-pooling/FINAL-MEMO.md) supplies the terminal reference bound. [Search limits](bibliography/), [exact check](checks/residue.py), [receipt](experiments/residue.txt). No claim of priority for integer residue codes.

## WSC1 · PROVED · Exact correction and minimum protected alphabet

Within the known integer sector J let m be the axial weight. The register is diagonal in this basis before the storage pause, including conditional on the primary record. Retain the sector tag. For radius r use L=2r+1 protected labels. With a ready auxiliary register, coherently add m modulo L to its label. This is unitary on the entire register by controlled cyclic permutation. It requires a trusted axis before terminal transport. After the pause, subtract the current m' modulo L from the label. Interpret the difference as the unique integer d in [−r,r] of that residue. Apply a cyclic shift by d to the ordered weights in the fixed sector. If |m'−m|≤r then d=m−m' and there is no wrap in the corrected value, including at the boundaries. The label now holds the syndrome and may be discarded. All three gates have finite-dimensional Hermitian logarithms and admit the abstract duration-four pulse of 842 each, peak π/2 and slew π²/8. No physical implementation of the protected label is inferred.

The operation works on mixtures and against a correlated classical history because it restores each input weight separately. For 2J+1<L the label may distinguish all weights. The scheme makes no secrecy claim. It does not protect a superposition in a batch or a corrupted sector tag.

For any encoder leaving each pure weight intact, exact worst-case correction of all legal displacements through radius r needs protected dimension at least min(2J+1,2r+1). Indeed all weights in [−min(J,r),min(J,r)] can arrive at zero. The unprotected state is then the same. The protected states have to be perfectly distinguishable: a decoder followed by a weight measurement gives probability one for the right label and zero on the others, forcing orthogonal supports by positivity. The argument allows quantum side memory, but no other error record, and requires handling a channel erasing the initial value on the unprotected register. Full indexing achieves the small-sector alternative. Thus for r=6 and J≥6 the 13-level register is minimal in this model. This does not lower-bound encodings that change the stored weight itself.

## WSC2 · PROVED · Finite comparison with nonzero directional drift

Check both pools at every one of 12500 batch intervals, including idle pools, at most 25000 pauses. The schedule treats the coherent addition and syndrome gates as trusted. Each pause covers the entire period between encoding and correction, including all waiting times. Any other vulnerable time must be charged separately. Assume unit jumps of either sign within a sector, with conditional intensity bounded by a deterministic nonnegative integrable envelope of integral at most 1/20 per pause. Directions may depend on history, including the current weight. Take simple nonexplosive counting paths without simultaneous multi-step jumps. Equivalently it suffices to dominate jump opportunities by an inhomogeneous Poisson clock of that mass.

For the intensity formulation condition on the history at entry. If N_t counts jumps since entry, the increment of binomial(N_t,k) at a jump is binomial(N_(t−),k−1). Integrating against conditional intensity and inducting from k=0 gives expectation at most (integrated envelope)^k/k!, first stopping at bounded counts and then passing by monotone convergence. Thus the probability of any uncorrectable pause is at most

    p_bad = 25000 (1/20)^7 / 7! < 4·10^(−9).

This union bound needs no independence across pauses. Corruption of the protected register or update gates is excluded. In particular the 0.05 is an assumed bound on the jump compensator, not an observed mean or a consequence of DSP3.

Couple the corrected experiment to the zero-storage-error experiment until a failed correction. The restored population and all future transition kernels then coincide, provided the discarded syndrome cannot influence future detector inputs, audit choices or controls. The statistical comparison uses the same iid phase-path and independent label assumptions as in 851–853. Assume the intensity bound also holds conditional on the audit records (sufficient if the storage environment is independent of audit randomness and outcomes given the public schedule). This is needed for a conditional-on-pass risk comparison. Keep the correction circuit schedule identical for audited and signal prefixes so it cannot reveal the private cut.

At N=100000 the earlier pre-label, zero-diffusion constant is below 3.923 since independent axial dephasing makes the discarded cross term zero. The [852](../phase-852-spin-sum-audit/FINAL-MEMO.md) label allowance adds less than 0.004. The projected disk loss is bounded by four so uncorrectable storage adds at most 4N p_bad. Hence the worst conditional expected risk on the certified phase class is below 3.929/N, versus the [847](../phase-847-disk-information-ceiling/FINAL-MEMO.md) individual lower bound above 3.94/N. This margin is small and conditional. The amplitude of the jumps was not estimated by the earlier pointer test.

Two concurrent protected registers require eight qubits in binary encoding. The upper schedule uses 25000 ready labels and disposal events and at most 75000 abstract modular gates, 300000 dimensionless serial gate-time units before parallelization. No additional signal electrons are needed. Reset, gate fidelity and trusted orientation are real resource costs not included in the mathematical risk constant.

## WSC3 · NO-GO · Axial control cannot be dropped for free

If the encoding is covariant for every spin rotation and the protected label transforms trivially, the side marginal is invariant under rotations of the input. For each label effect the pulled-back input effect commutes with the irreducible spin action. It is scalar by the weight and ladder argument of SSA2. Thus the protected marginal is identical on all weights. Since the encoder must leave every pure weight intact, that pure marginal forces the joint state on each such input to be a product. Sending the central min(2J+1,2r+1) inputs to the same current weight then gives identical joint outputs. For the uniform ensemble on those inputs the best average exact recovery probability is at most the reciprocal of their number. This rules out exact universal correction under this additional symmetry, not correction in the trusted frame or with a transforming reference.

## OPEN

Can the jump-tail assumption and protected-label error be independently verified without spending the collective gap? A burst of seven steps has the same residue as minus six, so a mean or second-moment check alone cannot validate the stated tail. The physical interaction producing axial protection and the cost of resetting the auxiliary labels remain unverified.
