# CLOSED · Persistent multiplicity separates charge span from memory dimension

## Record check

[874](../phase-874-adaptive-charge-instruments/FINAL-MEMO.md) assumes scalar charge sectors. [875](../phase-875-delayed-quantum-blocks/FINAL-MEMO.md) restores that condition at checkpoints. Remove both restrictions but keep immediate reports and independent phases. [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) excludes exact saturation with small span. This result concerns positive slack. [Literature limits](bibliography/), [checks](checks/tree.py), [receipt](experiments/tree.txt). No claim of priority for splitting or cloning methods.

## BPMR1 · PROVED · A covariant split with asymmetric marginal quality

On a ladder of length L let U_L be the partial lowering shift and z(ρ)=tr(ρ U_L)=sum_n ρ_(n+1,n). Write C_L=cos(π/(L+1)). Start with a sine reference of length M≥2 so z=C_M. Fix W≥M and w=W−1. Append a blank W-level register at its top charge w, an invariant state. The consumed supply is an energy eigenstate with no phase coherence. Use the isometry

    |n> |w>  ↦  sum_(k=0 to w) b_k |n+w−k>_left |k>_right,

where b is the normalized positive sine vector on W levels. The left length is enlarged from L to L+w by blank levels. All terms have charge n+w. Distinct n give orthogonal sectors. Complete the prescribed unit vector in each sector to an orthonormal basis to obtain a charge-conserving unitary. The relative phases inside a degenerate total charge space require control but no asymmetric input under the symmetry model.

Pulling back left lowering, right lowering and left lowering times right raising gives respectively

    U_L,     C_W U_L,     C_W I_L.

Indeed equal k terms give the first sum of squares. For the second, matching left labels requires successive n and successive k. For the last, n is unchanged and adjacent k contribute. No endpoint correction is omitted since each allowed pair has valid output labels. These are operator identities on the initialized subspace, so they also hold in the presence of spectators. They preserve one harmonic on the left, not its initial density operator. For example a pure charge input gives a spread of left charges.

## BPMR2 · PROVED · A causal tree and its error

Use a balanced binary tree with N leaves, recursively dividing n≥2 into floor(n/2) and ceil(n/2). Its height is h=ceil(log₂ N). Generate only the path needed for the next output, serving the left subtree before the right and retaining pending right registers. Each split is BPMR1. Each leaf receives one D-level sine signal with arbitrary phase θ_i in the model of 870. Measure their relative phase using the invariant sector Fourier measurement of [868](../phase-868-static-reference-readout/FINAL-MEMO.md), randomizing the two offsets, report immediately and discard the pair. Ignore reports in future controls. No future signal is needed.

The joint statistics equal those of a virtual fully expanded tree because operations in disjoint subtrees commute, including conditional state updates when the entire joint law is evaluated. This is a proof device only. Marginals of pending children are unchanged by trace-preserving actions elsewhere. In particular if r_i is the number of right edges on a leaf path, its z is C_M C_W^r_i.

For clarity, summing the Fourier effects weighted by exp(iφ_i) keeps precisely neighboring rail indices and the opposite reference transition within each sector. After inserting the signal and removing exp(iθ_i), the resulting operator on the reference is C_D U* up to the equivalent conjugate convention for reported phase. With the 868 Fourier sign it is U* because the ket rail index exceeds the bra index by one. Thus the marginal mean of the error phasor Z_i=exp(i(φ_i−θ_i)) is

    s_i = C_D C_M C_W^r_i.

Reporting radius s_i gives squared loss 1−s_i² in expectation for every fixed phase vector. For S=C_D C_M the excess over 1−S² is bounded by

    S²(1−C_W^(2h)) ≤ h π²/(W+1)².

This uses 1−x^h≤h(1−x) for x in [0,1]. No selection or delayed report is used. The law does not promise the same accuracy conditional on every past history.

## BPMR3 · NO-GO · A multiplicity-independent fourth-root lower bound fails

Pick W=max(M,ceil(π√(h/ε))) for fixed positive excess tolerance ε. At any step there are at most h pending right registers of width W, and one active register of length at most M+hw. Along a left descent the active length increases by w each time. Upon a right descent it returns to W. Consequently the total live memory charge span, including blanks and a supply being appended during splitting, is at most

    M−1+2h(W−1) = O((log N)^(3/2))

for fixed M,ε. The sum of intervals is an interval. Individual signal and terminal readout workspace are excluded as in the earlier cut convention. A Fourier block measurement can act within the occupied total charge sectors with a charge-zero pointer. The result is subpolynomial in N and contradicts any positive-power necessary growth in charge span alone for this enlarged model at fixed marginal slack. The earlier scalar-sector results remain intact. In particular the active and pending ladders are jointly quantum, and sectors of their summed charge generally have multiplicity. The separable-state or scalar-support hypothesis cannot be inferred from a small number of distinct energies.

The Hilbert dimension is bounded above by (M+hw) W^h, requiring at most ceil(log₂(M+hw))+h ceil(log₂ W) encoded qubits. This is a different resource from charge span. The supplied charge over all splits is (N−1)w, excluding preparation of the root. The model permits fresh invariant ancillas and discarding spent registers, not a fixed closed energy budget. No cost-free catalytic return or small total dimension follows.

## BPMR4 · PROVED · The shared error persists

For distinct leaves let r be the number of right turns to their lowest common ancestor and let a,b count right turns strictly below its two children on their respective paths (excluding the split itself). By the two lowering identities inside each subtree and the mixed identity at the split,

    E[Z_i conjugate(Z_k)] = C_D² C_W^(a+b+1),
    Cov(Z_i,Z_k) = C_D² C_W^(a+b+1) (1−C_M² C_W^(2r)),

where covariance conjugates the second centered variable. This calculation holds for fixed phases with independent offset coins. In particular the variance of the empirical mean of error phasors is at least

    (1−1/N) C_D² C_W^(2h) (1−C_M²).

It stays bounded away from zero for the stated growing W at fixed M and fixed ε, since log cos x divided by x² tends to −1/2 by Taylor expansion at zero and h/(W+1)² stays bounded. This rules out interpreting the marginal guarantee as independent calibration information. It is not a lower bound for all degenerate controllers.

## BPMR5 · CONDITIONAL · Finite resource comparison

For D=6144, M=502, N=100000 and W=36000 the depth is 17 and every scaled marginal risk is below 3.939921 by rational cosine enclosures inherited from [869](../phase-869-confidence-square-bound/FINAL-MEMO.md). The span upper bound is 1224467, or 1224468 distinct possible total charges. The encoding upper bound is 292 qubits and the supplied charge is 3599864001 units. The check traverses the tree and tests finite unnormalized split identities. This example costs more span than the 500501 levels sufficient in [872](../phase-872-stationary-ladder/FINAL-MEMO.md). The separation proved here is asymptotic. No speed, finite-temperature or hardware implementation claim is made.

## OPEN

What lower bound survives if total Hilbert dimension, incoherent supply, or inter-report correlation is also limited? Test whether the many-body resource needed to protect the branching registers can be priced in the continuum model. Audit priority against asymmetric cloning, asymmetry broadcasting and laser-coherence literature. All gates OPEN.
