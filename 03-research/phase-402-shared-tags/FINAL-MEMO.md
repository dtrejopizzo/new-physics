# CLOSED · Three scales decide compatibility of the entire tagged family

## Record check

[401-1](../phase-401-tagged-recovery/FINAL-MEMO.md) reopens for late disclosure. [Search](bibliography/). Priority OPEN. Use TAG3 with faithful normal r≤K s on any unital von Neumann algebra A. The scale t>0 is used at preparation but announced only after one classical record is fixed. The state entering the apparatus thus depends on t. The three-scale strengthening was derived after the countable-family design.

## SHT1 · PROVED · Exact penalty and zero criterion

On the two-level extension write A₀ and A₁ for the unnormalized diagonal functionals s on the first port and r on the second, respectively. The equal-sign average is ω_t=(A₀+t A₁)/(1+t). Let ℓ_t be half the difference of the two tagged states, a signed functional. For a bounded self-adjoint report H the sign risk is

    1−2ℓ_t(H)+ω_t(H²).

A minimizer H_t exists. Spectral clipping allows restriction to the self-adjoint unit ball. The quadratic term is ultraweakly lower semicontinuous as the supremum over bounded Y of 2 Re ω_t(Y*H)−ω_t(Y*Y) (take Y=H). Compactness and faithfulness give existence and strict convexity gives uniqueness. Since the optimum is global among bounded reports, variations give ω_t(H_t Y+Y H_t)=2ℓ_t(Y) first for self-adjoint then all Y. TAG1's square completion gives

    H_t=2 sqrt(t/K) L_t,    L_t=[[0,x_t],[x_t*,0]],

where x_t attains the unregularized resolvent objective. In particular (A₀+t A₁)(L_t Y+Y L_t)=F(Y) with F independent of t (the sum of r on the two off-diagonal entries).

For finitely many scales with positive probabilities p_i let a parent POVM on the report cube have dilation V into a representation with commuting coordinate contractions D_i. Equivalently construct the dilation by completing simple vector-valued functions with inner product given by integrating against the POVM, embedding constant functions, and multiplying by coordinates. Conditional randomized decoders can be coupled by a product given the record. The excess over individually optimal weighted risk is exactly

    Σ p_i ||(D_i V−V H_i) ξ_i||²,

where ξ_i represents ω_i in standard form and H_i denotes H at scale i. Expand the squares and apply stationarity to the compressed coordinates. Minimizing this expression gives the shared penalty P_A. A minimum exists by [CE1](../phase-070-compact-estimation/FINAL-MEMO.md) compactness on the report cube. Each squared difference operator compressed to the original space belongs to the tagged algebra by the POVM moment formula. Faithfulness therefore upgrades zero excess to D_i V=V H_i for every i. The H_i then commute. Conversely commuting H_i have a joint spectral measure giving zero penalty.

## SHT2 · PROVED · Three scales suffice

Suppose the L_i for any three distinct positive scales commute. Restrict the stationarity equations to the abelian von Neumann algebra they generate. With respect to the faithful A₀+A₁ let u be the density of A₁, 0≤u≤1. This is the ordinary bounded Radon–Nikodym derivative on an abelian algebra. Write B_t=1−u+t u, invertible with inverse bounded by 1/min(1,t). On this algebra the three equations give the same density 2 B_i L_i for F. Thus B_i L_i=C independent of i.

For any positive t set L=C B_t⁻¹. To test the full stationarity equation substitute Y=B_t Z B_t for arbitrary bounded Z in the tagged algebra. The resulting identity is

    (A₀+t A₁)(C Z B_t+B_t Z C)=F(B_t Z B_t).

Both sides are polynomials of degree at most two in t. They agree at the three given scales, hence everywhere. Invertibility gives every test Y. Uniqueness identifies L=L_t, so the entire family commutes and one abelian spectral record works at every scale. For example record the three generators and use their measurable functional calculus. For a specified record optimal at the three scales, the dilation intertwining from SHT1 also implements their bounded measurable functions by spectral calculus.

## SHT3 · PROVED · Equivalent centralizer condition

