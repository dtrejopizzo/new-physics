# Dense antisymmetric alternatives and the sequential minimax rate
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [FD2460](../phase-2460-feedback-depth/LAW.md) with a clique of signs instead of a common orbital. Unlike [AW2459D](../phase-2459-adaptive-wedges/LAW.md)'s single diffuse direction, the family carries order m² independent signs. All neutral changes are included.

## DP2485A · CONDITIONAL · Claim and access
Keep the PA2420A ordered L²(I) shell with fixed 0<s<1/2, parity invariance and at most two particles per copy. The target is the entire anomalous pairing column modulo one common phase under squared ℓ² loss. Use FD2460A's independent matched replica trials with a fresh common phase average, known fixed visibility bounded below, unit efficiency, fixed noisy classical flag, passive options and no coherent operation across trials. Each trial accesses at most a fixed k input directions per rail after compression, including the four-slot experiment. Only classical settings can depend on previous records. Pilot laws are independent of the alternative. The upper bound uses the passive options. With N trials the sequential minimax risk has order
    N^(−2s/max(2s+2,4s+3/2)).
Three batches attain this order. This concerns the specified statistical experiment. It makes no assertion about arbitrary collective measurements, growing counter budgets, energy-constrained sources or a universal uncertainty relation.

## DP2485B · PROVED · Physical sign family and contraction norm
Let m≥2k+2, D=m(m−1)/2. Put w=Σ_e σ_e e/√D over the first m clique orbitals' basis determinants e, with independent uniform signs. Let W be its real skew coefficient matrix (upper entries σ_e/√D). Set t²=(2D)^(−2s)/16. Use vacuum mass 1/2, pair block
    B=(1/2−2t²) I/D+2t² ww*,
and vacuum-pair coherence tw up to the trial phase. The Schur complement is the positive uniform term. The trace is one and the squared tail condition follows from support through slot 2D and total mass t². Orbital zero is empty. Use the same common phase and independent relative sign mixture as FD2460. All alternatives have the same pilots.
For a=‖W‖op² we have E a≤C/m. Indeed for fixed real unit vectors u,v, uᵀWv has coefficient square sum ≤1/D by the wedge norm identity. Its moment generating function is bounded by exp(λ²/(2D)) by cosh x≤exp(x²/2). Two quarter-nets of size ≤9^m each (pack disjoint radius 1/8 balls inside radius 9/8) approximate the bilinear supremum within a factor two. Therefore Pr(a>r)≤min(1,2·81^m exp(−Dr/8)). Integrating gives the claim, also for the complex operator norm by real singular vectors. No signs are discarded.

## DP2485C · PROVED · All sectors on one rail
Fix any setting, even one chosen using the history. Project its accessed directions to the m populated orbitals, enlarge to a k-plane P and append independent vacuum for the other components as in RF2421C. Use the same P for both ends of each sign edge at that history. Write U=∧²P, u=Uw, and Δ_j for a change under flipping sign j. All norms below on matrices are Frobenius unless marked op. We use constants depending on k.
    ‖u‖²≤C a,    Σ_j ‖Δ_j u‖²=4 rank(U)/D,    max_j ‖Δ_j u‖²≤4/D.
The first estimate follows by compressing the skew matrix to k coordinates. Hence Σ_j ‖Δ_j(uu*)‖²≤C(a+1/D)/D by the outer-product difference.
The one-particle density of w is WW*. For the elementary skew matrix J_j of edge j we have Δ_j W=−2σ_j J_j/√D and Σ_j J_j J_j*=(m−1)I. For any complex unit vectors f,g,
    Σ_j |f* J_j W* g|² ≤ ‖W* g‖² ≤ a
by the wedge norm identity applied to conjugate(f) and W*g. Also Σ_j |f* J_j J_j* g|²≤m−1 by Cauchy and the projector sum. Expanding both linear terms and the quadratic one in Δ_j(WW*) and summing over the k² compressed entries yields
    Σ_j ‖P Δ_j(WW*) P‖² ≤ C(a/D+m/D²).
In the reduced neutral state S the pair block is UBU. The single block is P times the full one-body density times P minus the one-body density of UBU. This follows by testing every one-body matrix element in sectors zero through two. The latter partial trace is a bounded linear map in fixed dimension. Vacuum is determined by trace. Thus
    Σ_j ‖Δ_j S‖² ≤ C t⁴ (a/D+m/D²).
