# CLOSED · Affine posterior sectors under correlated exchange

## Record check

Reopen [1111](../phase-1111-correlated-head-cluster/FINAL-MEMO.md) with a tilted cluster and joint exterior noise, and [1129](../phase-1129-weighted-factor-prefixes/FINAL-MEMO.md) with unbounded inverse overlaps. Use a shared quadratic-loss observable. [Checks](checks/) and [search](bibliography/) are separate from the proof.

## APS1130A · PROVED · Common record for two components

In a finite reducing sector let the unnormalized mean be W=A+B>0 and the signed moments D_i=u_i A+v_i B, with positive semidefinite A,B and real report vectors u,v in the allowed cube. Set

    X=2 ∫₀^∞ exp(−sW) A exp(−sW) ds,   X_i=v_i I+(u_i−v_i)X.

Since 0≤A≤W, integration yields 0≤X≤I and WX_i+X_iW=2D_i. All X_i commute. For a normalized report POVM E the sector optimum minus its payoff is exactly

    Σ_i ∫ Tr W (x_i I−X_i) E(dx) (x_i I−X_i).

Expansion gives the constant Σ_i Tr W X_i² minus the quadratic payoff. Measuring X and reporting the affine vector attains zero deficit. Thus even noncommuting component states permit a joint optimal record for these targets. With W≥wI the deficit bounds below w times the same sum without W. This identity concerns a shared squared-error decision, without a preparation or entropy equality claim.

## APS1130B · PROVED · Split reducing space and tilted compression

Use [1109A](../phase-1109-false-tail-floor/FINAL-MEMO.md) with arbitrary gauge-invariant quasifree residual covariance of trace η=o(1), no auxiliary observations. Suppose a reducing projection C for that covariance contains the head H and satisfies

    Tr C P_T=o(M),     Tr C P_B=o(D)

on selected tails and register. No commutation with their projections is required. The exterior R=I−C allows arbitrary joint tail-register covariance. No scalar head or head-register restriction applies. Work with the selected diagonal removed at O(δ²) as in 1111B. Pinch on cluster vacuum and exactly two exterior occupations, projection P=∧²R in the two-particle sector. More precisely use the compression to that sector for the following calculations. A tilted register can create off-block terms, addressed below.

For a split register commuting with C, the dephased conditional register mixture splits into inside and outside with weights d/D and 1−d/D. Conditional on either choice the cluster and exterior inputs factor for each fixed head direction or absent head. Number-preserving scalar collection and the reducing residual preserve this product on even observables. Separate number symmetries make P reducing. The exterior output restricted to two occupations depends only on that choice. Cluster vacuum probabilities multiply it, so averaging labels yields exactly A and B of part A, including the respective weights. A zero component can be dropped. For vacuum residuals the cluster vacuum probability is (1−p)^s with s the number of active cluster inputs, independent of head direction. Trace dilution changes each probability by at most η, since nonvacuum residual probability is ≤η. Traceless label scores and the uniform lower bound (1−p)² therefore give ||u||+||v||=O(η). For g=min spec G of the collected sea, W≥c g² I on P: the unselected sector alone has mass at least 1/8, and each exterior conditional covariance is G restricted to R plus an optional p times a register projection. Its vacuum determinant is bounded below by (1−η)(1−p−O(η)) by the determinant lemma. Its odds dominate gI, so its second exterior density gives the bound.

**Correction of scope before closure.** For tilted C the compression calculation still holds after splitting each register vector, since cluster vacuum and cluster number symmetry kill cross terms in the compression. But off-block matrix elements of the original dephased functional can survive. We impose [C,P_B]=0 for the decision conclusion below. This implies a split tail as C contains H. Small trace overlap alone does not justify pinching at the contrast scale.

## APS1130C · PROVED · Aperture with arbitrary exterior mixing and split cluster

Under the corrected split hypothesis write h for the truncated dephased global deficit. Since the sector reduces all moments, h dominates the sector deficit by replacing only its record. Let Q be the second report moment. From A, the squared triangle inequality on E(dx)^(1/2) applied to each vector in P, and ||X_i||=O(η),

    P Q P ≤ O(η²)P + O(h/g²) P

and more sharply the deviation term has trace O(h/g²). Therefore for V embedded by exterior multiplication and q=Tr(V* Q V)/D,

    √q ≤ O(η + √(h/(Dg²)) + √(Tr C P_T/M + Tr C P_B/D)).

Indeed PV is a contraction, and the missing squared HS mass divided by D is bounded by the two displayed marginal fractions by FTS5. The coherent increment is O(t√q)+O(t(η+1/√M)) by the joint-capture moment bound of 1111C (report polynomials vanish at zero, with squared magnitude bounded by a constant times squared report norm). Optimizing against −h bounds contrast by o(t)+O(δ²+t²/(Dg²)). Thus positive linear contrast requires Dg²=O(δ), giving R_edge=Ω(log(1/δ)) by 1109B and S=Ω(M) by [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md). Here R_edge denotes the dimensionless upper band edge, distinct from projection R.

## APS1130D · PROVED · Dense violation of the inverse budget

Take C spanning the heads and one register vector. Give it odds D⁻² times identity plus an off-diagonal head-register pair of strength 1/(2D²). On the exterior take simple odds 2^(−D−j), j=1,...,M+D−1. Choose the D−1 exterior register vectors as distinct normalized Fourier columns in this eigenbasis, with tails the complement. The trace vanishes asymptotically. Every exterior eigenvector has register weight (D−1)/(M+D−1), so even deleting o(M) eigenvectors leaves exponentially large squared inverse overlaps. No separate tail-register invariance holds since the register projection is not diagonal in this simple spectrum. The interval construction of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) applies since the smallest collected occupation exceeds its initial leakage and the maximum vanishes. Thus the inverse budget can fail without evading the aperture obstruction.

## Next decision · OPEN

Can off-block register coherences be controlled for a reducing cluster tilted relative to the register? The affine argument alone only optimizes the compression. Extensive head mixing, finite-temperature implementation and priority remain open.
