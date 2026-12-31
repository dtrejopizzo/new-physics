# CLOSED · Four interior scores can miss a strictly positive quantum recovery error
## Record check
[Search](bibliography/). DERIVED. Reopen [1440-3](../phase-1440-stationary-obstruction/FINAL-MEMO.md) and [1441](../phase-1441-jordan-gap/). Answer the untagged quantum-output question of [803](../phase-803-quantum-record-recovery/FINAL-MEMO.md). Take exactly the four separate scalar variational tests of [1435 A](../phase-1435-reciprocal-scores/FINAL-MEMO.md), allowing a distinct optimal measurement per test. We exhibit a faithful normal two-parameter affine disk and an inclusion preserving all four suprema for which the infimal uniform recovery error is strictly positive. This does not concern the fixed classical POVM of 802 or the additional tags in 803.

## IO1442A · PROVED · From reciprocal equations to a diagonal walk
Reuse the representation, graph, A and X of 1440 A with perturbation ε=10^−32 instead of 10^−6. In particular a_i are 0.7,0.9,1.1,1.3, X_ij=U_ij on edges with U_ji=U_ij*, and X_ij=0 otherwise. Put h=I+εX, k=J_A h, B=J_k⁻¹ h. The [check](checks/local.py) verifies the tracial order and loop estimates below. Use the stationary extension m,n of 1440 B on the original bounded operators, satisfying n=J_A m, m=J_B n. The proof first works with possibly singular functionals.

Use matrix pairing by trace, so m_ij(H) evaluates m on the test with H in position j,i. Multiplication of a functional is defined by (U μ V)(H)=μ(V H U). Thus the Jordan equations use ordinary block multiplication with this bimodule convention. Let μ_i=m_ii, s_ij=(a_i+a_j)/2, d_ij=s_ij(1/a_i+1/a_j)/2−1. For i≠j, d_ij≥1/200. Write B=Σ ε^q B_q. Then

    B₀=A⁻¹,   (B₁)_ij=b_ij U_ij on edges,   b_ij=−d_ij/s_ij,
    B₁ has zero diagonal,    a_i (B₂)_ii=Σ_{j adjacent i} d_ij I.

Indeed J_A B₁=X−J_{J_A X}B₀ and J_A B_q=−J_{J_A X}B_{q−1} for q≥2. The second diagonal follows by cancellation of the two inverse edges. In each entry B_q is a sum of words of length q along graph paths. The maximum over rows or columns of total absolute coefficient mass is at most 2·6^q: for B₁ use |b_ij|≤1/min a and degree at most three, then the recurrence multiplies by at most 3 max a/min a<6. In particular after division by ε the edge approximation error is at most 72ε/(1−6ε). Thus the polar loops of 1440 A still approximate each translation within 1/4 and the central-state obstruction persists.

Expand the off-diagonal solution to (J_B J_A−I)m=0 with the actual diagonal held fixed. Set M₀=diag μ, and for q≥1 set the diagonal of M_q to zero and

    (M_q)_ij=−d_ij⁻¹ Σ_{r=1}^q (J_{B_r} J_A M_{q−r})_ij,   i≠j.

Each entry is a linear combination of U μ_k V along concatenated paths i to k to j of total length q. Its coefficient mass is ≤N^q for N=10000. By induction the multiplier after division by N^q is at most 800 Σ_{r≥1}(6/N)^r<1, using s_ij≤2 and the row and column bounds. This also bounds the perturbation operator in maximum entry norm by a strict contraction after division by the off-diagonal d_ij and insertion of ε^r. Consequently the unique off-diagonal solution is the norm-convergent series m=Σ ε^q M_q. No differentiability of the chosen extension in ε was used.

At first order on edges,

    (M₁)_ij=(a_j U_ij μ_j + a_i μ_i U_ij)/(2s_ij).

The diagonal equation has zero terms of orders zero and one. Its coefficient at order two is the sum of a_i(B₂)_ii μ_i and the symmetrized B₁ times J_A M₁. Explicitly it is

    Σ_{j adjacent i} c_ij (μ_i − U_ij μ_j U_ji),    c_ij=d_ij a_j/(2s_ij).

Indeed the two coefficients per edge are d_ij+b_ij a_i/2 and b_ij a_j/2. An initial arithmetic check caught an extra divisor s_ij in the proposed coefficient. The factor from J_A M₁ cancels that divisor. Every order q≥3 remainder in diagonal entry i consists of closed paths i to k to i with coefficient mass ≤N^q by the same sum bound without division by d_ij. All c_ij lie between 1/1000 and 1.

