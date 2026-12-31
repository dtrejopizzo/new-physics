# CLOSED · The value of using the swap before erasure

## Record check

[261-1](../phase-261-swap-transfer/FINAL-MEMO.md) reopens by delaying erasure through the code operation. Use [URL1–3](../phase-260-unequal-rails/FINAL-MEMO.md) and [SDF1](../phase-255-disturbance-frontier/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## DFE1 · PROVED · Exact delayed-frame reduction

Keep SWT1, including its fair independent swap, inverse, fixed pulse responses, arbitrary independent rail baths and visibility ξ>0. Allow the code-to-signal operation to depend on the bit. Neither output test retains it. Use URL1's unnormalized correct and wrong probabilities x,y,i,j and put P=(x+j)/2, Q=(y+i)/2, p=P+Q, m=(t+u)/2, r=√(tu). These weights refer to the unswapped branch. Let H be the convex hull of the four corner pairs (P,Q).

The following maximization over a single central qubit channel Λ is exact. Restrict it to real channels covariant under conjugation by Z. Write s,h for its transition probabilities first to second and reverse, and l_x,l_y for its X,Y Bloch gains. Enforce at each corner

    [p + ξ(x(1−s)+ih+y(1−h)+js+r(l_x+l_y)−p)]/4 ≥ 1−δ.

For every feasible Λ form the block matrix

    G_ij = Λ*(P_i P_j) − Λ*(P_i)Λ*(P_j),    (P₁,P₂)=(X,Z).

Maximize over Λ the minimum over H of

    (ξ/2) tr √[(I₂ ⊗ D) G (I₂ ⊗ D)],    D=diag(P,Q).

All channels here include arbitrary fresh independent ancillas. No bath label is supplied.

**Proof.** Under the swap and inverse the pass state in the other branch is conjugated by X on both signal and Bell reference. Conjugating both input and output signal by X, with the outer code signs transformed to preserve the two transfer pairings, and exchanging bit roles therefore preserves average transfer and distance. Failure blocks matter only by their total trace. Average this transformation to obtain mirrored code channels in the two branches. Similarly the unswapped state is invariant under simultaneous Z conjugation and under complex conjugation in the displayed bases. Average the paired strategies under these symmetries, including the Z-induced code signs. Complex conjugation here means replacing every Kraus matrix by its conjugate, a valid alternative strategy since the data and tested Pauli matrices are real. The resulting central channel has the stated form. The averaged pass output commutes with XX and ZZ and is Bell diagonal. Its target weight is the displayed corner expression by summing correct populations and real coherence, including the depolarizing replacement term p/4. It is separately affine in the two occupations. Thus the corner tests suffice.

For fixed Λ, achievable transfer vectors on the four corners form a compact convex set by finite channel positivity and linear constraints. The maximum of their least component equals the minimum over probability mixtures of corners of the best mean: if no vector dominates a proposed level, strictly separate the compact set from the closed upper orthant at that level. The separating normal is nonnegative and normalizes to a probability vector. The best mean is SDF1 with unnormalized signal D. Its completion can be mirrored and averaged under Z and conjugation without changing the mean or Λ. The set of D so obtained is exactly H. This proves the reduction, including singular D by polar completion.

## DFE2 · PROVED · Strict advantage throughout the interior

Suppose 0<t,u<1, t≠u and at least one detector efficiency is strictly below one. Then for every

    1−[m+ξ(m+2r)]/4 < δ < 1−m/4

the optimal robust delayed score strictly exceeds the optimal robust early-erasure score. This is a comparison at the same feasible budget.

First take an SWT1 optimizer. Denote its classical flip covariance by [[A,C],[C,B]] and its two flip probabilities by X₀,Y₀ with joint probability b₀. This covariance is positive definite: mixing any singular candidate with a feasible full-rank distribution (small positive admixture of uniform errors to identity) improves the trace square root by order √ε on the null space at cost O(ε) on positive eigenvalues, by covariance concavity. Thus both marginals are interior. Furthermore C cannot vanish. At independence all four probabilities are positive. Increasing b₀ by ε at unchanged marginals reduces the budget cost by 2rε and costs only O(ε²) in trace square root by the two by two determinant formula. Spend the slack by mixing with uniform errors at a small enough positive multiple of ε. This gains order ε by concavity since uniform gives one and full transfer is infeasible. Contradiction.

Use exactly this same Pauli central channel after the swap, but optimize the outer columns with the bit. Its distance is unchanged, since its Pauli action commutes with the mirror. For a mixed corner pair P,Q the DFE1 expression divided by ξ equals

    √(A P²+B Q²+2PQ√(AB−C²))
    + √(A Q²+B P²+2PQ√(AB−C²)).

Indeed the cross block of G is 4C XZ, interchanging the two rails, so the weighted matrix splits into two two-dimensional blocks. Apply the trace square-root formula to each. This sum is at least (P+Q) tr √[[A,C],[C,B]], strictly so for P≠Q. It is the sum of norms of (P,Q) and (Q,P) for the same positive definite quadratic form (determinant C²>0). Triangle equality requires proportional nonnegative vectors.

By URL1, p=m+i+j≥m. Equality requires vacuum or both occupations at 1−t,1−u respectively, since i=(1−t−a)b and j=(1−u−b)a for bath occupations a,b. The latter corner is excluded by at least one finite detector efficiency. Hence in H only vacuum has p=m and there P=t/2≠u/2=Q. The strict improvement over the SWT1 optimum holds at every point of compact H and survives minimization. The minimax proof supplies one bath-independent strategy. This argument asserts no uniform numerical size of the gap as efficiencies tend to one.

## DFE3 · PROVED · Limits where the advantage vanishes

For equal transmissions vacuum itself is swap invariant. If both detector efficiencies equal one, the equal mixture of vacuum and the fully occupied corner has swap-invariant pass block even at unequal transmissions: the two corners exchange x,y and have i=j=0. In either case the adversary can present in the mean exactly the early-erased vacuum pass block independently of the bit. The average channel is then an ordinary early-erasure candidate for that block. The distance constraint passes to the average by convexity (orthogonal failure weight is fixed). SWT1 already attains its vacuum optimum robustly, proving equality. This ideal detector endpoint is a limit of the finite-action model.

If u=0<t, vacuum has a pure passing signal and a known matching reference basis state in each branch. Write z for the central output Z expectation signed toward that branch before depolarization. The Bell overlap per unit pass weight is (1+ξz)/4. The transfer per unit pass weight is bounded by ξ(1+√(1−z²))/2 by the two standard deviations in LCR1. Average with concavity and impose the overlap lower bound. With Y₀=min(1/2,2(δ−δ₀)/(ξm)) on the feasible interval this gives at most ξm(1/2+√(Y₀(1−Y₀))). SWT1 attains it by independent flips with marginals 1/2,Y₀. The exchanged case is identical. See [checks](checks/delay.py).

## OPEN

Obtain a practical gap size and compare it with the cost of retaining the control bit through a noisy gate. The two architectures have different information available during processing but the same erased final record. No claim of experimental resolution or priority follows.
