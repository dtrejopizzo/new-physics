# Reverse transfer by commutant records
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SR1897B–C](../phase-1897-sequential-record/LAW.md), [ST1895A–B](../phase-1895-stable-record/LAW.md), [BR1894D](../phase-1894-boundary-record/LAW.md). Reopen 1897-3 and 1897-4 with arbitrary parent measurements. Keep all matched compressed-parent hypotheses and task normalization. Write e=√δ, d=F+1/l₀, q=6nd, and let Φ be the forward extraction map, U its isometry. Use D for the parent state, Ω its standard vector, D₀ the canonical product density. Distinguish canonical X_i,E_i from actual flips and matrix units denoted by hats.

## RR1898A · PROVED · Reverse ensemble
For any sign record M_s form positive canonical matrices τ_s by

    Tr τ_s A = ⟨Ω, M_s J Φ(A*) J Ω⟩.

Positivity follows from commutation, and summing gives τ representing DΦ, with ||τ−D₀||₁≤q e by SR1897C. Write τ_i' = Σ s_i τ_s, A_i=Σ s_i M_s and c_i=1/(2√(x_i y_i)). Then

    |θ_i(A_i)/(2 f_i) − c_i Tr τ_i' X_i| ≤ c_i d e.

Indeed the representing vector of θ_i divided by l_i is within e/l₀ of J X̂_i Ω by ST1895B. The extraction replaces X̂_i Ω by Φ(X_i)Ω within F e by compressing the isometry estimate. The commutant pairing is real for self-adjoint contractions.

## RR1898B · PROVED · Polynomial two-sided decision law
Set H=Σ b_i c_i and G_s=Σ s_i b_i c_i X_i. At τ=D₀ the maximum of Σ Tr τ_s G_s over decompositions equals V of BR1894D by writing τ_s=√D₀ M'_s √D₀. Let Y≥G_s be an optimal dual minimizing Tr D₀Y. Finite-dimensional strict feasibility gives attainment and complementary slackness for an optimal decomposition σ_s. In particular Y≥0 by opposite strings and

    Y D₀ Y = Σ G_s σ_s G_s ≤ H Σ_i b_i c_i X_i D₀ X_i ≤ H² R² D₀.

The first inequality is weighted vector Schwarz before summing. The last uses only the one-bit population ratio, at most R². Test on a top eigenvector of Y and cancel its strictly positive D₀ expectation. Thus ||Y||≤HR without a minimum eigenvalue cost. For the unrestricted support V_actual we obtain

    V−B(1+6n)d e ≤ V_actual ≤ V + H(d+Rq)e.

The lower bound is SR1897C. For the upper bound use A and Σ Tr τ_s G_s≤Tr τY. This is polynomial for all allowed parameters, since c_i≤R. It does not require the physical parent to be finite.

## RR1898C · PROVED · Calibrated matrix error
Suppose A_i=η_i X̂_i with 0≤η_i≤1. Put r_i=√(x_i/y_i), L_i=r_i E_i+r_i⁻¹ E_i*, and

    p=2(1+R)/l₀+2RF+Rq.

Then ||τ_i'−η_i √D₀ X_i √D₀||₁≤p e. Indeed for any contraction A the defining pairing after removing η_i is

    ⟨Φ(A*)Ω, J X̂_i Ω⟩.

Replace J X̂_i Ω by the actual version of L_i applied to Ω at cost ≤2(1+R)e/l₀ by the off-diagonal mirror estimates of SR1897B. With Φ(A*)=U*(A* tensor I)U, intertwine L_i through U at cost ≤2RF e. The result is Tr τ A L_i, within Rq e of Tr D₀ A L_i. Finally L_i D₀=√D₀ X_i √D₀. Taking the supremum gives the claim.

## RR1898D · PROVED · Clipped calibration and population budget
Let u=2^(−n) and let w_z=u/(D₀)_{zz} for bit strings z. Define

    Q=Σ_z u w_z=Π_i (4x_i y_i)⁻¹,    W=max_z w_z.

Choose diagonal T with entries √min(w_z,K) for any K>0. Since ||Σ s_i b_i X_i||=1,

    Σ b_i Tr τ_i' T X_i T ≤ Tr τ T² ≤ 1+K q e.

Replacing τ_i' by its target costs at most B K p e. For each i the target coefficient before η_i is the uniform mean of

    √[min(1,K/w_z) min(1,K/w_{flip_i(z)})].

Indeed X_i is a signed permutation and the signs cancel. This mean is at least 1−2Q/K by the union bound and Markov under the uniform law. For K=W it equals one. Writing C=q+Bp, the calibrated support therefore satisfies

    V_cal ≤ 1 + min{W C e, 2√(2 B Q C e)}.

The second term minimizes KC e+2B Q/K, with zero deficit handled by continuity. Thus the excess is at most polynomial times δ^(1/4) whenever Σ −log(1−(x_i−y_i)²)=O(log n), R and 1/l₀ polynomially bounded. This includes biases of order 1/√n, for which W can grow exponentially in √n while Q stays bounded. For fixed nonzero biases bounded away from zero, Q itself grows exponentially. The argument leaves the unconditional polynomial calibrated converse OPEN.

## RR1898E · PROVED · Explicit separation
For at least two positive weights let g be the margin in ER1896A. If

    e ≤ min{ g/[4B(1+6n)d], g²/[128 B Q C] },

the unrestricted lower bound loses at most g/4 and the clipped upper bound exceeds one by at most g/4. The resulting support advantage is at least g/2. This is a sufficient many-slot certificate in the normalized component problem. Neither the spectral saturation assumption nor the population dependence can be discarded on this evidence.
