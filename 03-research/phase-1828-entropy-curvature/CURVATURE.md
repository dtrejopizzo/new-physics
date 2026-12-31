# An exact local budget for one classical record

## Record check

[Design](DESIGN.md), [screen](bibliography/), [401](../phase-401-tagged-recovery/FINAL-MEMO.md), [404](../phase-404-entropy-sharing/FINAL-MEMO.md), [1765](../phase-1765-quantum-frame/FINAL-MEMO.md), [1766](../phase-1766-modular-stability/FINAL-MEMO.md), [071](../phase-071-recovery-risk/FINAL-MEMO.md). Change from one finite displacement to multiple common infinitesimal directions without tags. Priority OPEN.

## EC1828A · PROVED · Resolvent curvature

Let N⊂M be a unital von Neumann inclusion, s a faithful normal state and ℓ a centered Hermitian normal functional with −s≤ℓ≤s. Use restrictions on either algebra A. Set r=s+uℓ, |u|<1. With natural logs write K_A(ℓ)=lim 2D_A(r||s)/u² at zero. In the standard cyclic representation let Ω represent s, Δ the modular operator, and ξ=HΩ with H the self-adjoint commutant contraction representing ℓ as in 1766 B. Write μ for the spectral measure of Δ on ξ. Then

    K_A = ∫ log λ/(λ−1) dμ(λ),
    K_A/(1+|u|) ≤ 2D_A(r||s)/u² ≤ K_A/(1−|u|).

Use the continuous value at one. To prove this, in TAG1 substitute x=(1+uy)/(1+t). Subtract 1/(1+t) from the optimized value. The result is u²/(1+t)² times the supremum over bounded y of

    2 Re ℓ(y) − s(yy*) − t r(y*y).

The quadratic cost lies between 1±|u| times its cost at zero. Scaling y gives the reciprocal comparison of suprema. The zero supremum (meaning u=0) is ⟨ξ,(Δ+t)⁻¹ξ⟩ by completing the square on the Tomita form core AΩ. TAG2 integrates the subtracted values. The entropy is finite since r≤2s. Thus the sandwich holds with coefficient ∫ f(λ)dμ, f(λ)=2∫₀^∞ dt/[(1+t)²(λ+t)], by Tonelli.

Since S*ξ=ξ for the closed Tomita operator S, JΔ^(-1/2)ξ=ξ and JΔJ=Δ⁻¹. In particular ∫λ⁻¹ dμ=||ξ||² and ∫g(λ)dμ=∫g(1/λ)λ⁻¹dμ for positive functions. There is no atom at zero. Averaging f with its reflected kernel and substituting t↦1/t yields ∫₀^∞ dt/[(1+t)(λ+t)]=log λ/(λ−1) by partial fractions. This is bounded by (1+λ⁻¹)/2 by convexity of the reciprocal averaged along the interval from 1 to λ. Hence K_A≤1, and every spectral integral used is finite, including for type III.

## EC1828B · PROVED · Three nonnegative terms

For a finite list ℓ_i satisfying A, let K_M,K_N now denote sums over i. Let C_i in N be the self-adjoint symmetric logarithmic derivative satisfying ℓ_i(Y)=s(C_i Y+Y C_i)/2 on N. Existence as contractions follows from the scalar argument in 1765 A applied to the equiprobable preparations s±ℓ_i with target ±1. Faithfulness gives uniqueness and s(C_i)=0. Let W=Σ Var_s C_i. This is the trace of the real preparation Gram matrix of the score operators. Let F be the supremal classical Fisher trace at the origin for the model s+Σθ_iℓ_i on the open unit ℓ¹ ball, one N measurement shared across directions. Then

    K_M − F = (K_M − K_N) + Σ_i ∫ [log λ/(λ−1) − 2/(1+λ)] dμ_N,i
              + min_E Σ_i [s((C_i−X_i)²) + s(Y_i−X_i²)].

Here E is a POVM on the report cube [−1,1]^d and X_i,Y_i its first and second coordinate moments. No unbiasedness constraint is imposed.

First, entropy monotonicity or TAG1 inclusion gives K_M≥K_N. By 1766 B, C_i Ω=2(1+Δ)⁻¹ξ_i. Pairing with ξ_i gives ℓ_i(C_i)=s(C_i²), hence W is the integral sum of 2/(1+λ). Strict convexity of the reciprocal gives the middle nonnegative difference by Jensen, with equality precisely at λ=1. Thus the middle term vanishes iff each C_i is fixed by the modular group of s on N, by spectral support, modular implementation and separation of Ω. The resolvent multiplier has no kernel.

Finally the classical derivative densities relative to the null record are bounded by one by order. Their squared norms sum to the maximum over reports of twice the signed first moments minus the null second moments, by pointwise completion. Push the reports to the cube. Compactness of unital positive maps from continuous cube functions to N in pointwise ultraweak topology and normality give attainment as in 1765 A. Completing squares yields the last term W−F. Faithfulness and dilation as in 1765 A show it vanishes exactly for mutually commuting C_i. This part is an exact shared estimation deficit even for a single nontracial factor. The preparation observables here are model scores, not arbitrary position or time operators.

## EC1828C · PROVED · Common recovery and exact equality

Write δ_i=K_M(ℓ_i)−K_N(ℓ_i). The same normal unital completely positive recovery adjoint R:M→N from RR1 fixes s in the sense s_N R=s and satisfies

    ||ℓ_i−ℓ_i|_N R||/2 ≤ √(δ_i/2).

Indeed divide RR1 for s+uℓ_i by |u| and take the limit using A. R is independent of u and i. By linearity the half-distance on the entire model is at most Σ |θ_i|√(δ_i/2). Conversely exact common recovery of the affine family gives entropy equality by data processing both ways. Thus zero total loss is equivalent to exact recovery together with modular invariance and joint commutation of the restricted scores. The recovery theorem used here is prior work, see [sources](../phase-071-recovery-risk/bibliography/).

## EC1828D · PROVED · Independent controls

Each term can be the only nonzero one. For a fair classical bit with score ±1 restricted to scalars, K_M=1 and K_N=W=F=0. With identity inclusion on a tracial qubit and X,Y Pauli scores, K_M=K_N=W=2 while F=1. Indeed normalized effects have equatorial Bloch radius at most one and measuring X suffices. With identity inclusion, s=diag(2/3,1/3) and ℓ represented by the matrix X/3, s±ℓ are positive by the determinant test. The single score is 2X/3. It fails modular invariance since it couples unequal weights, whereas its spectral measurement attains W. These examples disprove identifying quantum recoverability alone with lossless simultaneous access. Tensoring each experiment with an unchanged faithful type III spectator preserves every value by adjoining and discarding that spectator.

OPEN. Determine sharp quantitative stability of this equality criterion for a shared classical recovery channel with a bounded record. The theorem concerns dominated local models. General unbounded preparation costs, hybrid records and the Pillar I priority audit remain separate.