The uniform pair floor contributes at least c/D on each retained determinant and c(m−k)/D on each retained single by summing over discarded partners. Vacuum is at least 1/2. These estimates hold also for every neighbor. Coherence with vacuum reduces to the pair vector tu up to phase.

## DP2485D · PROVED · Full joint record
Use C separately on the two rails, denoting the projections by u₁,u₂. The neutral product S₁⊗S₂ has square-root squared difference summed over neighbors at most
    C D t⁴(a/D+m/D²).
Indeed on one rail the squared difference of positive square roots is bounded by D times a constant times the squared matrix difference: solve √A X+X√B=A−B in left and right eigenbases with eigenvalues ≥c/D. Tensor expansion then uses unit Frobenius norms of the square roots. This avoids paying the inverse floor of the tensor product.
After phase averaging only the pair-vacuum plus vacuum-pair block changes relative to the neutral product. Its off-diagonal is γ t² u₁u₂* up to adjunction with |γ|≤1. Its diagonal blocks dominate c I/D+t² u_i u_i* because the opposite vacuum probability is at least 1/2. The full block therefore has floor c/D by positivity of the scalar correlation matrix with diagonal one and off-diagonal γ. Its diagonal changes satisfy C's bound by the product rule and bounded norms. The off-diagonal squared changes sum to at most C t⁴(a+1/D)/D by the three projection bounds of C. Apply the same square-root estimate to this block and retain the neutral product estimate on its orthogonal complement. Every accessible record consequently satisfies
    Σ_j H²(p_σ,p_{σ flipped at j}) ≤ C t⁴(a+m/D)
at this setting, where H² is the sum of squared differences of square roots of probabilities. For each effect apply reverse triangle to the Frobenius norm of its square root times the state square root, then sum the effects. Appending vacuum, the fixed control and any classical postprocessing preserve the inequality.

## DP2485E · PROVED · Feedback and quotient
Let A_N be the sum over j of H² between the full neighbor history laws averaged over σ. At each step the increment is the integral of the conditional H² against the geometric mean of the two preceding densities by expanding affinities. Bound this weight by their arithmetic mean. After summing over signs the neighbor half equals the original half by flipping j. Thus D applies pointwise under the original history law to the entire sum over j. Its right hand side depends only on σ, even when the chosen subspace is correlated with σ. Averaging B yields
    A_N ≤ C N t⁴/m.
Classical randomization may be included in the history. The fixed flag outputs commute as in FD2460A, so reading their labels already allows simulation of later decoding.
Take m the ceiling of a sufficiently large constant times N^(1/(8s+3)), so A_N≤D/4. For completeness the mean error in testing the bit σ_j σ_l over ordered distinct j,l is at least 1/4: flipping j reverses it and average total variation is ≤√(A_N/D) by Cauchy. Round any estimate to the nearest sign orbit. If h≤D/2 signs differ after an overall sign choice, squared rounded distance is 4t² h/D since the overlap is real. At most 4h/D of the ordered products differ. Rounding increases distance by at most a factor two by triangle inequality. Thus original mean squared loss is at least t²/16. This proves the lower order N^(−2s/(4s+3/2)).
The independent FD2460F star converse gives N^(−2s/(2s+2)). Taking the larger lower bound matches [DT2484E](../phase-2484-distinct-trials/LAW.md) through s=1/4 and [DR2483E](../phase-2483-directional-ridge/LAW.md) above it. The two restricted families exchange dominance at s=1/4. The statement concerns powers with constants depending on the fixed experiment and smoothness.

## DP2485F · NO-GO · Fixed access matters
If all m directions can be retained on one rail, U is identity and Σ_j ‖Δ_j u‖²=4, excluding the dimension-independent O(1/D) projection estimate in C. The proof cannot grant an unbounded number of modes at the same price. This does not determine the growing-budget optimum.

## DP2485G · NUMERICAL · Checks
[Exact controls](checks/control.py) exhaust six-sign alternatives, projected one-body differences, floor accounting and quotient rounding. They do not verify the asymptotic theorem or priority independently.
