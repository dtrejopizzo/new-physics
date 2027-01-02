# Eliminating the electronic frame optimization
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [WT2447](../phase-2447-weighted-transfer/LAW.md) for explicit evaluation. The extension to variable coupling was added after inspecting the full-phase argument.

## DP2448A · CONDITIONAL · Experiment
Keep WT2447A. Write m=√D and u=sin²(θ/2). For each unit output ray pull its projector through the known control channel. Write S for its trace and normalize to trace one, with diagonal a≥d after relabeling branches, off-diagonal modulus c and determinant δ=ad−c². Ignore zero effects. Define
    J=max(c²u, min(cu,c²/(mδ))).
Use infinite quotient at δ=0 and J=0 at c=0. We prove
    F(D) ≍ max(1/m, sup S J)
with absolute constants. Only the output ray remains to optimize. Use WT2447E for the resulting risk.

## DP2448B · PROVED · Pure component bound
Strip the factor S/2 from the electronic effect. For determinant branches w₀,w₁ the remainder is
    E'=vv* + (δ/a)w₁w₁*,    v=√a w₀+β w₁,   |β|=c/√a.
Use W,L,K of WT2447 for E'. Each branch is a unit determinant, their distance ≤4√u by expanding the two one-body differences (also for swapped labels). Write A_i,B_i for absolute hp,jr components, H_i for the norm on hj,hr. Use subscript v similarly. The four-index Plücker identity gives A_i B_i≤2H_i. For v its defect costs O(cu) by the two differences in the cross wedge as in CC2443D. Hence
    A_v B_v ≤ C(√L+cu),    A_v B_v ≤ W/2.
The residual branch contributes at most Cδ H₁≤C√L. Squaring and using min(W,cu)²≤Wcu gives |K|²≤C(L+cu W). Thus the ratio costs O(1/m+cu).

## DP2448C · PROVED · Determinant penalty
For δ>0 we have H₁≤√(L/δ), H₀≤C(√L+cH₁) by expansion of v. Expand K in the original two branches. Diagonals cost at most C(H₀+dH₁), where d=(δ+c²)/a≤2(δ+c²). For A₀B₁, if B₁≤2B₀ use 4H₀. Otherwise B₁≤8√u by branch distance and A₀≤C(√W+cA₁) by expansion of v. This costs at most C(√(uW)+cH₁). Interchanging A and B gives the other cross term. Each cross coefficient has modulus c. Therefore
    |K|≤C(√L+c√(L/δ)+c√(uW)).
Squaring, dividing by W+mL and taking the better bound with B proves the proposed upper estimate after restoring S/2. Here S≤2. Zero denominators have zero transfer.

## DP2448D · PROVED · Constructive lower estimate
The [CD2444B](../phase-2444-control-dephasing/LAW.md) frame has L=0, W=u and |K|=cu for E'. This attains c²u for u>0. It suffices to consider 0<c<1/16 since otherwise cu≤16c²u. If mδu≥1 the second term of J is already ≤c²u. If mcu≤1000 the passive floor absorbs SJ up to a constant. In the remaining case δ<c/1000.

Use the two equal site superpositions of CD2444B. In the two-flavor coefficient matrix of v the determinant modulus is z=cu, since each pair of branch orbitals spans area √u. As in [CE2446E](../phase-2446-channel-envelope/LAW.md), rotate within flavors to the matrix with rows h,j and columns p,r
    [ √z              0 ]
    [ √(‖v‖²−2z)     √z ].
The Gram trace and determinant agree, so this is attainable by left and right unitaries. Both branches remain flavor products. The hp,jr components of w₁ are each ≤9√u since
    |√a+β| ≥ √a−c/√a > 0.61
and v=(√a+β)w₁+√a(w₀−w₁). The same estimate holds for hr. For u≤1/1000 these three squared entries sum to less than 1/2, so the jp modulus exceeds 1/√2. Rank one then bounds the hr modulus by 81√2 u. For larger u use 1≤1000u. The hj component vanishes identically. Consequently W≤Ccu and L≤Cδu². The residual transfer has modulus ≤162δu. Thus |K|≥cu/2. Dividing gives at least a constant times min(cu,c²/(mδ)), including δ=0. This completes the uniform comparison.

## DP2448E · PROVED · Noisy tilted bit
For the tilted readout of WT2447F with independent flip probability e≤1/2, S=1. The two bit effects maximize c and minimize δ simultaneously since any other ray mixes their eigenvalues toward balance in their common basis. Thus use
    c=(1−2e)ε√(1−ε²),    δ=e(1−e).
Perfect readout gives the linear cu term. For fixed positive e the leakage contribution c²/(mδ) is at most a constant times the passive floor. At e=1/2 the entire gain vanishes.

## DP2448F · PROVED · Two distinct error thresholds
Take the CE2446F benchmark u=1, s=1/8, b=N^(−1/4), M=N, ε=N^(−1/12)/2. Let e=e₀N^(−γ), 0<e₀<1/2 and γ≥0. Then c≍N^(−1/12), δ≍N^(−γ). The balancing dimension solves d_*^(3/2)≍N^(1/2)F(d_*). For the passive and quadratic terms separately its powers are 1/4 and 2/9. For the minimum of linear and leakage terms the power is min(5/18,1/6+γ/2), by solving both scalar crossings and taking the earlier one. The maximum takes the later crossing by monotonicity. The U exponent 1/14 exceeds 5/72, so squared orbit risk has decay exponent
    max(1/16,min(5/72,1/24+γ/8)).
A strict exponent improvement needs γ>1/6. Full tilted order needs γ≥2/9. These are asymptotic thresholds under known noise and preassigned electronics. They do not price learning the channel.

## DP2448G · NUMERICAL · Controls
[Exact grid](checks/control.py) checks bit extremality, the attenuation comparison and both crossing powers. No device data.