## IO1442B · PROVED · Uniform ambient order
Fix any positive bounded H at vertex i. For each path from i to j of length r with unitary product W give its endpoint the value μ_j(W* H W). Include the empty path. Let L be the supremum of these values discounted by β^r, β=10^−6. Values are bounded by ||H||, hence if L>0 the maximum occurs on a finite path. At any maximizing endpoint with current positive test H' and value v, every extension of length s has value at most v β^(−s).

Evaluate the diagonal equation there. For a closed term of length q through k, functional Cauchy on H' bounds its absolute value by the geometric mean of the two endpoint values obtained by following the two halves to k (the second half reversed). This is at most v β^(−q/2). After division by ε² the entire remainder therefore costs at most

    v ε Q³/(1−εQ),    Q=N/√β=10^7.

If the maximizing path is nonempty its predecessor has value ≤β v. Apply the equation **at the predecessor**, not at the maximum. The successor contributes at least v/1000 to the positive neighbor sum. Every extension of the predecessor by s steps has value ≤β v β^(−s), directly from the same global maximum. Hence the predecessor diagonal and remainder together are at most β v [3+ε Q³/(1−εQ)]<v/1000, impossible. Thus every root dominates its extensions with the stated discount, including zero roots.

For any positive block test H on all four sites, put p_i=μ_i(H_ii). A path from i to k to j in entry m_ij evaluated on H_ji now costs at most β^(−q/2)√(p_i p_j). This follows by applying μ_k to the positive two-by-two compression with both endpoint unitaries, then scalar Cauchy. Thus |m_ij(H_ji)|≤w√(p_i p_j) for distinct sites, w=εQ/(1−εQ). Since Σ_{i≠j}√(p_i p_j)≤3Σ p_i and n_ij=s_ij m_ij,

    m(H) ≥ (1−3w) Σ p_i,
    |(n−m)(H)| ≤ (0.3+0.9w) Σ p_i.

Consequently −αm≤n−m≤αm with α=(0.3+0.9w)/(1−3w)<0.31. This is order on all bounded tests, so it passes to normal extensions on the bidual and the common support corner. Unlike an operator bound on A, it controls the entire hidden experiment.

## IO1442C · NO-GO · Two noncommuting directions with all four tests
Take M,N,m,n from the support step of 1440 B with the revised perturbation. Both are normal faithful states and 1440 C excludes any unital CP recovery, including nonnormal maps. Post-design strengthen the disk to noncommuting score directions. Adjoin an accessible qubit with normalized trace τ₂ and projections P,Q onto |0⟩ and (|0⟩+|1⟩)/√2. On M tensor M₂ define

    ρ(x,y)=m tensor τ₂ + 2(n−m) tensor τ₂((xP+yQ) ·),    x²+y²≤1.

The center is faithful. Diagonalize xP+yQ and use its norm ≤√2. Every state dominates (1−2√2 α) times the center and is normalized since n−m has zero mass. Both tangents are independent. At the center the x score is 2(A−I) tensor P and at (1/2,0) it is 2(I−B) tensor P, since on the P block the state changes from m to n and the complementary block is unchanged. For y use Q instead. The center scores do not commute since A−I is invertible and [P,Q]≠0. All four scores lie in N tensor M₂ so all four deficits vanish by completing the squares.

If the uniform full norm recovery infimum were zero, point-ultraweak compactness as in 1440 C gives a unital CP map exactly recovering the disk from this subalgebra. Its restriction to the accessible observables fixes both x scores by the equality and Schwarz argument of 1440 C. Both belong to its multiplicative domain by faithfulness of the corresponding restricted test states. By spectral calculus of the first score the projection I tensor P also belongs to that domain and is fixed (zero is isolated). Compressing the map on inputs H tensor P to that output corner gives a unital CP map M to N fixing A,B in its multiplicative domain. Composing with compression from the original representation and the trace of 1440 B therefore gives the forbidden centralizing state. This contradiction proves strictly positive infimal error, without a numerical lower bound.

This refutes unqualified four-test sufficiency for general normal inclusions. It leaves intact the finite and recurrent theorems, as well as the tagged tests. The example uses a bidual corner, not a model of an electronic detector. The test gap is exact, not a statement about the sensitivity of any finite laboratory protocol. Next determine which physically relevant ambient assumptions exclude this obstruction and whether additional interior tests can restore recovery. Overall goal OPEN.
