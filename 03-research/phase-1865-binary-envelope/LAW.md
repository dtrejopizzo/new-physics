# Exact two-edge envelope at arbitrary budgets
## Record check
[Design](DESIGN.md), [screen](bibliography/), [allocation](../phase-1856-star-allocation/ALLOCATION.md), [budget bound](../phase-1857-fixed-budget/BUDGET.md), [graph](../phase-1863-modular-defect/DEFECT.md), [chain and pricing](../phase-1864-modular-escape/ENDPOINT.md). Reopen 1864-27 and 1857-2 for variable budgets and 1863-2 for a spectral comparison uniform in the coefficient ratio.

## BE1865A · PROVED · Statement
For faithful normal two-edge stars of SA1856A with unrestricted squared reports, fix the sum T of separate local Fisher gains, the bottom score mass M and its optimal two-class discrimination error L. Here C=T−F is the loss from one shared classical record. For every M>0, T>M and 0≤L≤M/2,

    sup C = T h/(T+h),       h=2√(L(M−L)).

The supremum is over the indicated model class and already holds over finite matrices. It is not a formula for each individual star. The zero model has T=M=L=C=0. No other finite budgets are possible since the two score coordinates are related by an injective relative modular square root (MD1863A), and guessing the larger mass costs at most M/2.

FB1857A gives the upper bound. If L=0, disjoint bottom supports give C=0 by SA1856C. For example use two orthogonal common coordinates, an occupied bottom column on each edge with squared norm M/2 and common-to-bottom density ratio (T−M)/M. If L>0 and T≥2(M−L), FB1857B gives sharpness, including the equality threshold by a limit. Above the threshold there is actual scalar attainment. The remainder proves sharpness below that threshold.

## BE1865B · PROVED · Variable chain
Let m=M−L, r=√(L/m), k=T/(T+h), z=k(1+r), a=(1+r)/2, c=(1−r)/2 and d=z−a. Under M<T<2m and L>0 we have 0<r<1 and

    c²/a < d < c.

Indeed z increases from (1+r²)/(1+r) to 1. Put p=ad, q=c² and ρ=(q−d²)/(r d/a). This ratio is positive and strictly below one since r=a²−c² and (d+a)(d−c²/a)>0.

Use the Hermitian chain H and swap symmetry S of ME1864Z with this ρ replacing 2/5. The entire construction of H (trace one), the triangular correction E_H and its vanishing trace norm requires only 0<ρ<1. Set

    Y=m(pH+qSHS)/(p+q),    B_±=aI±cS,
    A_±=B_±√Y,             Z_±=z√Y.

On an adjacent matched pair H is proportional to diag(1,−ρ). The entries of Y are in ratio (q−pρ)/(p−qρ)=d/a, by the formula for ρ. The first is positive since p>q. Thus Y>0 and Tr Y=m. On the two sign sectors B_± have eigenvalues 1 and r in opposite order. The classifier density difference is 2ac(SY+YS), strictly positive on the plus sector and negative on the minus sector. The correct and incorrect masses are m and r²m=L. The common dual covariance has trace z²m.

With W_±=Z_±−A_± the products are

    R_±=W_± A_±* = pY−qSYS ± c(dYS−aSY)
                     = m(p−q)H ± c(dYS−aSY).

The upper off-diagonal level coefficient vanishes since dY_source=aY_target. The second term is strictly lower in level order. Thus adding E=m(p−q)E_H on each edge leaves lower triangular products with nonnegative diagonal and total trace tending to

    b=2m(p−q).

More explicitly b=m[z(1+r)−(1+r²)]=k(M+h)−M=(1−k)(T−M). The identity uses k h=(1−k)T.

As in ME1864AA, append factors with product E and squared Hilbert–Schmidt norms ||E||₁. If the appended score covariance is C₀, set D₀=Σ B_j⁻¹ C₀ B_j⁻¹. Append the root of B_j D₀ B_j−C₀ with zero difference W on edge j. Complete the two dual covariances to equality by adding the opposite appended covariance of this last step with zero score. Tr D₀≤2||E||₁/r² tends to zero for fixed budgets, and all added dual traces vanish by the same bound and the factor norm estimate. Scale columns by √(m/Tr(Y+D₀)). This restores the exact masses without changing triangularity. Pad idle rows as in AA.

Choose diagonal common densities as in AA so the sum of trace norms of the two scaled similarities tends to b. By ME1864Y choose bottom densities with U=T−M exactly and V tending to b²/U (divide the unit-cost bottom densities by U). Thus

    limsup F ≤ z²m + U − 2b + b²/U
              = k²(M+h)+k²U = kT.

This proves A. Every approximation uses faithful states. The estimates are not uniform as the budgets approach the boundary.

## BE1865C · PROVED · No attainment below the scalar threshold
Continue with the strict inequalities in B. Suppose a model attains the envelope. Take the Helstrom symmetry S and allocation E_j=B_j/(1+r). The trial k times the ideal score has cost exactly the bound because E_j has the two classifier weights. All first variations must vanish. As in MD1863A the opposite allocation variations give a common positive functional Y=B_j⁻¹ ω_j B_j⁻¹. The score variation gives

    Δ_j a_j = (k E_j⁻¹−I)a_j/(1−k),

