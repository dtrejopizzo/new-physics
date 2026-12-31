# CLOSED · Filtering cannot improve the protected trace

## Record check

[Protected law](../phase-143-protected-memory-axis/FINAL-MEMO.md), [logical experiment](../phase-137-sequential-disk/FINAL-MEMO.md), [sources](bibliography/). Route 143-1 reopens by admitting arbitrary quantum instruments before storage. Priority OPEN.

## FIM1 · PROVED · Trace as a single directional optimum

Condition on a matching sector in SQM1. Permit any first instrument from the first logical qubit to a single stored qubit and classical labels. Only that qubit passes through one dephasing use. All retained records are charged per initial pair, including failed filters. No other quantum bypass or entangled assistance is available. Local flags may be revealed first without loss since the input is block diagonal. One may even reveal the match in advance for the upper bound. Unmatched sectors convey zero information.

After any first-side channel the central state is invariant under second-qubit phase rotations, which rotate the two parameter derivatives as a plane. For each output effect choose a second-qubit phase making its probability gradient parallel to the real axis. Give half weight to this rotated effect and half to its further π rotation, recording the choice as part of the outcome. Each pair preserves both diagonal blocks and cancels its off-diagonal blocks, hence the new effects sum to identity. Their total real-axis Fisher information equals the original trace since the central probabilities are unchanged before halving. The argument extends by integration using the trace measure and a measurable argument of the gradient, taking zero phase for a zero gradient. Thus the maximum trace equals the maximum directional information.

## FIM2 · PROVED · One pure filter

Reveal all Kraus labels for an upper bound. In finite dimensions an instrument density exists relative to its trace measure by taking entrywise derivatives of the positive Choi matrices. Columns of their positive square roots give measurable Kraus refinements. A nonzero composed Kraus operator K on the first qubit has branch probability T/2 independent of h, with T=tr(K*K). Write its singular values s,t and C=2st/T. Let q be the squared overlap of the first right singular vector with logical zero.

In the left singular basis the normalized central eigenvalues are s²/(2T), t²/(2T), each twice. The real derivative has off-diagonal second-qubit block k K|0〉〈1|K*/(2T) and its adjoint. For eigenvalues λ_i the directional information is bounded by Σ_{ij} 2|ρ′_ij|²/(λ_i+λ_j), omitting zero denominators. Indeed solve the symmetric derivative equation by L_ij=2ρ′_ij/(λ_i+λ_j). Cauchy–Schwarz on each effect bounds its squared probability derivative by its probability times tr(E LρL), with equality for the spectral measurement of L. The derivative is supported in the central support here.

The squared entries of K|0〉〈1|K* are s⁴q(1−q), t⁴q(1−q) on the diagonal and s²t² times q² and (1−q)² off diagonal. Substitution yields the conditional bound

    k² [q(1−q) + C²(q²+(1−q)²)/2] ≤ k²(1+C²)/4.

Equality requires q=1/2 or C=1. The same formula includes rank one by dropping zero terms.

## FIM3 · PROVED · Averaging the hidden noise labels

Remove the known phase and set g=|γ|, b=√(1−g²). Represent dephasing by the two diagonal filters with entries √((1±b)/2), √((1∓b)/2). Their summed channel fixes populations and multiplies off-diagonals by g. Reveal the noise label only for the upper bound. For each pre-noise Kraus operator K₀ define T₀,C₀ as above and z=tr(Z K₀K₀*)/T₀ with Z the diagonal sign matrix. The noise branch probabilities conditional on K₀ are (1±bz)/2. By determinant multiplication the composed C values are g C₀/(1±bz). For g>0 their mean square is

    g² C₀²/(1−b²z²) ≤ g²,

since C₀²=4 det(K₀K₀*/T₀)≤1−z². For g=0 all nonzero noise branches have rank one. Average FIM2 and restore match probability p. The exact central trace ceiling is p k²(1+g²)/4, attained without hidden labels by PAM1. For g>0 equality forces z=0 and C₀=1 almost everywhere on informative sectors, so each nonzero refined first filter there is proportional to a unitary. This is necessary, not sufficient for an arbitrary final readout. PAM1 axis randomization gives the full positive trace ball. PAM2's least favorable mixture and fixed statistic now give the same robust sensitivity law over this enlarged class.

## Boundary

The proof concerns a single noisy qubit and a classical side channel. The full phase law away from the center does not follow by replacing h with zero. Next convert the protected two-sector statistic to finite risk under predictable drift.
