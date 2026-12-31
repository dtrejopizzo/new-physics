# CLOSED · Counter optimization and a two-sided edge penalty

## Record check

[Design](DESIGN.md), [kernel background](bibliography/), [DSE1–3](../phase-095-resolved-sea/FINAL-MEMO.md). Retain the continuous disk, controlled spectator and word-conditioned rail phase. Take F=I/2 as a tracial stress test. It is invariant under bath rotations, so decoherence here comes from phase averaging even without net particle-hole transport. No finite-temperature extrapolation is assumed.

## BWF1 · PROVED · Optimal basis and exact continuum functional

Rescale time to x in (0,1) by unitary dilation. B has kernel sin(πTW(x−y))/(π(x−y)). Set A=tan(gB/2), with eigenvalues a_j=tan(g b_j/2) in descending order. These are positive summable since g<π. Let V have k orthonormal columns in H¹₀(0,1), with sum of squared derivative norms at most L². Thus L/T is an aggregate RMS angular frequency budget for zero-extended normalized modes by Plancherel. This prices neither peak slew nor an exact spectral cutoff.

For any such plane let μ_j be the decreasing eigenvalues of V*AV. The best DSE2 radius over all counter bases in that plane is

    |D| product_{j≤k} sqrt(1+μ_j²),    |D|=product_{j≥1} cos(g b_j/2)>0.

Indeed the word overlap polynomial divided by D is

    det[I+diag(u−1) V* U(I+U)^(-1) V],
    U(I+U)^(-1)=(I−iA)/2.

Factor the DSE1 determinant at u=1 and cycle the finite factors. The determinant product for D follows by diagonalization, with nonzero modulus by summability. In a basis diagonalizing the compression, word coefficients factor with alternatives (1±iμ_j)/2. Summing moduli gives the formula. In any other basis, each coefficient is a convex combination of the diagonal-basis coefficients with weights squared moduli of exterior-power rotation minors in that charge sector. Indeed the diagonal product defines a complex weighted mixture of occupation Slaters, whose rotated generating polynomial follows by expanding the determinant row by row in the original basis, selecting identity or the rotated diagonal counting matrix in each row. The exterior rotations are unitary, so both weight sums equal one. Triangle inequality proves optimality. Basis rotation preserves total derivative cost.

Thus maximize the displayed product over admissible planes. Feasibility is exactly L² ≥ π² sum_{j≤k} j² by expanding in normalized Dirichlet sines and filling the smallest eigenvalues with projection weights between zero and one summing to k. A maximizer exists since bounded derivative gives uniform L² sine tails, subsequences converge in L², and cost is lower semicontinuous by partial sums. Orthogonality and the objective pass to the limit. Without cost the exact optimum is

    R_k = product_{j>k} cos(g b_j/2)

by compression min-max and the first k eigenvectors. In particular no choice of k modes even approximately removes this fixed tail.

## BWF2 · PROVED · Sharp rate at fixed k

Write R_k(L) for the priced optimum. For fixed positive k, suppose the top normalized eigenfunction f has nonzero left endpoint and a_1>a_2. Then for all sufficiently large L there are constants c,C>0 independent of L with

    c/L² ≤ R_k − R_k(L) ≤ C/L².

The hypotheses hold at least for 0<TW≤1. The kernel is strictly positive in the interior, so replacing a top eigenfunction by its modulus strictly improves its quadratic form unless phase is constant almost everywhere on its support. The eigen-equation then gives strict positivity including the endpoints after phase choice. Two orthogonal top eigenfunctions are impossible. All positive-eigenvalue eigenfunctions are smooth on the closed interval by kernel differentiation.

For any candidate plane take its normalized leading compression vector v, phase aligned to f. Put h=f−v. Integrating the derivative of |h|² from zero and averaging gives

    |f(0)|² ≤ ||h||²+2||h|| (||f'||+L).

Since ||h||≤2, the squared distance is bounded below by |f(0)|⁴/[4(1+||f'||+L)²]. The spectral gap gives a_1−μ_1 ≥ (a_1−a_2)||h||²/2 since 1−|<f,v>|² ≥ 1−|<f,v>|. All remaining μ_j≤a_j. Subtract the products using

    sqrt(1+a_1²)−sqrt(1+μ_1²) ≥ a_1(a_1−μ_1)/(2 sqrt(1+a_1²)).

This proves the lower estimate.

For the reverse bound multiply the first k eigenfunctions by a common linear taper rising from zero to one over width δ on each end. Let M be the sum of their squared sup norms and H the sum of squared derivative norms. The column map changes by squared Hilbert–Schmidt norm ≤2δM. For 2δM≤1/4 its least singular value is at least 1/2, so polar orthonormalization costs at most 4(2H+4M/δ) in squared derivative norm by the product rule. Choose δ=32M/L² with L²≥16H and δ sufficiently small. In the span of the first j tapered columns each normalized vector has squared component outside the original first j at most 8δM by the same singular bound. Positivity then gives μ_j≥a_j(1−8δM) by min-max. Substitution proves the upper estimate by finite product telescoping. The physical rise time in this construction is δT.

## BWF3 · PROVED · Allowing counter number to grow

At fixed budget only finitely many k are possible by BWF1, so the best radius including k=0 is strictly below one. For an explicit convergence bound choose the first k sine plane. For each normalized plane wave exp(2πiνTx), |ν|≤W/2, integration by parts bounds its nth normalized sine coefficient by sqrt(2)(2+πTW)/(nπ). Therefore for projection P_k onto the plane,

    tr[(1−P_k)B] ≤ 2 TW (2+πTW)²/(π² k).

Convexity of tangent gives A ≤ tan(g/2) B. The log radius deficit equals the sum of log sqrt(1+a_j²) minus the analogous compressed sum, extending μ by zeros. The derivative is at most 1/2 and each μ_j≤a_j. Thus

    1−R_k(L) ≤ tan(g/2) TW (2+πTW)²/(π² k)

whenever feasible. This upper estimate does not assert the optimal growing-k exponent. At g=0 the radius is identically one and the strict lower bound fails as expected.

## Next dependency

For a sharp or thermally graded bath the tilted compression need not be normal. The diagonal mixture argument cannot be assumed. Seek a recovery certificate uniform over these symbols and test how imperfect counting alters its limit. The tracial result alone cannot establish an experimental advantage.