The family commutes exactly when there exists 0≤g≤K in A with

    r(y)=s(yg)=s(gy) for all y in A.

Indeed TAG1 form completion gives x_t ξ_r=(Δ_{s,r}+t)⁻¹ ξ_r, hence t x_t ξ_r tends in norm to ξ_r as t tends to infinity by bounded spectral convergence. The same holds with ξ_r replaced by any commutant translate, a dense subspace. Commutation of the lower diagonal blocks of the products gives x_v* x_t=x_t* x_v for each fixed v. Taking matrix elements on that dense subspace and multiplying by t gives x_v*=x_v. This passage uses no uniform operator bound for t x_t. The x_v now commute with each other.

On their abelian algebra let g be the density of r with respect to s, bounded by K. The upper-right test entry y in SHT1 gives

    s(y x_t*)+t r(x_t* y)=r(y).

For y in the abelian algebra it follows that x_t=g/(1+t g). This converges in operator norm to g at zero. Passing to the limit for arbitrary y gives r(y)=s(yg), and adjoints give the other equality. Conversely such a g centralizes s, as do its bounded rational functions by polynomial approximation. Substitution gives the same solution and its adjoint equation. All L_t then commute. In matrices this says exactly that the two faithful densities commute, by writing r=g s in density notation. The argument also applies without a trace or spectral gap.

## SHT4 · PROVED · Quantitative witness and restriction accounting

For two scales denote the individual excesses by ε_i. For a unit vector v=C_i' ξ_i with C_i' in the commutant the residual norm on v is at most ||C_i'|| sqrt(ε_i) since its squared operator belongs to the algebra. Use the same v for both scales. Such vectors before normalization are dense: both states dominate a positive multiple of ω_1 at scale one, since their diagonal coefficients are positive. The map Yξ_i to Yξ_1 is therefore bounded on a dense set and intertwines the algebra, so every commutant translate of ξ_1 qualifies. Comparing the inner products of V H_i v with those of D_i Vv, which are real for the commuting pair, gives

    P_A ≥ |⟨v,[H_i,H_j]v⟩|² / [4 (||C_i'||²/p_i + ||C_j'||²/p_j)].

This uses the triangle inequality, contraction and weighted Cauchy. A nonzero commutator has a nonzero diagonal matrix element on this dense set by polarization. Thus if the centralizer condition fails, every triple contains a pair with a strictly positive witness.

In the [check](checks/shared.py) take s=diag(3,1)/4 and r with diagonal 1/2 and off-diagonal 1/4. K=4 works since 4s≥I≥r. Solve s x_t+t x_t r=r in matrix notation. At scales 1 and 4 the upper block commutator entry is −6/455. Both ω_i have minimum eigenvalue at least 1/20. Hence the residual operator norms are at most sqrt(20 ε_i) by the trace bound. Taking the operator norm of the compressed product difference and its reverse bounds the commutator norm by twice the sum of those residual norms. For equal weights the penalty is therefore at least (6/455)²/320 by Cauchy, as in the [receipt](experiments/shared.txt).

For N inside M let B_A be the weighted separately optimized risk. The shared restriction loss is exactly

    (B_N−B_M) + P_N−P_M ≥ 0.

Only the first term is the TAG3 grid difference when weighted accordingly. The penalty difference can be negative: restrict the example to scalars. It can be positive even from commuting densities: on two qubits take diagonal classical flags with weights (.75,.25) for s and (.25,.75) for r. Conditional on the flag use the same faithful qubit densities (I+X/2)/2 and (I+Z/2)/2 respectively for both hypotheses. The full densities commute blockwise and r≤3s. Forgetting the flag leaves mixtures whose Pauli coefficient vectors are nonparallel. Thus for any positive-weight triple the full penalty vanishes and the restricted penalty is positive. The total loss remains nonnegative by inclusion. No universal additive nonnegative sharing correction to the entropy grid follows.

## OPEN

Quantify near-centralizer stability under small three-scale penalty, distinguishing ordinary estimation norm from relative entropy. The general theorem gives exact vanishing and pairwise witnesses, not a dimension-independent stability converse or a hardware implementation.
