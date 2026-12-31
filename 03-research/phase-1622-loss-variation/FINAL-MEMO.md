# CLOSED · Variation cost for the single-arm generator
## Record check
[Screen](bibliography/). Reopen [1621 C](../phase-1621-neutral-pilots/FINAL-MEMO.md) under aggregate regularity. The two-cap scaling was selected during analysis. Priority OPEN.

## LV1622A · PROVED · A second-order calibration error
Keep 1621 A with generator n₁, two-disk signal z, target X=zz*, s=||z||²≤2, Y=sX, and N slots. Powers t_ij in fixed [τ,T]⊂(0,1] with τ<T obey
    Σ_{i<N} ||t_(i+1)−t_i||² ≤ N δ²,   0≤δ≤1.
Here t_i is the four-vector of powers. Fix the path before private settings. Allow arbitrary correlated even baths in the disjoint passive rows of [1620 A](../phase-1620-thermal-pooling/FINAL-MEMO.md). The source phase has second differences bounded by κ≤1/4 without cuts. No access to the bath or drift. Define U_i=t_i1 t_i2, V_i=t_i3 t_i4, λ_i=√(U_i V_i).

Use signal with probability 1/2 as in 1620 A, giving W_i with scalar bath first moment λ_i exp(iφ_i) z. With probability 1/4 each choose pilot U or V. Draw independent fair bits p,q, occupy 1 or 3 according as p=1 or 0 and 2 or 4 according as q=1 or 0. Return 16(2p−1)(2q−1) times the measured occupation product on rails 12 for U or 34 for V. Zero-fill all unselected readings. These diagonal pilots commute with n₁. The signed difference in 1620 A selects U_i or V_i times bath identity, since the coefficient of pq in (1−p)(1−q) is also one. Denote these two readings by Uhat_i,Vhat_i. No transmission knowledge beyond the fixed bounds is used.

For distinct i,j the symmetrized product (Uhat_i Vhat_j+Vhat_i Uhat_j)/2 has mean M_ij satisfying
    M_ij−λ_i λ_j = (√(U_i V_j)−√(V_i U_j))²/2 ≤ C_τ ||t_i−t_j||².
The last inequality follows by bounded derivatives on the power box and vanishing at equality. This converts the inability to measure λ_i directly into a quadratic mismatch. For lag h the sum over all i of squared differences is ≤h² N δ² by telescoping, Cauchy and at most h uses of each increment.

## LV1622B · PROVED · Rectangles with two caps
On either nearly equal stretch of m slots, use all translates of 1≤h<k with hk≤P and h≤H, 2≤P≤m/2, 1≤H≤P^(1/4), integer caps. The number of shapes D is comparable to P log(eH) by summing floor(P/h)−h (for large P each term is comparable to P/h, with bounded small P handled directly). Each has Θ(m) translates since h+k≤P+1.

Use the Hermitian signal average of [1617 A](../phase-1617-lag-products/FINAL-MEMO.md) on a,b,c,d=i,i+h,i+k,i+h+k. For the denominator average the product of the two symmetrized pilot readings on (a,b) and (c,d). All four slots are distinct. Let d₀ be the average of M_ab M_cd, lying in [τ⁸,1]. The signal target is d₀ρY with
    ρ = average[λ_a λ_b λ_c λ_d cos(φ_a+φ_d−φ_b−φ_c)] / d₀.
When κP≤1, ρ≥τ⁸ cos(1) and ρ≤1. Furthermore
    1−ρ ≤ C_τ (κ²P² + δ²H²).
Indeed the phase contrast is bounded by κhk and each pair mismatch averaged over translates costs at most C_τ h²δ² since m is comparable to N. Multiply the two pairs using boundedness. This handles concentrated jumps without a pointwise smoothness assumption.

Divide the signal average by the denominator clipped to [τ⁸,1], obtaining F. Conditional on earlier records,
    E||F−ρY||_F² ≤ C_τ [s²/N + 1/(ND)].
To verify, the singleton identity in 1620 A applies to each of the three local readings. Distinct centered supports are conditionally orthogonal. A fixed slot has ≤4D incidences, a pair ≤4D as well, a triple ≤3 completions and a quartet one. The total incidences per support size are O(mD). Thus the numerator variance is bounded by C[(s³+s²)/m+(s+1)/(mD)] and the denominator variance by C/m, expanding its four fixed product types separately. Clipping and the ratio bound of 1620 B give the claim.

