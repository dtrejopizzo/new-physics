# Balanced contrast at a prescribed nonzero modular frequency
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TC1889A–C](../phase-1889-tilted-chain/LAW.md), [pricing ME1864Y](../phase-1864-modular-escape/ENDPOINT.md), [stationary law](../phase-1888-spectral-response/LAW.md). Reopen 1889-3 using a symmetry exchanging labels inside one matrix factor. Invariance below means invariance under the common reference modular flow on the bottom classifier algebra.

## CC1890A · PROVED · Doubled reflection
Use all strict budgets and symbols of TC1889A. Choose x,y>0 with x+y=1 and x>y. Set D=diag(x,y), X the two-coordinate swap and

    L₁=y+ρx,   L₂=x+ρy,   ξ=log(L₂/L₁),
    B=(1+ρ)√(xy/(L₁L₂)),   u=t B.

Here 0<B<1 since L₁L₂−(1+ρ)²xy=ρ(x−y)². Varying x gives every 0<ξ<log(1/ρ). Replace H by H'=H⊗D. On each matched pair from level j to j+1 use

    S = [ (−1)^j u X      √(1−u²) I ]
        [ √(1−u²) I      −(−1)^j u X ].

This squares to I. Set Y=m(pH'+qSH'S)/(p+q). After removing the common positive scale, pH'+qSH'S separates into pairs (source 1,target 2) and (source 2,target 1). The first has diagonal entries (p−qρ)x+qu²L₁ and (q−pρ)y−qu²L₁, with off-diagonal magnitude qu√(1−u²)L₁. Its determinant is

    (p−qρ)(q−pρ)xy − pq u² L₁L₂ = 0

by TC1889A. The other exchanges x,y. The first diagonal in each pair is positive, hence Y≥0 with trace m. Increasing u would violate positivity.

## CC1890B · PROVED · Pricing and exact blindness
Use TC1889B with H' and the above S. Interlevel upper blocks still cancel since the interlevel swap preserves D. In the original triangular coordinates the diagonal level blocks of the products are H_j tensor

    C_{±,j}=m(p−q) D ∓ (−1)^j m c(a−d)u/(1+ρ) [ 0  L₁ ]
                                                       [ L₂ 0  ].

This follows by expanding HS and SH as in TC1889B, using dp−aq=ρ(dq−ap). Apply the earlier scalar triangular corrections tensor these fixed matrices, removing the last block. Their trace norms vanish by the tensor norm identity and the original correction estimate. Order the resulting lower block triangular products by level and then original coordinate, retaining doublets. Within each doublet choose common reference P proportional to diag(L₁,L₂). Similarity by P^(−1/2) on the left and P^(1/2) on the right replaces both off-diagonal factors by √(L₁L₂). The resulting C matrices are positive of rank one since the off-diagonal magnitude is m(p−q)√(xy). Only level zero has nonzero diagonal blocks after repair.

Let J act by (−1)^j diag(1,−1) on level j. It preserves H', reverses S and exchanges both the products and their corrections. In the TC1889B column repair choose the minus correction factors by left multiplication by J of the plus factors. Thus the added seed Σ B_j⁻¹ C_j B_j⁻¹ of that repair (here C_j denotes the correction score covariance there) commutes with J. The scaled repaired seed Y' is invariant, and ω_±=(aI±cS)Y'(aI±cS) are exchanged by J. Scaling tends to one, all added traces vanish and the dual covariances agree by the same two append operations. Raw budgets are exact by the sign-sector argument there.

Multiply successive reference doublets by exp(λ i) for increasing integer index i, with λ real positive. At fixed chain size the strictly lower blocks vanish under similarity as λ grows. The summed trace norms tend to the scaled b/(1−ρ^l) by positivity on the diagonal. Choose λ at each size so the pricing error is below 1/n, all distinct doublets have minimum log separation at least n, and P has simple spectrum. Give idle rows distinct additional eigenvalues. ME1864Y and TC1889B then give faithful stars at exact U with C→kh. The bottom references used in pricing do not change the common classifier action. Any common invariant effect is diagonal, hence commutes with J and has identical expectations under both label functionals. In particular masses are M/2 each and optimal invariant success is exactly 1/2 after normalization at every size. There is no central summand flag.

## CC1890C · PROVED · Full smoothed success in this family
For each fixed w>0 the limiting normalized optimal success is

    (M + U B exp(−w ξ²))/(2M).

Indeed before the vanishing trace norm repair the contrast density is 2acm(SH'+H'S), since S anticommutes with neither term in general but S²=I. Within a doublet on level j its block is 2acm (−1)^j u times the corresponding diagonal entry of H_j times X, using XD+DX=X. Interior diagonals vanish. The trace norm sum of these blocks is A u(h₀+h_l)→U B in the notation of TC1889C. Gaussian averaging multiplies them by exp(−wξ²). All other entries acquire factors at most exp(−wn²). On the active space of dimension O(n²) the trace norm of that remainder is bounded by the square root of dimension times its Hilbert–Schmidt norm, which tends to zero by the uniform initial trace norm bound. Repairs contribute o(1) by trace norm contraction. Binary optimization gives the formula by the positive spectral projection of the smoothed difference. Measuring X on the first level alone and guessing randomly elsewhere attains the limit. Translating this decision gives the same contrast times cos(ξs) at modular displacement s.

Thus genuine nonzero-frequency contrast survives at fixed splitting. It falls strictly below T/(2M) for this construction. As ξ decreases to zero through positive values the family approaches T/(2M) for any fixed w. Together with SR1888B this proves the exact coarse supremum even under exact invariant blindness and balanced masses for w≥1/8. There is no uniform separation from zero frequency in that supremum. For finer widths the universal optimum remains OPEN. These are auxiliary star scores, not electronic phase measurements.

## CC1890D · NUMERICAL · Control
At M=5,L=1,T=6 and x=2/3, ρ=2/5, ξ=log(4/3), B²=49/54. At w=1/(16 log 2), use log 2>2/3 from the positive atanh series, log(4/3)<1/3 and exp(−s)≥1−s. The [script](checks/control.py) verifies B>119/125 and the [output](experiments/control.txt) certifies success above 59.4 percent. The grid tests pair determinants and similarity identities, not convergence of a finite device.
