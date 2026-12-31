# Restriction changes the intrinsic spectrum
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CS1891A–D](../phase-1891-compressed-spectrum/LAW.md), [CC1890A–C](../phase-1890-coherent-chain/LAW.md), [ME1864Y](../phase-1864-modular-escape/ENDPOINT.md). Reopen 1891-4 with actual approaching graph models and a specified invariant observation algebra. All populations below refer to the normalized sum of the common score functionals, not the faithful reference defining the action.

## RD1892A · PROVED · Two population bounds
Use the faithful stationary parent of CS1891A satisfying its equation (1). Take a unital invariant M₂ subalgebra with matrix units eᵢⱼ and α_s(e₁₂)=exp(−isξ)e₁₂ for fixed 0<ξ<log(1/ρ). Write a=D(e₁₁), 1−a=D(e₂₂). Let x+y=1, x>y>0 be the unique weights with

    exp(−ξ)=(y+ρx)/(x+ρy).

Then the sharp supremum over such parents is

    |φ(e₁₂)| ≤ √min{x(1−a), y a}.                              (1)

Indeed in the notation of 1891 the only component of ζ pairing with v=e₁₂Ω lies at (λ,h)=(−ξ,log(x/y)). Let P be that joint projection. The commutant Tomita involution fixes ζ. Its polar form J exp(−H/2) takes Pζ onto the opposite component of ζ, since J reverses both generators. Thus the two squared masses are ||Pζ||² and (y/x)||Pζ||², so ||Pζ||²≤x. Meanwhile ||v||²=1−a and ||exp(H/2)v||²=a by the algebra Tomita identity. Consequently ||Pv||²≤min(1−a,ay/x). Schwarz proves (1) even in type III parents. This uses the parent intrinsic spectrum, not that of the restriction.

For an equatorial self-adjoint unitary with freely chosen phase the maximal absolute Gaussian shifted contrast is therefore bounded by

    U exp(−wξ²) B(ξ) √min{(1−a)/y, a/x},                     (2)

using 2√(xy) cosh(ξ/2)=B(ξ). This prices only the oscillatory component. It also prices the entire binary contrast when φ vanishes on the diagonal.

## RD1892B · PROVED · Sharpness by resonant exchange
Use the CS1891C doublet and tensor with a second doublet carrying the same action and state diag(b,1−b), 0<b<1. The parent state is the product, the signed functional is φ tensor the spectator state and Z becomes Z tensor I. Equation (1) of 1891 still holds by slicing since the spectator state is invariant. Let V fix |11⟩ and |22⟩ and rotate |12⟩,|21⟩ by a real angle with cosine c in [0,1]. This commutes with the joint implementing unitaries. Embed X as V*(X tensor I)V. Evaluation in the spectator state sends e₁₂ to c e₁₂ (the two diagonal spectator blocks each give that term), and e₁₁ to c² e₁₁+(1−c²)b I. Hence

    a=c² x+(1−c²)b,       φ_restricted(e₁₂)=c√(xy).

The diagonal signed terms vanish. For a<x take b decreasing to zero below a and c²=(a−b)/(x−b). For a>x take b increasing to one above a with the same formula. At a=x use c=1. This realizes the supremum in (1) as a limit of faithful parents at exact a, and likewise (2). Tensoring a faithful type III spectator with trivial action preserves the construction. No assertion of attainment at singular spectator endpoints is needed.

## RD1892C · PROVED · Embedding in approaching stars
The parent doublet of B is available as an actual limiting observation algebra in CC1890. Use its identical matrix units on every reference doublet, padding with idle doublets at the same ratio if needed. This is a unital embedding with fixed flow. To verify the limiting common scores, take the repaired residual products W_j A_j* of that construction. Their restrictions to these tests are obtained by summing diagonal doublet blocks. Only level zero contributes after triangular repair, giving in the limit

    m(p−q) [ D₀ ∓ B(ξ)/(1+ρ) [[0,L₁],[L₂,0]] ],    D₀=diag(x,y).

Here L₁=y+ρx, L₂=x+ρy and the scaling tends to one. In the graph pricing notation, set G_j=P^(1/2) A_j Q_j^(−1/2) and J_j=P^(−1/2) W_j Q_j^(1/2). Their summed squared Hilbert–Schmidt norms are U and a quantity tending to b₀²/U respectively, where b₀=2m(p−q). Their summed real pairing tends to b₀. Thus Σ||J_j−(b₀/U)G_j||₂²→0. By Schatten Schwarz, the normalized common densities G_j G_j*/U differ in trace norm by o(1) from P^(−1/2) W_j A_j* P^(1/2)/b₀. Within each doublet this similarity equalizes the two off-diagonal entries. The displayed blocks therefore give limiting common densities (D₀ ∓ √(xy) X)/2 with X the swap. This proves the required identification without assuming compression of the full regular limit.

For the spectator with score density D_b=diag(b,1−b) tensor both P and each Q_j with the same normalized faithful reference proportional to diag(L₁,L₂). Tensor A_j and W_j with √D_b. Commutation with the reference tensors G_j,J_j by √D_b as well. All traces in the pricing proof are unchanged, the dual covariances still agree, and the bottom classifier densities tensor by D_b so their raw discrimination masses are unchanged. The resulting faithful stars therefore approach the same harmonic bound. The resonant embedding of B now applies. The bottom contrast before smoothing on the original visible doublet tends to the off-diagonal density (U B(ξ)/2)X by CC1890C, so the restricted contrast acquires exactly the same factor c. No new hypothesis about the hidden rows is used.

## RD1892D · NO-GO · Common compression does not descend
Take a=1/2, b=1/4, x=2/3, y=1/3, giving c²=3/5. The restricted state is tracial and the signed off-diagonal is nonzero. If (1) of 1891 held on this invariant subalgebra, its intrinsic generator H would vanish and CS1891A would force λ=0 on the response. This contradicts ξ>0. More generally every nonzero restricted off-diagonal requires a=x for that compression by the same joint curve.

Thus even limiting records of actual approaching stars need not satisfy the common compression identity internally on every invariant subalgebra. The inherited inequality (1) still holds for compressed parents. This does not disprove compression on the maximal regular limit or settle whether all stars admit a larger compressed representation. That dilation question remains OPEN.