where a_j is the bottom score vector. Indeed vanishing of the graph form against the entire form core gives the operator domain by the adjoint definition. Use the density notation of MD1863B. The two residual functionals R_j=(kE_j⁻¹−I)ω_j are exactly the algebraic expressions in B, with H now defined from Y. For entire x the relative graph shift identity gives R_j(x)=(1−k)ν_j(α_{i/2} x), where ν_j is the common-column vector functional. Therefore H=(R₊+R₋)/b is a Hermitian functional and equals the invariant state (ν₊+ν₋)/U by the imaginary periodicity argument of MD1863B. Put ψ=(ν₊−ν₋)/U. Then −H≤ψ≤H and

    ψ(α_{i/2} x)=−(u SH+v HS)(x),
    u=c(ap−dq)/(p²−q²),    v=c(aq−dp)/(p²−q²).

These formulas follow by substituting the inverse Y in B. Both coefficients are positive and u+v=c(a−d)/(p−q)>1 since (a+c)(c−d)>0.

Write μ for the probability spectral measure of H(S α_t(S)) with the exp(itλ) convention and μ' for its reflection. The function ψ(α_t(S)) has a finite complex Fourier measure θ=g μ with ∫|g|² dμ≤1. Indeed positive functionals (H±ψ)/2 dominated by H define positive forms on the H-GNS vectors xΩ by evaluation on x*y. They sum to the identity form and give bounded operators with difference of norm at most one. Hence ψ(x) is a matrix coefficient against a vector of norm at most one. Projecting to the cyclic spectral subspace of SΩ gives the asserted density by the spectral theorem. Hermiticity makes θ equal to its conjugate reflection.

Apply the shifted identity to the Gaussian averages of α_t(S) at any fixed positive width. Fourier uniqueness after cancellation of the Gaussian on compact sets gives the local measure identities

    exp(−λ/2) θ = −u μ'−v μ,    exp(λ/2) θ = −u μ−v μ'.

In particular μ' is absolutely continuous with respect to μ since u>0. Multiplying the two density identities and writing j=dμ'/dμ gives

    |g|²=(uj+v)(u+vj)=(u+v)² j+uv(j−1)².

Integration contradicts the norm bound since ∫j dμ=1. This covers arbitrary faithful normal stars including type III, even where the earlier geometric-mean estimate alone would be too weak.

## BE1865D · PROVED · Threshold for type I
At T=2m>M, d=c and k E_j⁻¹−I vanishes on the correctly classified sector for edge j. In type I write the score equation of C in the eigenbases of the faithful trace-class bottom blocks. For each bottom eigenvector of mass λ>0 the corresponding column x of A_j satisfies

    P x = λ (k E_j⁻¹−I)x/(1−k).

Thus P maps the closure of the column span into the opposite classifier sector, since P is bounded. The common Y gives ω_j=B_j Y B_j. As in C, positivity of H implies Y=m(pH+qSHS)/(p+q) with p,q>0. Hence the support of Y is S-invariant, being the join of the supports of H and SHS. Both column spans therefore have identical closure, that support, because B_j acts invertibly within it. P maps this nonzero space into two orthogonal sectors simultaneously, contradicting injectivity. This excludes exact threshold attainment in type I. General non-type-I attainment at the threshold is left open here. The supremum formula does not require this last distinction.

## BE1865E · PROVED · Threshold on arbitrary faithful normal inputs
We now remove the type I restriction in D. Use the standard Haagerup L² representation and measurable product conventions of [953](../phase-953-general-modular-recovery/FINAL-MEMO.md). Write P,Q for the faithful common and a selected bottom density in the core. Write A for a score vector, B for its image by the closed relative Tomita map and C for Δ A, which exists under the stationarity equation of C above. Then in measurable products

    P^(1/2) A = B* Q^(1/2),    C Q^(1/2) = P^(1/2) B*,    P A = C Q.

The first identity holds on A=x Q^(1/2), B=x* P^(1/2), then by graph approximation and L² times L² continuity into L¹. For the second, the antilinear adjoint relation against y Q^(1/2) gives

    ⟨y* P^(1/2), B⟩ = ⟨C, y Q^(1/2)⟩.

By cyclic L¹ pairing this is B P^(1/2)=Q^(1/2) C* after testing all y in the input algebra. Take adjoints and use associativity of closed products in the core to get the third identity. In particular no unbounded inverse is multiplied onto either side.

Let e_j be the correctly classified projection of edge j, so e₁+e₂=I. At the threshold e_j C_j=0. Hence (e_j P) A_j=0 in the measurable algebra. Recall the right annihilation implication: if a measurable product X A is zero, then X annihilates the left support of A. Indeed multiply on the right by bounded truncated polar inverses of A to obtain X times the spectral projections of |A*| on [1/n,n] equal to zero. For each such projection the natural composition has dense domain and its closure is zero, so the range lies in the closed kernel of X. Take the increasing join. This argument applies to X the closed measurable product e_j P.

The left supports of the two A_j are the supports of their vector functionals, equal to the common nonzero projection p₀ from D. Thus (e_j P)p₀=0 for both j. Distributivity gives P p₀=0, contradicting faithfulness. This completes threshold nonattainment without a trace on the input algebra.

## Verdict
For 0<L≤M/2 and T>M the sharp loss is a maximum precisely when T>2(M−L). At equality or below it is a strict supremum. For L=0 it is always zero. This is a statement about the two-edge star class. It does not imply that the unrestricted optimal measurement within a fixed model fails to exist. It gives no universal bound on the modular displacement of approaching sequences.

## BE1865F · NUMERICAL · Regression
[Code](checks/budgets.py) and [output](experiments/budgets.txt) check 81 rational interior budgets, nine thresholds and the benchmark. No inference beyond the analytic proof.
