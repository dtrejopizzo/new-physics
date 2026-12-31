# CLOSED · A sign contrast necessary for activation
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1487-4. The post-design simplification uses only the equal-pair wedge decompositions, extending the argument to coarsened records. The larger noise interval and calibration protocol are additional consequences. Keep the 1485 passive vacuum bypass, worst isotropic bath, calibrated aperture and one controlled sign per copy. Let the dominant label be zero after relabelling and the other three equiprobable. Its probability is u=(1+3s)/4. Work first at 1/2≤u<1.

## SL1488A · PROVED · Scalar excess and mass correction
For each recorded effect let E_i be its pullback to the six-dimensional two-electron input under ideal sign i. Use index b for the average over the other three and omit subscripts for mixture u,1−u of 0,b. For a unit real direction ξ in the signed-complement coordinates of 1482 put

    m_i=tr E_i,    r_i=〈ξ,E_i ξ〉,    d_i=r_i−m_i/2.

Any equal pair of distinct labels gives a mixture of simple effects by 1483 A or the passive simulation in 1485 A. A simple unit word has squared overlap at most 1/2 with ξ by complementation. Thus d_i+d_j≤0 for every distinct pair, including after coarsening. In particular d_b≤0 and d₀+d_b≤0. Put a=d₀−d_b and Δ=m₀−m_b. Then d≤(u−1/2)a. If d>0, both m₀ and m_b are at least 2d₀, by d₀≤m₀/2 and −d_b≤m_b/2. Hence d≤(2u−1)d₀≤(u−1/2)m, or r≤um.

With κ=25/199 define f=r d/[(1−κ)m+2κr], taking zero at zero mass. We claim

    f ≤ K(a+max(Δ,0)/2),    K=(u−1/2)u/[1+κ(2u−1)],

for u≤373/547. For a≥0 only d>0 needs checking. Apply r≤um and monotonicity of the scalar fraction multiplying d. For a<0 set y=−a. Then −d≥uy and r_b−r₀=y−Δ/2. Put z=max(0,y−max(Δ,0)/2). We have r≥(1−u)z. Consequently

    −f = r(−d)/[2r+2(1−κ)(−d)] ≥ u(1−u)z/[2(1−κu)].

This uses monotonicity in both nonnegative arguments. The coefficient dominates K exactly when (3−2κ)u≤2−κ. This proves the claim, including z=0.

## SL1488B · PROVED · Observable leakage bound
Let T be total variation between the two recorded distributions m₀/6 and m_b/6 on the maximally mixed code. The definition includes every retained outcome, not just successful detections. For the actual effect compress to the real disk plane and use its two real eigenvectors as ξ in A. The two a terms sum to the difference of real traces on the plane minus Δ. Integrated over outcomes this vanishes by completeness separately at each label. The two remaining corrections integrate to 6T.

In the notation of 1482 C, with eigenvalues l,h, the trace contribution normalized to passive J=4/199 is

    (l−h)²/[(1−κ)m+2κ(l+h)] ≤ Σ_{r=l,h} r²/[(1−κ)m+2κr].

Each summand equals r/2+(1−κ)f. Integrating gives the central ratio bound

    R ≤ 1 + 6(1−κ)K T.

This applies to the actual measurement, with zero effects omitted. For continuous outcomes use densities relative to the sum of the four finite trace measures. At s=.4 the coefficient is 2871/20150. Thus any one percent relative gain requires T≥20150/(100·2871). In a calibration with the actual noisy gate and a deliberate post-gate sign, the distribution at each setting equals s times its ideal distribution plus a common uniform-label component. The observed total variation of identity versus the average of the three other choices is exactly sT. The mixed code can be prepared by uniformly drawing a two-word determinant. This is a population diagnostic, with no unpriced finite calibration in the risk theorem.

## SL1488C · PROVED · Stronger full-area obstruction
For area one the input subspace contains both gate endpoints. Each label preserves the code and therefore its normalized identity. Hence T=0 for any fixed output readout, not merely covariant ones. The same bound holds at any bypass area with T=0. For s≤1/3 the gate itself is passive. Combining with A gives no leading gain throughout

    0≤s≤315/547.

The shrinking prior argument of 1482 C applies at every classical history satisfying the constraint. Equality in the optimized class follows from passive counting after rotating the chosen correlation into occupations. The updated interval supersedes the sufficient endpoints of 1481 and 1482, not their proofs. The 1480 construction still guarantees gain at s=2/3. No exact critical multiplier is asserted.

## SL1488D · PROVED · Asymmetry alone does not suffice
In five physical modes a,b,c,d,e take code basis (3a+4i e)/5,b,c,d and endpoints a,b. Its area is 3/5. Count in the real Householder basis I−2vvᵀ/55 for v=(1,2,3,4,5). No nonidentity endpoint sign maps the first one-body row to a basis ray by the [check](experiments/local.txt). Thus full occupation readout is not sign covariant. Even restricted to two-particle words, permuting every coordinate two-plane would permute their one-dimensional intersections. But the mixed code has only imaginary off-diagonal entries in the physical word basis. Real diagonal gate signs preserve that property and real counting is insensitive to those entries. T is exactly zero. The obstruction therefore applies to a noncovariant partial-area receiver. Whether nonzero T can actually be converted to gain remains open. Next constrain the overlap between label-sensitive outcomes and the disk gradients.
