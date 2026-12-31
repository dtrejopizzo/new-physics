# CLOSED · A lattice prefactor and a total-deficit threshold

## Record check

[Exact shells](../phase-185-contrast-shells/FINAL-MEMO.md), [operational model](../phase-184-error-cosets/FINAL-MEMO.md), [literature](bibliography/). Route 185-1 reopens for growing load. Priority OPEN.

## CSL1 · PROVED · Fixed contrast

Write t_n=1−ε_opt for the complement of the worst reference-assisted error at full load in CSH2. This quantity is not a fraction of logical qubits recovered. Fix sector dimension N≥2, a=2N−2 and common contrast floor 1/2≤c<1. Define

    Z(λ)=exp(λ)+a+exp(−λ),   (log Z)'(λ)=c,
    σ²=(log Z)''(λ),   H=log Z(λ)−λc,   r=exp(−λ).

Use natural logs. The unique λ>0 exists since the derivative increases from zero to one with strictly positive variance under the tilted weights proportional to (exp(−λ),a,exp(λ)) on (−1,0,1). H is the strictly positive entropy of the tilted distribution with the zero outcome split into a equal symbols, hence H<log(2N) by strict nonuniformity (or integrate the variance).

The sharp asymptotic, including the integer lattice, is

    t_n = √(2πnσ²) exp(−nH)
          × [ ((1−r)²/r) max_{δ in nc+ℤ, δ>0} δ exp(−λδ) + o(1) ].

In particular the bracket stays bounded above and away from zero by considering δ in [1,2]. There need not be a single limiting prefactor independent of the fractional part.

**Coefficient estimate.** Let S_n sum n independent tilted outcomes. For positive j, CSH1 gives A_j=exp(nH−λ(j−nc)) Pr(S_n=j). Uniformly in j the probability is O(n^(−1/2)), and for bounded |j−nc| it is (1+o(1))/√(2πnσ²). Indeed Fourier inversion follows by integrating each integer exponential over [−π,π]. The centered characteristic function is 1−σ²u²/2+O(|u|³) by finite support. Its modulus is bounded by exp(−σ²u²/4) in a neighborhood of zero and by some ρ<1 on the remaining compact interval because the support includes adjacent integers. Rescale u=v/√n in the neighborhood. Dominated convergence with this Gaussian majorant gives the stated local estimate since the extra phase tends uniformly to one for bounded offsets and fixed v. The same absolute integral bound gives the uniform estimate.

**Hinge optimization.** For an integer threshold l<nc let δ=nc−l. The CSH2 denominator equals

    exp(nH+λδ) Σ_{k≥1} k r^k Pr(S_n=l+k).

For bounded δ the local estimate and summable majorant after scaling by √n replace the sum by (r/(1−r)²+o(1))/√(2πnσ²), uniformly. To exclude escaping maximizers, take any fixed large B and a threshold with δ₀ in [B,B+1). For δ≥δ₀ each term at j>nc−δ₀ has (j−nc+δ)/δ ≥ 1/(B+2) when j≤nc, and at least one otherwise (the smallest allowed j is l₀+1). In particular the single term j=l₀+1 bounds the normalized hinge ratio above by O((B+2)exp(−λ(B−1))) after dividing by √n exp(−nH), in the limit superior for fixed B. The constant is independent of B by the local limit. Taking B large excludes this tail, and the explicit maximum has the same vanishing tail. Normalization contributes only 2/(2N)^n. This proves the formula.

## CSL2 · PROVED · Improving contrast

Allow c_n to vary and write D_n=n(1−c_n). For n≥2,

    max(0,1−D_n) ≤ t_n ≤ max(0,1−D_n)+1/(a n).

The score n class is unique, so mean deficit at most D_n forces mass at least 1−D_n there. There are a n classes of score n−1. For D_n≤1 place mass 1−D_n at the top and the rest uniformly one level down. Otherwise use the second level alone. CSH1 makes these constructions feasible. In fact t_n=1−D_n whenever D_n≤a n/(1+a n).

Thus liminf t_n>0 exactly when limsup D_n<1. Vanishing error requires and suffices that D_n→0. At fixed D_n=k+θ with nonnegative integer k and 0≤θ<1, a finer law is

    t_n ~ (1−θ) k! / (a n)^k.

For fixed j the score n−j has multiplicity B_j equal to the coefficient of x^j in (1+a x+x²)^n once n>j. It is asymptotic to (a n)^j/j! because using any quadratic term lowers the degree in n. The hinge at l=n−k−1 yields t_n≥(1−θ)/Σ_{j=0}^k (k+1−j)B_j. Distributing masses 1−θ and θ uniformly on deficit levels k and k+1 gives a matching asymptotic upper bound. In particular D_n=1 yields order 1/n rather than a finite plateau.

## Scope

The stable sign costs one parity degree of freedom. The exponential behavior concerns increasing target dimension at fixed marginal quality against arbitrary correlated channels. It gives no converse for a fixed logical qubit encoded with increasing redundancy. Next determine whether the marginal constraints alone admit reliable reduced-load quantum storage.
