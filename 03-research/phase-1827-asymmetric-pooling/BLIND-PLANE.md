# Quantitative loss of one quadrature near a missed plane

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BC](JOINT-FLOOR.md) with a rank-two directional derivative weight. Use [PW1825C](../phase-1825-pooling-window/FINAL-MEMO.md) for the kernel idea and [AX–AY](SPECTRAL-DONORS.md) for the other axis. Cuts and line chosen after analysis. [Exact endpoint checks](checks/blind_plane.py), [output](experiments/blind_plane.txt).

## AP1827BD · PROVED · Blind-axis stability
Use [BM1826A](../phase-1826-balanced-compressions/BALANCED-BOUND.md) in the passive disk experiment at the center, η=4/5, rank 2N retained budget, normalized two-axis mean J. Work with its local relaxation, α=43/25 and β=71/25. Write q₁≥q₂≥q₃≥q₄ for the eigenvalues of a site's missed contraction Q, q=q₂ and t=Tr Q. On one local score diameter the normalized optimum is at most

    B(q)=10β(1−q)/[10β(1−q)+q].

The diameter may depend on the site. This causes no change to the sum of two orthogonal optima: the local maximized quadratic is a quadratic form of the source, including under linear constraints. It does not authorize different rotations of a single global directional score.

### Proof
Let P project onto the top two missed eigenvectors. Decrease the derivative penalties to q/(β(1−q)) times the sum over an orthonormal basis of P, discarding all other directions. At q=1 require both derivatives zero. Choose branch bases making P real: diagonalize the compression of the first branch projection to P. The two resulting vectors have orthogonal components separately in each branch, so complete their normalized components to bases. Branch determinant phases merely rotate the two score axes. Choose the imaginary swap L in these bases. After the penalty reduction the problem is real under conjugation except for the sign of L, so averaging T with minus its conjugate allows purely imaginary Hermitian T on supported columns.

Write H for its single block. The vacuum scalar vanishes and the intact pair block is bL with real b. Put Y=T−dΓ(H) on the intact inputs, where dΓ is the sum of the one-body action on each particle. This lift has zero intact block because it cannot swap disjoint pairs and its branch traces vanish. For an orthonormal real basis u of P put

    E = Σ_u ||[a(u),T]||²_ρ / h,     h=8/25.

On an intact input C the contraction a(u)Y C equals [a(u),T] C − a(Hu) C by the one-body commutator identity. Summing the squared norms of the last term over the two inputs and u gives Σ_u ||Hu||², four times the single-input part of E since each single weighs h/4. Consequently

    Σ_{u,C} ||a(u)Y C||² ≤ 5 E

by the two-term weighted Cauchy inequality. On two particles the sum of the number operators for P dominates the complement of the one-dimensional wedge of P-perp. Choose a unit vector in the intact input span orthogonal to that wedge. Its row on Y has squared Euclidean norm b² because the intact block is bL. This row is bounded by the preceding sum, so E≥b²/5 even if the wedge has zero intact projection. No small overlap is divided out.

The normalized local objective is thus at most 2b−b²−qb²/[10β(1−q)], using ||T||²≥2hb². Maximizing proves the formula, with b=0 forced at q=1.

## AP1827BE · PROVED · Singular and high-trace exclusions
For the same local relaxation write F for the normalized two-axis mean. The AX C test bounds either axis because dropping D,V penalties in BM1826A only enlarges the objective. AY and superadditivity of f on nonnegative arguments (by increasing derivative) give

    D ≥ Σ_i 2f(w(q_i)/2) = Σ_i q_i/(α+0.78q_i).

In particular

    F ≤ [B(q)+1/(1+q/(α+0.78q))]/2.

This decreases in q. At q≥49/50 it is at most 1211173/2234538. For t≤51/25 this is strictly below the local budget 5(4−t)/18, including arbitrary kernel orientation and rank-two nonaligned contractions.

A second estimate holds for t≥2. In AY group the two reverse pairs. For a pair sum s, concavity of w minimizes the sum of transformed eigenvalues at the two endpoints allowed by that sum. For s≥1 the contribution to D is therefore at least

    2 f((w(1)+w(s−1))/2) = 2/5 + (4/α)(s−1)/(2−s).

For s≤1 it is at least s/(α+0.78s)≥(2/5)s. Hence a common convex lower bound is (2/5)s below one and the displayed expression above one. Jensen gives

    D ≥ 4/5 + (8/α)(t−2)/(4−t).

The limit at four is infinite. Substitution into 2/(2+D) gives the local budget for t≥570/199, with the threshold obtained by linear comparison after cancelling 4−t. Together with TRACE this forces a strict gain to have some site with 1<t<570/199 outside the near-plane exclusion. These are local comparisons, so they may be combined across sites.

## AP1827BF · PROVED · Uniform quantitative ceiling
For every batch in this experiment, J≤713/1000. This improves the 5/7 bound from PW1825A at zero mixing parameter as a uniform ceiling. It still leaves a gap above 5/9. No sharpness is asserted.

To prove it majorize F by the line 713/1000−(3/20)(t−2). For 0≤t≤1 the first estimate of BE gives F≤2/(2+0.4t)≤1−t/6 by convexity. For 1≤t≤2.01 and q≥0.93 use the decreasing two-axis comparison of BE at 0.93. Otherwise in this interval the last three eigenvalues contribute at least 0.408 times their sum, so D≥0.4t+0.008(t−1). For 2.01≤t≤4 weaken the high-trace inequality to D≥0.8+(4/α)(t−2). Both reciprocal bounds are convex and it suffices to compare at the indicated endpoints, as checked in the replay. Average the line using mean trace two. The proof is independent of N and permits arbitrary collective decoding under the stated passive restriction.

## Remaining gap
The blind-axis estimate uses only one output row. It discards the single-block cost of making that row accessible and cannot resolve the intermediate trace region. Next retain the complementary row and the single-block constraint jointly before scalar Cauchy.
