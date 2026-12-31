# Binary allocation through root fidelity
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SA1856B](../phase-1856-star-allocation/ALLOCATION.md) and [QG1858B](../phase-1858-quantum-gap/GAP.md). The common correction below tests the former witness against every receiver dimension within its column class.

## BF1859A · PROVED · Matrix reduction
Take two edges over any finite full matrix algebra. Absorb normalization into the faithful common and bottom density blocks P,Q₁,Q₂. Let A,B be the ideal upper score blocks multiplied on the right by √Q₁,√Q₂ respectively. For trial matrices X,Y in the same coordinates define

    R_j(X)=Tr X* P X Q_j⁻¹,     U=R₁(A)+R₂(B)=T−M,

where M=||A||²+||B||² in Hilbert–Schmidt norm and T is actual total gain. The exact loss is the minimum of

    ||X−A||² + ||Y−B||² + R₁(X−A)+R₂(Y−B) + 2||X*Y||₁.        (1)

Indeed in SA1856B substitute the trial blocks multiplied by their bottom square roots. Writing H=E₁⁻¹−1>0 leaves the allocation cost Tr H XX* + Tr H⁻¹ YY*. Its infimum equals twice the indicated trace norm. The lower estimate follows from Hilbert–Schmidt Schwarz applied to H^(1/2)X and H^(−1/2)Y and polar duality. For positive definite D=XX*, G=YY* use

    H=D^(−1/2)(D^(1/2)G D^(1/2))^(1/2)D^(−1/2).

Both terms then equal the same square-root trace, equal to ||X*Y||₁ by polar decomposition. Add εI to both densities and let ε decrease to zero for the singular case by continuity and monotonicity of the cost at fixed H. Coercivity gives a minimum in X,Y.

Replace the last term by 2 Re Tr X*Y K and maximize over contractions K. The minimum and maximum commute. For completeness, the resulting quadratic at fixed K is convex by Schwarz and coercive uniformly by the positive R terms. At a minimizer of the maximum, zero belongs to the convex hull of gradients of active contractions. Otherwise a strictly descending direction for that compact active set decreases the maximum by continuity and compactness (take maximizing contractions along a decreasing step sequence and pass to a limit). The active set is convex and gradients affine in K, so one active contraction gives zero gradient and realizes the minimum there. This yields a saddle without assuming that a unitary maximizer survives the exchange.

## BF1859B · PROVED · A sharp single-column estimate
Assume each ideal matrix has only one occupied column in an eigenbasis of its own Q_j. Equivalently write the occupied vectors as a,b and the corresponding eigenvalues q₁,q₂. In (1) all other columns can be set to zero since the trace norm dominates the absolute occupied entry and the other costs split. Thus the dual variable is a scalar of modulus λ≤1. Absorb its phase into b and the second trial vector. Denote g=Re⟨a,b⟩ in these coordinates.

Put W_j=P/q_j and h=(W₁+W₂)⁻¹(W₁ a+W₂ b). This is a scalar convex combination of a,b. Consequently

    Re⟨a−h,b−h⟩≤0,      ⟨h,(W₁+W₂)h⟩≤U

by opposite residuals and weighted Schwarz. At fixed dual variable try x=a−λh/2, y=b−λh/2. The resulting cost is at most

    2λg − λ² Re⟨a+b,h⟩ + λ²(1+λ)||h||²/2 + λ² U/4
    ≤ (2λ−λ²)g + λ² U/4 ≤ |⟨a,b⟩| + U/4.

Taking the maximum after minimization proves

    C ≤ √(L(M−L)) + (T−M)/4.

Indeed the signed difference aa*−bb* has trace norm √(M²−4|⟨a,b⟩|²) by the two-dimensional characteristic polynomial, including collinear cases by continuity. Apply SO1855A. At M=5, L=1, T≤6 the bound is 9/4. QG1858B approaches it with exact totals, so the supremum is **exactly 9/4** in this class. Neither finite attainment nor a bound on the required condition number follows.

## BF1859C · PROVED · Extensions and an obstruction
The bound persists for arbitrary finite classical mixtures of these blocks with the flag available. Gains, bottom masses and errors add for block-diagonal experiments by revealing the flag and refining the record. Sum the estimates and apply scalar Schwarz to √L_i and √(M_i−L_i). Independent spectator amplification preserves the result by QG1858C.

It also holds for unrestricted score matrices when each bottom density is a scalar multiple of identity. For each dual contraction take its singular value decomposition. Independent right unitary basis changes leave the quadratic costs invariant and pair corresponding columns with coefficients λ_i. Apply the trial in B column by column. For any optimal binary classifier E,1−E the resulting sum of absolute inner products is bounded by

    Σ_i (||√E a_i|| ||√E b_i|| + ||√(1−E)a_i|| ||√(1−E)b_i||)
    ≤ √((M−L)L)

by grouping the correct and incorrect terms in opposite orders for the two outcomes. Thus multiple occupied columns alone do not defeat the estimate.

With arbitrary bottom densities the right rotations may destroy the column splitting. Even the weighted-mean sign used above fails for general positive weights. In real dimension two take W₁=[[1,2],[2,5]], W₂=[[1,−2],[−2,5]], a=(0,1), b=0. Both determinants are one. Then h=(1,1/2), and (a−h)·(b−h)=3/4>0. This kills that proof step only. It gives no counterexample to the ceiling. The unrestricted interval remains [9/4,12/5]. Next test the dual contraction against noncommuting right weights.
