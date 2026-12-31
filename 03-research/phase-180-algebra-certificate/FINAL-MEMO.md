# CLOSED · A sharp operational meaning for signed contrast

## Record check

[Flat pilot](../phase-179-flat-slater/FINAL-MEMO.md), [witness](../phase-149-complement-witness/FINAL-MEMO.md), [sources](bibliography/). Route 179-1 reopens by changing the task from estimation to preservation of an observable algebra. Priority OPEN.

## ALC1 · PROVED · Minimax law

Let E be the half-filled sector of 2m fermion rails, m≥1. Write x for a size-m occupation set, x' for its complement and N for the dimension. The target algebra is the direct sum of the full two by two matrices on unordered pairs {x,x'}. Its state restriction in the original space is pinching P into these pairs. For a channel Φ from E to E define the signed contrast

    C = (1/N) Σ_x ⟨x|Φ(|x⟩⟨x'|)|x'⟩.

Hermiticity pairs conjugates. In four rails this is the unmasked FSL2 real gain before drift. Known output phase masks can be included in Φ. Fix 1/2≤c≤1 and promise C≥c. Use one channel call and local trace-preserving encoding and decoding with shared classical randomness independent of the channel. No other information path from encoder to decoder, no shared entanglement and no postselection. Measure error by supremum half trace distance to P on all inputs with arbitrary finite reference. Then

    inf_strategy sup_{Φ:C≥c} error = 1−c.

The upper strategy uses only passive rail phases and permutations. The lower bound allows general local channels.

**Upper bound.** Pre-pinch with random rail signs uniform over sign vectors of product +1. A matrix unit survives exactly when the symmetric difference is empty or full: otherwise flipping one rail inside and one outside negates its character. Now conjugate Φ by random independent fourth-root rail phases and undo them. For input |x⟩⟨y| the surviving output matrix units have the same occupation difference vector, since the entries are 0 or ±1. In particular diagonals map to diagonals and a complementary unit maps to itself times its coefficient (the difference has no zeros). Also conjugate by a uniform rail permutation and undo it. Fermionic signs cancel on those coefficients. Transitivity makes each complementary coefficient C and each population survival probability the same number p. The remaining transitions form a classical nonnegative matrix. Kraus Cauchy–Schwarz gives p≥C by applying it to the two diagonal Kraus amplitude vectors of the averaged channel on each pair.

The effective channel equals C P plus a measure-and-prepare remainder on occupation inputs: subtract C from each diagonal survival probability, leaving nonnegative column sums 1−C. At C=1 the remainder vanishes. Otherwise divide it by 1−C to obtain a channel. This convex decomposition holds as maps, hence also with an untouched reference, proving the bound.

**Lower bound.** Let B measure and reprepare the symmetric and antisymmetric basis within every complementary pair. Each contrast coefficient is 1/2 by expanding the two projectors. The channel (2c−1) id + 2(1−c) B has contrast c. Feed a maximally entangled state of one pair and a reference qubit. The target leaves it invariant. On the B branch every allowed strategy produces a separable state since the transmitted record is classical. Its overlap with the target is at most 1/2 by the two equal Schmidt coefficients and convexity. The other branch contributes at most one. Testing the target projector therefore witnesses distance at least 1−c. The same argument works if the channel is disclosed before choosing the strategy.

## ALC2 · PROVED · Exact endpoint and obstruction

At C=1 every real part in the average equals one. In a Stinespring isometry each basis vector must then be sent to itself times a unit environment vector, since both diagonal amplitude norms in the Cauchy bound must equal one. Equality with real inner product one makes the vectors identical within each pair. Conversely any such isometry has C=1. Equivalently the adjoint fixes the target algebra pointwise: the isometry gives this directly, and fixing the complementary matrix units gives contrast one. The largest algebra fixed for every endpoint channel is exactly this one, since P itself qualifies and its adjoint range is the target algebra.

For m≥2 even the identity and P have the same perfect contrast. The bare P destroys cross-pair superpositions. More strongly, against P any allowed encoding and decoding attempting full identity has error at least 1−2/N. On a maximally entangled N-dimensional input each pinching branch has output support dimension two, so it is a mixture of vectors of Schmidt rank at most two. Local decoding cannot raise this rank in a pure Kraus branch. Overlap squared with the target is at most 2/N by projecting its output onto any such two-dimensional support. This argument survives shared randomness. In four rails the obstruction is at least 2/3.

## Scope

This is a channel promise in a fixed charge sector. The JPR ratio sees a square and alone does not supply the sign. Nor does a trusted carrier model turn a population mean into a finite-sample certificate. The next question is how to certify the protected algebra from finite pilots with an unknown global sign. No claim of universal uncertainty, continuum closure or priority follows.
