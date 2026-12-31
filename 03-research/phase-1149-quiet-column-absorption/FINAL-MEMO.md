# CLOSED · Dimension-free absorption of incident errors

## Record check

Reopen [1148-2](../phase-1148-incident-score-cancellation/FINAL-MEMO.md) at concentrated exchange. Use its expansion but replace the global near-optimality estimate by a local comparison for every record. [Checks](checks/) test scalar budgets. [Search](bibliography/) incomplete.

## QCA1149A · PROVED · Statement

Keep the [1146](../phase-1146-fourth-direction-frontier/FINAL-MEMO.md) matched experiment with arbitrary collected sea G, η=Tr G=o(1). With E=T⊕R let ρ=||G_EH||₁. Let R_g be a subspace of the register, R_b its register complement of dimension k=o(D). A sufficient budget is

    η² + D ||G P_{R_g}||_HS² + ρ k/D = o(t).

Then Δ=Φ(G_TT)+o(t), with the same sharp contraction frontier, clean-fraction criterion and isotropic transition of 1146–1148. In particular η^(3/2)=o(t) alone suffices.

Indeed choose R_b from right singular vectors of the map G restricted to R whose singular values exceed √η/D. Their sum is at most η, so k/D≤√η and D times the remaining squared sum is ≤η^(3/2). Also ρ≤η. This selection requires no reducing register subspace. It only determines a comparison of records. For zero η take the whole register as good.

## QCA1149B · PROVED · Three blocks

Use the two-particle expansion of 1148B. Pinch into

    P_g=H wedge R_g,    Z_b=(H wedge R_b)⊕(H wedge T)⊕∧²H,    L=∧²E.

Keep the joint optimum inside Z_b intact. At first order the only Z_b to L links are from H wedge R_b. Their total trace norm over all moments is O(ρ k/D). In fact the single update with a head projector keeps a head on both sides. The register single update exiting to L sends h wedge y to a constant times (P_E Gh) wedge y divided by D for y in R_b. The double-update derivative exiting to L has the same form after a bounded head matrix. Thus the tensor trace bound is O(ρ k/D), without a factor from the tail dimension. Higher remainders cost O(η²). On L the leading mean is W_L of 1148B and scores vanish to first order.

Write u=||G P_{R_g}||_HS. Apart from the scalar multiple of the vacuum joint experiment, the first-order columns incident to P_g have HS norm O(u+η/√D) per moment. For the single head update this follows from the action h wedge y ↦ C h wedge Gy with bounded C. For the register update one has Gh wedge y divided by D, and for the double derivative the two terms have G acting on the head or on y, again divided by D. The adjoint derivative internal to P_g obeys the same bound. For score ij the exiting column vanishes on the complementary head k' since C_ij kills it. Internally every nonzero signed entry has at least one incident head index i or j, including for the adjoint derivative. The scalar vacuum coefficient det(I−G) is kept exactly in this comparison.

## QCA1149C · PROVED · Absorb against the same compression

For an arbitrary record let d_g be its vacuum head payoff deficit on P_g, including joint capture weight and det(I−G). Its trace normalization is proportional to 1/D with a coefficient bounded below. With the notation of 1148C the incident and squared-report residuals on R_g therefore have HS norms ≤C√(D d_g) by the pointwise slack inequality there. This uses the actual compression, without a substitution of order η for its deficit.

Compare its dephased payoff with the sum of the vacuum tetrahedral rule on P_g evaluated with all first-order internal terms, the optimal Z_b payoff and zero on L, plus the exact other-sector optima. Denote this benchmark by J₀. By B, the incident residual estimates and HS Cauchy–Schwarz, the payoff is at most

    J₀ − Tr W_L Q_L − d_g
       + C √(D d_g)(u+η/√D) + O(η²+ρ k/D+t²).

Indeed on exiting columns the ideal incident moments land inside P_g, and internally one uses the incident row by adjunction if needed. The mean uses the constant squared-report moment r². The cross term minus d_g is at most C' (D u²+η²) by completing the square. Conversely the benchmark is achievable to O(η²+t²) by the block diagonal record. Consequently every record pays at least Tr W_L Q_L−o(t) in dephased regret. The error is uniform over records. A record with exact tetrahedral compression and optimal Z_b and other compressions pays this price to o(t) even if it has off-diagonal effects: d_g=0 kills the incident errors exactly.

## QCA1149D · PROVED · Recovering the full frontier

Apply the full fourth-character upper estimate of 1146A on H wedge R to a near optimizer, compressing the fourth direction into L as in [1147B](../phase-1147-register-exchange-universality/FINAL-MEMO.md). Part C charges the full L moment even for the noisy register columns. The exterior price has bounded order O(t) for a near optimizer since the block benchmark gives contrast at least −o(t) (register loss and nonvacuum cross errors are o(t)). The Schur sandwich and rank stability of 1147C–D with G_EE and identity dressing yield the upper bound Φ(G_TT)+o(t).

For the lower bound take the maximizing ordered contraction Y in Φ(G_TT) and restrict its **input** to R_g. This cannot increase the positive quadratic cost. The normalized response lost is at most k/D by the trace norm of the deleted input projection. Embed the restricted map by exterior multiplication and use the four effects of 1146B on P_g and L, retaining the optimal Z_b measurement. Their P_g compression has d_g=0. Their L price is exactly B Tr Y_g*(G_TT tensor I)Y_g /D for the leading mean. The cross columns from R_b have zero effect against L by construction. Hence the original full value is attained to o(t). The sole loss of response from restriction is O(t k/D)=o(t), distinct from the dephased coupling cost in B.

## QCA1149E · PROVED · Strict regime

Take t=D⁻⁶, η=D⁻⁴/ log(2+D) with integer D growing, and choose the environment count to make M=D² (round D²/δ² down with δ=128t). Then η^(3/2)/t tends to zero whereas √D η √(η+t)/t diverges. For a fully mixed stress take a unit Fourier vector v on K ports and G=η(vv*+I/K)/2. Every head couples to register and tails. Its smallest occupation is η/(2K), above the initial leakage in [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md), and its largest tends to zero. The sharp gain approaches At because all but one tail eigenvalue are o(t), by testing Y equal to V projected off that one direction and using the first marginal. This is an asymptotic existence result.

## Next decision · OPEN

Can the cost ρ k/D be reduced by retaining L components attached to noisy register directions in the same optimized block? The proof still uses a first-order expansion and does not resolve the full geometric ladder at arbitrarily small contrast. Hardware and independent priority remain open.