## LV1622C · PROVED · Joint rate
Write B=min(N,1/κ) with B=N at zero, L(B)=B log(eB). Put
    A=1/N+κ⁴+1/√(N L(B))+δ⁴,    a=√A.
For A above a small fixed threshold use I. Otherwise take P₀=floor(min(B/10,1/A)), H₀=floor(P₀^(1/4)). The first shape count D₀ satisfies 1/(ND₀)≤C A². Indeed D₀ is comparable to L(P₀), and in the 1/A branch A/N≤A². Compute F₀ on the first stretch and set
    d=max(a,min(2,√||F₀||_F)),    r=√(d/a),
    P=max(2,floor(P₀/r)),    H=max(1,floor(H₀/r)).
These satisfy H≤P^(1/4) since H⁴≤P₀/r when H>1. The second shape count satisfies D₀/D≤C r² by the cap ratios and log(eH₀)/log(eH)≤H₀/H. Both phase caps meet κP≤1.

By B, E d²≤C_τ(s²+A). For s≥a, choose c_τ>0 with c_τ²<τ⁸ cos(1)/2. Then
    Pr(d<c_τ s)≤C_τ(1/(Ns²)+A²/s⁴)
by comparing to the first target norm. Averaging the conditional second bound gives ≤C_τ(A s²+A²) since E r²=E d/a≤C_τ(1+s/a). Apply positive projection and the radial inverse of [1615 B](../phase-1615-affine-span/FINAL-MEMO.md). The squared error relative to √ρ X is bounded by a constant times the deviation norm for s<a and by C_τ times its square divided by s² for s≥a. Jensen gives expected cost O_τ(A).

The remaining squared bias is ≤s²(1−ρ)². For s<a this costs ≤A, and for s≥a the bad event costs ≤C_τ A by the probability bound. Otherwise r⁴≥c_τ² s²/A. The floors at two and one cost O(κ⁴+δ⁴). The remaining cost is bounded by
    C_τ A (κ⁴P₀⁴ + δ⁴H₀⁴) ≤ C_τ A
because κP₀≤1 and H₀⁴≤1/A. Thus the total risk is O_τ(A). The procedure uses exactly N preparations. Post-design strengthening: set δ to zero in the tuning alone and call the resulting A value A₀. All variance, pilot and bad-event estimates still hold with A₀ since the positive lower bound on ρ is independent of variation. The good-event variation cost is now bounded by C_τ δ⁴(1+A₀ H₀⁴)≤2C_τ δ⁴. Thus the same total order holds without knowing δ.

## LV1622D · PROVED · Sharp loss cost
For the lower test take an interior amplitude x in (√τ,√T) and choose fixed c>0 small enough that x±cδ stay in the interval and 4xc≤1. Use the 1621 C mixture on rail 1 with l=x−cδ, h=x+cδ. Every path obeys the budget since the maximum power jump is 4xcδ. The competing constant power is x²+c²δ². At zero phase the entire returned experiments agree including all invariant pilots, yet the squared risk floor is
    (c²δ²/(x²+c²δ²))² ≥ C_(τ,T) δ⁴.
Here the constant is positive for a fixed nondegenerate interval. This lower bound also applies under the stricter maximum per-step power-vector change δ. For the remaining lower terms use constant losses in [1619 C](../phase-1619-dyadic-drift/FINAL-MEMO.md) and [1616 C](../phase-1616-hidden-resets/FINAL-MEMO.md). Invariant pilots and known tags can be simulated from the rotated input experiment. Hence whenever B log⁵(eB)≤N or B log(eB)≥N the minimax order is Θ_(τ,T)(A). For arbitrary sequences consistency holds exactly when δ and κ both vanish as N grows, by the upper bound and the two identification floors. In particular at affine phase the loss threshold for retaining order 1/N is δ=O(N^(−1/4)).

This is a rate theorem for fixed transmission bounds, ideal readout and known curvature bound. It supplies no useful finite constant at low transmission. Next test a finite resource comparison against matched controls rather than extrapolating this asymptotic law. All gates OPEN.

## LV1622E · NUMERICAL
[Controls](experiments/local.txt) give finite signed differences, mismatch identities, 39960 cap comparisons, 1008 binary paths and exact collision examples. No optimal constant is inferred.
