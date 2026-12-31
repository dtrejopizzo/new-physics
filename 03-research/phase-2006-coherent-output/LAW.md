# Coherent decisions with unbounded quantum side information
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2005 B,E](../phase-2005-binary-side/LAW.md), [2004 A,C](../phase-2004-quantum-actions/LAW.md). All dimension statements refer to the message carried out of the decoder. No priority claim.

## CO2006A · PROVED · Interface
In the public partition model of 2005 the player gets a classical record and a quantum side input of arbitrary finite dimension d. The input and a private reference may be entangled and depend on the label, but are independent of the public seed given that label. A channel chosen from the record returns one a-dimensional system. The verifier uses any label-dependent effect on that system and the reference, with no seed access or further message. The game can be chosen after the table is fixed. For each label only the average channel conditional on that label matters. A uniform bound on half trace distance for those channels acting on arbitrary entangled states bounds every score difference. This includes randomized hidden refinements by averaging. The unbounded input dimension means there is no common finite cap.

Use unnormalized Choi matrices on input times output, with output partial trace I. Every such positive matrix J is bounded by aI: for an eigenpair with eigenvalue λ, the marginal of the unit eigenvector has rank at most a and trace one, so λ/a≤1 by marginal domination. Conversely a positive matrix with this marginal defines a channel by reshaping its rank-one decomposition into Kraus operators.

## CO2006B · PROVED · Unbiased linear transfer
Consider any strategy on a balanced k-block experiment as defined in 2005B. Write J_i for its conditional average Choi matrix, J₀ for their uniform mean, D_i=J_i−J₀. Then

    (1/n) Σ D_i² ≤ (a/k) J₀.

Indeed in the proof of 2005B take x_i=D_i ξ and pair their block average with Jξ for the actual record strategy J under uniform labels. The expected inner product is A=(1/n)Σ||x_i||². The expected squared block average is at most A/k by pair balance. The other second moment is at most a⟨ξ,J₀ξ⟩ since J²≤aJ. Cauchy–Schwarz gives the claim.

On a second balanced experiment of size r with α=(r−1)/(n−1)≤1/2 form, on reported block C,

    B=J₀+(1−α)^(−1) Σ_{l∈C} D_l.

It has marginal I but need not be positive. Conditional on label i its mean is J_i since Σ D_l=0 and each other label is included with probability α. With E denoting this conditional expectation, V=E(B−J_i)² satisfies
    V ≤ 8a r² J₀/k.
Indeed subtracting the conditional mean reduces the second moment of the sum over other labels in operator order. On any vector the squared norm of that sum is bounded by (r−1) times the sum of squared norms. Average, apply the first inequality and use n/(n−1)≤2 and (1−α)^(−2)≤4. This does not assume the summands commute.

## CO2006C · PROVED · Repairing positivity
Write B=B₊−B₋ and H=Tr_out B₋. For every i,
    E H ≤ β I,      β=√2 a² r/√k.
To prove it, (E|B|)²≤E B² by the nonnegative variance of |B|. Thus E|B|≤√(J_i²+V) by operator monotonicity of square root. No inequality √(X+Y)≤√X+√Y in operator order is needed. Instead use J₀≤aI so V≤t² I with t=√8 a r/√k. By square root monotonicity and scalar functional calculus on J_i,
    E|B| ≤ √(J_i²+t² I) ≤ J_i+tI.
Monotonicity follows for example by integrating X(X+sI)^(−1) against ds/(π√s), since inversion reverses positive definite order. Hence E B₋≤tI/2. Taking the output partial trace costs a factor a, giving β. This deliberately keeps the dimension factor from both steps.

Normalize using S=(I+H)^(−1/2) on the input factor and output
    W=(S⊗I) B₊ (S⊗I).
It is positive with marginal S(I+H)S=I. This rule uses only C and the given strategy, never the true label. Clipping alone would leave an invalid channel.

## CO2006D · PROVED · Reference-uniform error
For fixed i compare the mean repaired channel with the target. In the chosen Choi convention a Kraus stack K for the positive part satisfies K* K=I+H^T, where T denotes transpose. The repaired stack is L=K S^T, an isometry. Thus
    (K−L)*(K−L)=(√(I+H^T)−I)² ≤ H^T.
For each pure input including any reference, suppressing identity factors, E||Kψ−Lψ||²≤β. Put v=Lψ and u=Kψ−v. The trace norm difference of the two rank-one outputs is bounded by 2||u||+||u||² by expanding the outer products. Partial trace and averaging do not increase this bound, yielding 2√β+β. The mean positive part differs from J_i by E B₋, a completely positive correction giving a positive output of trace at most β on every input by C. Triangle inequality and convexity give the uniform half trace bound
    min(1,√β+β).
The argument does not depend on the reference dimension. For normal states on an infinite Hilbert side input and reference, a finite label list can be approximated simultaneously in trace norm by normalized finite-rank local compressions, by approximating trace-class states with finite sums of vectors and vectors by finite sums of simple tensors. Strategies on the finite subspace extend by a default action on its complement, and arbitrary channels restrict to that subspace. Contractivity then passes the value bound to the limit.

## CO2006E · NO-GO · One qubit and beyond
Use the same table from 2005E, with L≥2, power of two q≥32, c_j=q^(4^j), f_j=c_j/q and n=c_L^8. At every j≥2 transfer the fine strategy of size k=f_j to the preceding coarse record of size r=c_{j−1}. Here k=r⁴/q and α≤1/2. By D,
    F_j ≤ C_{j−1}+min(1,√β_j+β_j),   β_j=√(2q) a²/c_{j−1},
where F_j,C_j are optimal values conditional on scale j. The strategy simulates the conditional means, so it works for any prior despite the uniform auxiliary averaging in B. The payoff and side states do not change with the scale. Optimize separately at each scale and telescope to get
    gap ≤ [1+Σ_{j=2}^L min(1,√β_j+β_j)]/L.
The same table has common recovery error exactly 1−1/q by 2005E. For a=2 the largest β_j is 4√2 q^(−7/2). Letting q and L grow proves that a coherent qubit with unlimited side input does not give a uniform vanishing modulus. The proof covers all fixed finite output dimensions. It does not identify the best coherent advantage over classical bits at fixed parameters.

## CO2006F · PROVED · A growing qubit budget
Take q the smallest power of two at least max(32,L), and let the output carry b_L qubits, a=2^b_L. For 0≤γ<1 suppose b_L≤(log₂ n)^γ. Write R=log₂ q. Then log₂ n=8·4^L R and
    log₂ β_j = (1+R)/2 + 2b_L − 4^(j−1)R.
For any γ<θ<1, uniformly at j≥ceil(θL)+1 the negative term dominates the other terms by an exponentially growing factor, since 4^((θ−γ)L) R^(1−γ) diverges. Thus the late summands vanish uniformly and the limsup gap is at most θ, hence at most γ. In particular outputs using (log n)^o(1) qubits give vanishing worst gap. Conversely the dense coding game of 2004C achieves the full loss: the number of full outcomes is at most L n³ by the affine seed count, so ceil(log₂ ceil(√(L n³))) transmitted qubits suffice with an entangled input. This is an upper witness, not a sharp threshold. The table is existential and the dimensions extremely large.

## CO2006G · NUMERICAL · Controls
[Exact rational checks](checks/control.py) test a nonpositive transfer with a noncommuting normalization, verify marginal restoration and bound the qubit error terms without floating point. [Output](experiments/control.txt) does not simulate the large table.
