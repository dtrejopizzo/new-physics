# CLOSED · Quadratic penalty for tilted records

## Record check

Reopen [1130-2](../phase-1130-affine-posterior-sector/FINAL-MEMO.md) without pinching the original tilted experiment. Use the multiplier proof in [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). [Checks](checks/) test a sharpness control. [Search](bibliography/) incomplete.

## TRP1131A · PROVED · A shared-record perturbation bound

Use a finite experiment with fixed report dimension and cube [-1,1]^k. Write W>0,D_i for the compressed mean and scores on P, and U,V_i for their respective P-to-complement blocks (rows in P). Assume the compressed problem has commuting affine optimizers X_i as in 1130A. For a full POVM E let h be its global deficit and d its compressed deficit, measured against separate optima. Define

    b²=||W^(−1/2)U||_HS² + Σ_i ||W^(−1/2)V_i||_HS²,
    L=1+max_i ||W^(−1/2)X_i W^(1/2)||.

Then d ≤ 2h + O_k(L² b²). Indeed a block diagonal measurement can attain the sum of compressed optima to arbitrary precision. Only the cross payoff can reduce d. In each cross polynomial 2x_i V_i−x_i² U subtract the constant 2X_i V_i−X_i² U since the integral of the off-diagonal POVM block vanishes. The remainder factors as

    (x_i−X_i)[2V_i−(x_i+X_i)U].

Taking a POVM density against its scalar trace measure, apply integrated HS Cauchy–Schwarz to E^(1/2)P(x_i−X_i)W^(1/2) and the adjoint pairing with W^(−1/2)[2V_i−(x_i+X_i)U] (I−P)E^(1/2). The first squared norms sum to d by 1130A. The second integrate to O_k(L² b²) by normalization and |x_i|≤1. Thus d≤h+O_k(L b √d), proving the bound.

If −sW≤D_i≤sW then L≤1+O(s log(2+rank P)). In a W eigenbasis the similarity transform of X_i is the multiplier 2w_j/(w_i+w_j) on W^(−1/2)D_i W^(−1/2). The sorted-mask integral of 1113D works in operator norm too because both diagonal factors are unitary.

## TRP1131B · PROVED · Exterior occupation price

Use the tilted hypotheses of 1130B, including the two small marginal fractions, with no split assumption. Set R=I−C, P=∧²R, l=log(2+D), η the residual trace and g the smallest collected sea occupation. Diagonalize the compression of C to the register B. Write each register basis vector as a sum of its exterior and cluster parts. Define

    τ=Σ_{j: Rb_j≠0} ||C b_j||².

Pure cluster vectors do not count. The compressed two-component calculation of 1130B gives W≥c g² I, s=O(η), and common affine optimizers. In detail, splitting the uniform register mixture gives two positive exterior outputs (one exterior input or none), each multiplied by its own conditional cluster vacuum probabilities. The latter differ from their label-independent vacuum-residual values by at most η uniformly, even after conditioning on register location. Cross terms have unequal cluster charge and vanish within P.

For the off-block terms keep every mixed basis vector, each head direction or absence and label separately with its nonnegative truncated probability, including 1/D. Collection is covariant under separate cluster and exterior number rotations because the residual reduces C and the attenuation is scalar. Thus the only contribution with rows in P and columns outside P comes from the exterior register ket and cluster register bra. Its columns have one cluster and one exterior electron. Diagonal inputs have zero such block. On unused source rails the reduction is taken before collection.

For each term the two diagonal inputs and the cross input form a positive two-by-two operator matrix after collection and compression to the respective row and column sectors, by complete positivity. This also follows by retaining a two-valued flag on the two register components. Sum these matrices, multiplying the second flag by the real score (or one for the mean). The top block is ≤W and the bottom has trace ≤η τ/D: the cluster input leaves the exterior input vacuum, and exactly one exterior detection requires at least one exterior residual particle, of probability ≤η. Scores have modulus at most one. The Schur complement after enlarging the top block to W gives b²≤(k+1)η τ/D. No commutation of the exterior and register projections is needed.

## TRP1131C · PROVED · Aperture consequence

Assume

    (1+η l)² η τ = o(D² g²).

Then the linear contrast of 1130C still requires S=Ω(M), R_edge=Ω(log(1/δ)). Indeed A–B give d≤2h+o(Dg²), since rank P is polynomial in D. The compressed moment estimate of 1130C uses d in place of h, giving √q≤o(1)+O(√(h/(Dg²))). Maximizing the joint-capture gain against −h yields o(t)+O(δ²+t²/(Dg²)) as there. This includes τ=0. It permits nonzero angles independent of δ at fixed noise and dimension subject to the displayed asymptotic budget. For example a single cluster tail direction rotated toward one register vector through angle g has τ≤g². One may prescribe the residual in the rotated splitting, leaving its eigenvalues unchanged. The condition is sufficient only and can demand very small angles.

## TRP1131D · PROVED · Quadratic order in the abstract problem

With mean I/2 on two dimensions and one signed moment ε times the exchange matrix, 0<ε≤1/2, the two label weights (W_full ± D_full)/2 are positive. The coordinate compressions have zero optimum. The common full optimizer is twice the signed moment, with explained payoff 4ε² by completing the square. Here b²=2ε². Thus the possible improvement over pinching cannot uniformly be o(b²). This control makes no claim of sharp electron scaling.

## TRP1131E · PROVED · Directional refinement after the scalar test

Let Y be any contraction into P approximating the embedded informative isometry V with ||Y−V||_HS²=o(D). Put ρ=1/||Y*W⁻¹Y||. Then YY*≤W/ρ by conjugation, and ρ≥c g². For each positive deviation integrand in 1130A its trace against YY* is bounded by its trace against W divided by ρ. Thus √q≤o(1)+O(√(d/(Dρ))) using ||X_i||=O(η) and the HS replacement error. The conclusion C holds with g² replaced by ρ in the tilt budget since linear gain forces Dρ=O(δ). In particular one may remove weakly occupied spectral directions of W carrying o(D) squared informative mass before evaluating the cost. This refinement was added after the abstract control.

## Next decision · OPEN

Determine the directional cost for large principal angles with sparse cluster incidence. Extensive head mixing, hardware and priority remain open.
