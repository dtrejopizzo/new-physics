# A simultaneous bound for growing spectral covers
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ME1864M](CUTS.md), [MD1863A](../phase-1863-modular-defect/DEFECT.md). Reopen 1864-13 by summing all occupied bands in one test before taking any limit. Work in finite matrices at the same M=5, L=1, T=6. No convergence of model sequences is assumed.

## ME1864N · PROVED · Defect versus multiplier norm
Let P be the faithful common density block. In an eigenbasis use entry frequency λ=log p_i−log p_j and write A for the algebra automorphism α_{i/2} with symbol exp(−λ/2). Define Schur multipliers

    J: sech(λ/2),     U: 1+tanh(λ/2),     V: 1−tanh(λ/2).

By [ME1864D](FILTER.md), J is a probability average of real modular automorphisms. Thus μ=ν∘J is a state. Set K=||U|| as a map for operator norm. It is at least one by testing the identity. The following relations hold entrywise:

    AU=J,    UA=J,    J A=V,    U(x)*=V(x*),    U+V=2 id.

Put e=√(12/5−C) and suppose e≤1/100. By MD1863A applied to U(x),

    |H(U(x))−μ(x)| ≤ 68 e K ||x||,
    |G(U(x))−ψ(J(x))| ≤ 68 e K ||x||.

For Hermitian x the real part of the first tested functional is H(x), since H is Hermitian. Hence ||H−μ||≤68 e K by the norm formula for Hermitian functionals. This replacement uses an operator norm on the entire algebra, without any assumption of domination of w by ν.

Take X=U(S)=S+Z, with Z skew-adjoint. A key point is that A is multiplicative even though it need not preserve adjoints. Therefore

    Re μ(X²) = Re ν(U(A(X²))) = Re ν(U(J(S)²)) = ν(J(S)²) ≥ 0.

Since S²=I and SZ+ZS is skew-adjoint, μ(Z*Z)≤1. Thus |μ(SZ)| and |μ(ZS)| are at most one by Schwarz, and their real parts are opposite. With G(x)=−[15H(xS)+6H(Sx)]/7, substituting μ for H in this expression at X gives a real part at most −3+9/7=−12/7. The substitution costs at most 3·68 e K². On the other hand |ψ(J(S))|≤1 since ψ is the difference of positive functionals of combined mass one. Consequently

    5/7 ≤ 68 e K + 204 e K² ≤ 272 e K²,
    12/5−C ≥ (5/1904)² K^(−4).

The last bound holds also for e>1/100 because K≥1. In particular this is a one-model bound. It avoids interchanging the regular limit with large spectral widths.

## ME1864O · PROVED · Occupied log bins
Let m be the number of occupied half-open unit intervals [k,k+1) of log P, for integer k after any common shift. Then

    K ≤ 12 + 2 ceil(log₂ m).

Order the occupied blocks and denote by D the map retaining only strictly lower block entries. Recursively bisect the ordered list into consecutive halves, rounding their sizes to integers. At one depth, all rectangles with rows in the later child and columns in the earlier child have mutually orthogonal row spaces and mutually orthogonal column spaces. Retaining these rectangles is contractive by the direct sum norm. Every strictly lower pair occurs once, so ||D||≤ceil(log₂ m).

Compare U to 2D. On any fixed block diagonal of ordered offset k the compressed pairs again have disjoint rows and columns. For offsets 0 and ±1 use U=J A⁻¹, and the symbol for A⁻¹ splits into a scalar exp((c_i−c_j)/2) times two diagonal factors of norms at most exp(1/4), where c_i,c_j are bin centers. For c_i≤c_j this bounds U by exp(1/2). For c_i>c_j apply the same estimate to V and use U=2 id−V. More directly for U−2D the cost is at most exp(1/2) on **every** such rectangle, using V on the lower ones.

For |k|≥2 the same factorization for U−2D costs at most exp((1−|k|)/2), because the center difference is at least |k| in absolute value. Hence

    ||U−2D|| ≤ 3 exp(1/2) + 2/(exp(1/2)−1) < 12.

This estimate ignores all empty spectral gaps. It applies in any multiplicity. The bin count can be minimized over common shifts because U only depends on differences.

## ME1864P · PROVED · Required growth
Combining N and O gives the explicit necessary condition for loss within ε>0 of the harmonic endpoint,

    12+2 ceil(log₂ m) ≥ √(5/1904) ε^(−1/4).

Equivalently m≥2^((√(5/1904) ε^(−1/4)−14)/2). Constants are conservative. In particular for any proposed sequence with ε tending to zero, subexponential growth in the sense log m=o(ε^(−1/4)) is impossible. Covering by m₀ intervals of length D instead gives m≤m₀(ceil(D)+1). The estimates do not require gaps between intervals, a common eigenvalue lower bound, or an upper bound on the number of eigenvalues inside one bin.

This does not exclude sufficiently fast growth. The bound concerns a faithful finite matrix realization, not a continuous type III spectrum. Large bin count can also be induced by an irrelevant spectator and is necessary only. The displacement criterion in the design remains open for arbitrary approaching families.

## ME1864Q · PROVED · Trimming bands of small score mass
Choose any nonempty finite set of m unit bins with spectral projection p and write q=1−p. Put τ=w(q), w=W/(7/2) as in [ME1864G](WEIGHTS.md) and K₀=12+2 ceil(log₂ m). The following bound is independent of the number and spacing of discarded bins:

    5/7 ≤ 272 e K₀² + 90 K₀ √τ.

Here is a proof for e≤1/100, the other case being automatic. All multipliers preserve pBp and have the same shift relations there. Use R=pSp, X=U(R) and Z=X−R. The norm comparison of N now holds on pBp with K₀. Although R is no longer a symmetry, μ(Z*Z)≤μ(R²) by the same square argument. Thus replacing H by μ and S by R in the expression for G(X) gives a real part at most −(12/7)μ(R²). Only products of R and X enter this replacement of H by μ.

To bound the preceding replacement of S by R put Δ=S−R=qS+pSq. Then Δ²≤2(SqS+q) by the two-term vector inequality. Since SWS≤(9/5)W by positivity of Y and SYS, W(Δ²)≤(28/5)W(q). For any contraction b, both |H(bΔ)| and |H(Δb)| are bounded by √(W(1)W(Δ²))≤9√τ by Schwarz on the two summands. Hence H(R²)≥1−18√τ by writing S²−R²=ΔS+RΔ. It follows that

    μ(R²) ≥ 1−18√τ−68 e K₀,
    (12/7) μ(R²) ≤ 1+68 e K₀+204 e K₀²+27 K₀√τ.

Retaining K₀≥12 instead gives 204+(68+12·68/7)/12<272 and 27+216/7<90, proving the claim.

Consequently even if infinitely many extra scales are contemplated along a sequence of finite models, any selected covers with bounded m and τ tending to zero preclude saturation. More generally if e K₀² tends to zero, liminf K₀² τ is at least (5/630)². This is a weight on the common score space, not the eigenvalue mass of P. In fact W is comparable in order to the total bottom score density: ω₁+ω₂=18Y+2SYS when Y₁=Y₂. Without exact contact the same identity has trace-norm error at most 24e by PG1862A before multiplication by D_j. Thus the selected bins can be tested through individual scores with explicit slack.
