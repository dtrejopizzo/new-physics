# CLOSED · Peak rate alone controls approximate stream memory

## Record check

[214-1](../phase-214-adaptive-memory/FINAL-MEMO.md) reopens by changing the input covariance instead of comparing switched couplings on each branch. [MS1](../phase-079-paired-stability/FINAL-MEMO.md) differentiates Wick contractions for fixed outputs. Here a derivative reaches a different register on each history. [Search](bibliography/). Priority OPEN.

## SSC1 · PROVED · Local sensitivity of adaptive records

Use the finite passive tree and independent apparatus of ACM2, with arbitrary finite depth and width. The input port is complex scalar, with time measure dt. For gauge-invariant quasifree inputs K,K' on the full observation interval whose difference has an integrable kernel D(t,s), the complete record laws satisfy

    TV ≤ 4 Γ ∫∫ |D(t,s)| dt ds.

This is dimensionless since the kernel and peak rate each have units of inverse seconds. There is no conditioning on success.

**Proof.** Take any record event. Pull its effect back to the initial apparatus and stream, obtaining an even contraction E. Refine time at every possible cell boundary in the finite tree. Splitting a passive evolution there preserves the terminal rows by the propagator composition law. In each refined cell the Heisenberg map is blockwise over classical histories. It substitutes an isometric CAR row for each retained register mode, leaves spectators unchanged and never accesses discarded waves. Local instruments between cells are unital completely positive maps on the direct sum including records, hence contractions by the isometric dilation of their Kraus sums. They extend with untouched fermionic spectators by parity-preserving dilation (give a Kraus operator of definite parity an environment label of matching parity, obtained by splitting the Kraus list into even and odd parts using parity covariance). Thus spectator graded derivatives commute through these maps. All stream dependence is on the finite complex span of the row functions across cells and histories.

For a unit real Majorana direction f (the realification of a complex wave), let ∂f be half the graded commutator with c(f), taking c(g) to Re〈f,g〉. On either homogeneous parity it has norm ≤1, scaling by ‖f‖ for general directions. For f supported in one cell, differentiating the row substitution equals substituting after differentiating on the output register in the adjoint row direction. This follows on generators and then by graded Leibniz. The output direction has norm at most

    ∫ ‖U(end,t)b(t)‖ |f(t)| dt ≤ √Γ ‖f‖_{L¹},

by the contraction propagator, uniformly over histories. Hence for any two cell-supported directions (possibly the same cell)

    ‖∂g ∂f E‖ ≤ Γ ‖f‖_{L¹} ‖g‖_{L¹}.

For distinct cells first differentiate at the earlier one in the backward pullback formula, meaning commute that derivative through all maps for times preceding its cell. The later-time spectator derivative anticommutes past this inserted register derivative, then reaches its own cell. The inserted directions depend only on the classical label at each block, so the sup norm suffices before any earlier instrument merges histories. For the same cell both derivatives pass through the same substitution. This argument requires no bound on the count of Kraus operators.

Interpolate K to K' linearly, preserving positive contractions. In a real orthonormal stream basis let G be the Majorana covariance as in MS1. Differentiating event probability gives the expectation of

    (−i/2) sum_ij G'_{ij} ∂j ∂i E,

where prime here means path derivative. Indeed the two deletions on a distinct Majorana word give precisely the sign for pairing those positions, and the remaining Wick sum is the remaining expectation. Independent apparatus factors can be ordered first. Only the compression of the direction to the finite row span matters.

To evaluate this linear expression approximate D by its cell averages on successively finer nested rectangular grids respecting the refined boundaries, with mesh tending to zero. These converge in L¹ by continuous approximation and averaging contractivity. The row functions are bounded, so the compressed directions converge entrywise. No positivity of an auxiliary path for these approximants is needed. Use normalized indicators of bins I and their i multiples as real basis directions. For each ordered bin pair I,J each of four Majorana derivative entries is bounded by 2 times the absolute complex kernel average times √(|I||J|), by expanding c=a+a† and using gauge invariance. Multiplying by the two derivative bounds cancels the normalization, giving at most 4Γ times the integral of |D| over that rectangle after the factor 1/2. Integrate along the path and take the event supremum.

## SSC2 · PROVED · Depth and width disappear

For the sharp or thermal free stream of ACM1 let B=min(R,β)>0. For 0<ε<1 the entire record admits a simulator of dimension across the designated cut bounded by

    d exp(O(1+log(1+ΓB)+log(1/ε)))

at TV error ≤ε, with absolute constants and all apparatus bridges priced as in ACM2. No dependence on the number of cells, leaves or local levels remains.

**Proof.** Set a=B ε²/[10^6 (1+ΓB)²]. At distance x from the cut let θ be π/2 up to a, linear down to zero at 2a and zero thereafter. Assign each time a real unit vector v(t)=cos θ(x) e0 + sin θ(x) e_side with three orthonormal labels, one shared and two private. Replace K by the compression of three independent copies along f↦vf. This positive contraction has kernel multiplier v(t)·v(s). Its cross block is the original cross kernel multiplied on each side by cos θ, hence supported at distances ≥a. The diagonal delta cancels in the difference. Off diagonal the absolute free kernel is k(|t−s|) of ACM1 (translation invariance and reflection). On each side the multiplier difference is ≤min(1,2|t−s|²/a²), removing the principal value singularity. Across sides the singularity is integrable. Equivalently one can first use principal-value truncations on the line and pass to the limit on bounded test functions by these majorants.

For clarity put L=log(B/a). For u≥a up to 2R the integral of k(u) is ≤L+2, by k(u)≤1/(2πu) up to B, then either R=B or k(u)≤β/u² for u≥β. Some coordinate must be within 2a of the cut. Fix that coordinate at distance x in (0,2a). On its side the integral in the other coordinate is bounded by 2(1+L+2) using the quadratic estimate below a. Opposite it the bound is L+2+log⁺(a/x). Integrating x and allowing either coordinate and side yields

    ∫∫ |D| ≤ 80 a (1+L).

Thus SSC1 costs ≤320 Γa(1+L) ≤ ε/2: with z=(1+ΓB)/ε≥1 use Γa≤BΓ/(10^6 z²)≤ε/(10^6 z) and 1+log(10^6 z²)≤17z.

Compress the modified state to the actual union of branch row spans. Its cross block factors through the gapped Hankel operator with contractions on both sides, so the singular-value estimate of ACM1 holds unchanged. The rest of that proof needs only positivity and contractivity of the full covariance, including the modified same-side blocks. Apply its Schmidt truncation at ε/2 and transmit the index with the apparatus link as in ACM2. This proves the bound.

**Scope.** At fixed error and subexponential d, forcing exponential dimension requires exponential 1+ΓB even for arbitrary finite adaptive trees. [211](../phase-211-logarithmic-apertures/FINAL-MEMO.md) supplies the high-resolution control. The proof does not bound the distance to a physically switched-off device. A discontinuous deletion of same-side correlations at the cut between retained and deleted regions would require a separate estimate. Direct readout of the outgoing field bypasses the row derivative argument.

## Next dependency · OPEN

Does the comparison survive interacting inputs whose connected higher correlations cannot be differentiated by Wick pairing? Test bounded local scattering before the receiver. No inference of a universal thermodynamic ceiling or priority.
