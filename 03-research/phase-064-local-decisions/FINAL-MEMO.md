# CLOSED · Local binary decisions with a shared record

## Record check

[Design](DESIGN.md), [sources](bibliography/), [PAC4](../phase-062-parity-access/FINAL-MEMO.md), [RSP1](../phase-063-relative-spectrum/FINAL-MEMO.md), [AK1–6](../phase-051-access-kernel/FINAL-MEMO.md). Reopen 063-1 by retaining the algebra. The commutant approximation and explicit constants are post-design. Compatibility of optimal tests is prior work.

## LAD1 — PROVED · Marked relative form

Take a von Neumann algebra M in standard form, accessible unital von Neumann subalgebra N, faithful normal hypotheses ρ,σ with prior p for ρ. All states and tests refer to one copy after the same physical channel. Use natural cone vectors. With the [relative Tomita convention](bibliography/) defined here by closing the map
$$
 S_{ρ,σ}(xξ_σ)=x^*ξ_ρ,\qquad x\in M,
 \qquad Δ_{ρ,σ}=S_{ρ,σ}^* S_{ρ,σ},
$$
the positive self-adjoint operator has domain consisting of vectors in the closed S domain whose image belongs to the adjoint domain. The square-root domain equals the closed S domain by polar decomposition. Closability follows by pairing a sequence with x_n ξ_σ tending to zero against commutant translates of ξ_σ: if x_n^* ξ_ρ converges, its limit pairs to zero with every y′ ξ_σ since x_n y′ ξ_σ tends to zero. These vectors are dense by separation. Thus for every accessible effect E put z=√E ξ_σ. Then
$$
 p\|Δ_{ρ,σ}^{1/2} z\|^2-(1-p)\|z\|^2
 =pρ(E)-(1-p)σ(E)=φ(E).
$$
Adding 1−p gives success. The allowed vectors retain the physical algebra and its action. The identity does not require z in the operator domain, a density matrix, or modular invariance of N. It merely rewrites the testing functional. RSP1–2 exclude discarding the effect labels in favor of the scalar spectral law.

## LAD2 — PROVED · Equality and local obstruction

For each question i=1,2 write φ_i for its signed normal functional and use the standard Jordan decomposition into positive normal parts with orthogonal supports P_i and Q_i. Write ω_i=|φ_i| for their sum. For an effect E_i in N the success deficit against the full M optimum is
$$
 δ_i=φ_i^+(1-E_i)+φ_i^-(E_i).
$$
Indeed P_i attains the maximum φ_i^+(1). Zero requires and suffices for E_i P_i=P_i and E_i Q_i=0 by faithfulness on each support and positivity. A common classical record with delayed question permits precisely marginals of four positive effects G_ab in N summing to one, indexed by the two binary answers. Given stochastic decoders take the product of their conditional probabilities on each recorded outcome. Conversely read either bit. This finite parent set is ultraweakly compact by boundedness and closed constraints, so weighted success with positive question weights attains its maximum. Both deficits vanish exactly for compatible optimal effects, consistent with [Carmeli et al.](bibliography/).

If both ω_i are faithful then Q_i=1−P_i and the optima are unique. Equality requires P_i in N and [P₁,P₂]=0. Indeed each parent entry is dominated by its row and column projections and supported on their intersection, so multiplying the second marginal by the first on either side gives G_11. Conversely products give a parent. With kernels use the support conditions instead of demanding commuting positive supports. For example two nonorthogonal rank-one positive supports in a common plane with negative supports in its orthogonal complement admit that plane as both effects.

## LAD3 — PROVED · Quantitative cost without a trace

Assume faithful ω_i. Let ξ_i be their natural cone vectors, of squared norm ω_i(1), without normalization. For any unit vector z in the standard representation define
$$
 L_i(y,T)=2\|y-Tξ_i\|+\|T\|\sqrt{δ_i},\qquad T\in M'.
$$
Then for arbitrary T_i,U_i in the commutant and j=3−i,
$$
 \|[P_1,P_2]z\|\le
 \sum_{i=1}^2 [L_i(z,T_i)+L_i(P_j z,U_i)] .
$$
To prove it, use the isometry V with components √G_ab into four copies of the representation and commuting answer projections R_i on those copies. Define D_i=R_i V−VP_i. Since V*R_i V=E_i,
$$
 D_i^*D_i=P_i(1-E_i)P_i+(1-P_i)E_i(1-P_i).
$$
Its expectation in ξ_i equals δ_i by the orthogonal supports. The expression also gives ‖D_i‖≤1, so even the factor 2 in L may be replaced by 1. Each component belongs to M, hence D_i intertwines every commutant operator with its diagonal amplification. Thus ‖D_i y‖≤L_i(y,T). Expand R₁R₂V and R₂R₁V using R_i V=VP_i+D_i. Cancellation and the triangle inequality give the claim.

In particular use factor 1 and denote the summed approximation errors by a and the two sums of operator norms by b_i=‖T_i‖+‖U_i‖. For positive question weights w_i summing to one and nonzero denominator,
$$
 \sum_i w_iδ_i\ge
 \frac{(\|[P_1,P_2]z\|-a)_+^2}{\sum_i b_i^2/w_i}.
$$
This follows by weighted Cauchy–Schwarz. When the commutator is nonzero, choose z with nonzero image. Faithfulness makes each ξ_i cyclic for M′, so finite choices exist making the numerator positive. Their norms may be large. There is no asserted universal constant independent of the contrast states. A separate localization bound is δ_i≥inf over effects E in N of ‖(E−P_i)ξ_i‖² by compressing D_i with V*. This infimum is positive if P_i lies outside N by ultraweak compactness, weak lower semicontinuity and separation. Neither bound assumes a physical implementation of the commutant operators.

## LAD4 — PROVED · Single electron check

In two modes use a single electron with states (I±rZ)/2 or (I±rX)/2 for Pauli axes Z,X, 0<r<1, balanced signs and equal question weights. Take M=N the full matrix algebra. The positive projections have commutator norm 1/2 on every unit vector. Both ω_i have density rI/2. In Hilbert–Schmidt standard form take z=I/√2 and commutant right multipliers by I/√r and P_j/√r respectively. Then a=0 and b_i=2/√r, giving mean deficit at least r/64.

The exact mean deficit is r(1−1/√2)/2. Indeed the shared success is 1/2 plus r/8 times the sum over signs a,b of tr[G_ab(aZ+bX)]. Each signed sum has top eigenvalue √2 and the traces sum to two. Measuring (Z+X)/√2 and reporting the same sign for both saturates this bound. Early disclosure gives (1+r)/2 with an axis measurement. Both use one electron and one two-output mode measurement. The estimate is conservative, scales linearly with contrast and vanishes at the identical-state limit. This check is a known delayed-choice geometry, not evidence for a new law.

## Decision

064-1 and 064-2 separate an algebra-aware modular rewriting from a quantitative decision cost. There is no deduction that a relativistic horizon is present. Next compare a specified chiral spacetime net with the temporal compression and audit what operational distinctions remain.
