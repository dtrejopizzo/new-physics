# Parity averaging before the adaptive receiver

## Record check

[Design](DESIGN.md), routes 249–250, [fractional kernel](SEA-PAIR.md), [IF–IG](EDGE-TRAIN.md), [HH](SWITCHED-COUNTS.md), [causal source](CAUSAL-DRAIN.md), [screen](bibliography/). Reopen IO for signal-bearing rows and entire adaptive records. Constants and clipping selected after analysis. Priority OPEN.

Use n disjoint unit slots of period P≥12 on eight independent sharp lines. Let μ be the record law with the shared field and ν that with independent slots having the same one-slot covariance, at any fixed signal parameter. Use the same strategy in both. Assume every pulled-back event is even separately in every slot, as for II with independent fixed-charge registers, local parity-respecting measurement, classical feedback and no other cross-slot resource. No choice of rows may depend on future observations. The comparison does not delete correlations inside a slot.

## AP1827IP · PROVED · Full-record quadratic divergence

Define

    b = π/(2P)+2/[P(P−1)],    h = 8/(P−1)²,
    t = n [h b²/(2(1−b²)) + h²/(1−2h)].

Then χ²(μ||ν) ≤ exp(t)−1. In particular the exponent scales as n/P⁴. The following proof does not assume separability of the field.

### Finite compression identity

Compress separately in each slot to finitely many one-particle modes. Let Q denote the block diagonal covariance, C the actual covariance, M=[Q(1−Q)]^(1/2), X=M^(−1/2)(C−Q)M^(−1/2). The compressions have no endpoints since a compactly supported function with one-sided spectrum vanishes. Write ρ_A for the gauge-invariant quasifree density with covariance A, σ=ρ_Q. For any two covariances A,B,

    tr(ρ_A σ^(−1/2) ρ_B σ^(−1/2)) = det(I+X_A X_B),

where X_A replaces C by A. Indeed on exterior powers ρ_A=det(1−A) Γ(A/(1−A)) by diagonalization. Multiplicativity and tr Γ(T)=det(I+T) follow from exterior powers and principal minors. With K=((1−Q)/Q)^(1/2), multiply the matrix inside the resulting determinant on the left by 1−A and right by K⁻¹(1−B). Including scalar factors gives the determinant of

    (1−A)K⁻¹(1−B)+AKB = M+(A−Q)M⁻¹(B−Q)

divided by det M. This proves the identity by conjugating the factors.

Twirl the shared state by independent slot parity signs. Its record is unchanged. In the quadratic overlap of two independent twirls the relative signs D are uniform, so the overlap is E det(I+XDXD). This bounds 1+χ² of any finite outcome measurement by the following dual argument.


For real scores a_i let F=Σ a_i E_i. Then

    |tr ρF|² ≤ tr(Y²) tr(σ^(1/2)Fσ^(1/2)F) ≤ tr(Y²) Σ a_i² tr(σ E_i).

The second step uses the arithmetic mean on each eigenvalue pair of σ and F²≤Σ a_i² E_i by the isometry with components √E_i. Optimize over the scores.

### Modular weights and continuum

Before compression the weighted cross kernel between slots k periods apart is as in IO but now the squared Fourier weight per variable is exactly 2 cosh(πs). Thus the four integrals use both signs of height π/2. On each displaced line |x|=1/2 and ∫|j|²=π/2 in IO notation. Consequently each one-rail block has Hilbert-Schmidt norm at most 1/[2(|k|P−1)]. Replacing the Cauchy denominator by its constant term kP leaves a remainder bounded in that norm by 1/[2|k|P(|k|P−1)], by the same four integrals. The constant term has the same rank-one factor at every lag, of norm 1/2 before division by kP. Signs follow the signed lag. These statements concern the bounded extensions obtained by Fourier cutoff as in IO.

The matrix of signed reciprocals 1/k off the diagonal has norm at most π by compression of the Fourier multiplier i(π−x) on (0,2π), up to sign, as integration gives its coefficients. Sum remainder norms over both directions using Σ k⁻²≤2. Direct sum over rails therefore gives ||X||≤b. For H_ij=||X_ij||_HS² the eight rails give row sums ≤h, H_ii=0 and tr X²≤nh.

These bounds persist under arbitrary finite local isometries V into the full spaces. Indeed Q'=V*QV satisfies Q'(1−Q')≥V*Q(1−Q)V by inserting VV*. Square root is operator monotone by the positive integral of t/(t+s) against ds/(π√s), and V*MV≤(V*M²V)^(1/2) by the same compression inequality. Hence V*MV≤M'. The compressed X is the congruence by the block contraction M^(1/2) V (M')^(−1/2). This avoids assuming a uniform lower spectral gap.

### Averaging the determinant

For Z=XDXD, ||Z||≤b² and ||Z||_HS²≤nhb². The log determinant series after its linear term is bounded above by nhb²/[2(1−b²)] by |tr Z^k|≤||Z||_HS²||Z||^(k−2). The linear term is D_signᵀ H D_sign for the vector of signs. Its exponential moment is bounded by that for independent standard real Gaussians: expand in monomials with nonnegative coefficients, odd moments vanish and Gaussian even moments dominate. Absolute integration follows from 2h<1. The Gaussian integral equals det(I−2H)^(−1/2). Its log is ≤nh²/(1−2h) since tr H=0, ||H||≤h and tr H²≤nh². This proves the finite bound.

For a bounded self-adjoint record score the pulled-back observable satisfies the same square inequality by POVM compression. The dual inequality |μ(F)|²≤exp(t) ν(F²) for local even observables passes from finite CAR polynomials by norm density and then to the common bidual by bounded strong-star approximation and finite sign averaging. Here the two states are extended normally in the universal representation. Thus the bound holds on any finite partition of a common record POVM and hence for the full classical law by simple-function approximation. This covers adaptive selection without a union bound over settings.

## AP1827IQ · CONDITIONAL · Bare causal comparison

Take n=50000 and P=3200. In II–IJ use no drain and retain HH's independent class with local parity. IJ already gives controlled scaled risk below 3.94. The independent-window simulation of IK still gives HH's prior information bound with B=10125/2546. Include the same HH prior under both laws, preserving IP by integration. If shared scaled risk were at most 3.94, set Z=min(n||error||²,2400), U=E_ν Z. Cauchy-Schwarz gives

    U ≤ 3.94 + sqrt((exp(t)−1)·2400 U).

The [rational certificate](checks/parity_divergence.py) uses exp(t)≤1/(1−t) and forces U<3.96 since (U−3.94)²/U increases above 3.94. Yet IG requires U≥B(1−U/2400)²>3.96. Both inequalities have slack, so the shared minimax value exceeds 3.94. The [receipt](experiments/parity_divergence.txt) records failed sufficient tests at 3000 and 12. These are not converse thresholds. The period 500000 in IG concerned global packet swaps, whereas this calculation directly covers causal ports.

OPEN. Period 12 remains unresolved without conditioning. The divergence compares all field information, including parameter-independent records. A sharper argument must price the contribution to the signal score or allow for correlations that both strategies can simulate.
