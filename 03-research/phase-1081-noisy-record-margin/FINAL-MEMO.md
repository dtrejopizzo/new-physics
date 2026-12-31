# CLOSED · Noisy optimal records with quantum side information

## Record check

[1080](../phase-1080-sharp-record-margin/FINAL-MEMO.md) requires a sharp winner. Here the moments need not commute. We pay for the environment instead. [1078](../phase-1078-shared-modular-transfer/FINAL-MEMO.md) supplies the unrestricted linear baseline. [Search](bibliography/) incomplete. [Checks](checks/) cover the matching example.

## NRM1 · PROVED · A finite quantum environment

Let M=M_d tensor M_k, N=M_d tensor identity, with faithful mean W, normalized trace τ as system marginal and environment marginal σ≥α I. Assume zero separate restriction loss, so the r separate scores S_i are common self-adjoint contractions. Write X_i(F) for first moments of a cube POVM and Q(F) for its summed second moment. Set

    H(F)=Σ_i {S_i,X_i(F)}−Q(F).

Expected explained payoff before optimizing the reports is Tr W H(F) by the Jordan equations. For any system optimum B, with ε from QMR1,

    J(N)−J(M) ≤ 20 r (1+k/α)/α ε².

No system dimension or isolation margin enters. [824](../phase-824-bayes-restriction/FINAL-MEMO.md) identifies this gap with payoff gain.

**System estimate.** There is a dual Y≥2Σ x_i S_i−|x|² I for all cube points with τY=τH(B). Indeed separate the convex cone of pairs (total positive operator, scalar payoff or less) from (I,optimum plus η). The cone is closed since bounded total trace bounds the mass of positive matrix measures on the compact cube, giving weak compactness and continuous payoff. The payoff coefficient must be positive since I is feasible and the cone extends downward. Normalize it to one and test single atoms. Let η decrease to zero and take a subsequence using Y≥0 and bounded trace. Complementarity gives (Y−2Σ x_i S_i+|x|²) B(dx)=0 in the integrated sense by positivity and zero trace slack (use densities against trace). Integrating yields Y=2Σ S_i X_i(B)−Q(B), so ||Y||≤2r by dropping the positive Q in the quadratic form. Thus the slack D(x) lies between zero and 5r I.

**Post-design simplification.** The tracial dual slack works on the whole joint POVM, so no first-moment isolation is needed. For any full F extend D,Y by identity and put R=∫ D(x) F(dx). Its Hermitian part G equals Y−H(F) by expansion. For W₀=I/d tensor σ let g₀=Tr W₀ G. In particular g₀≥0 since W₀ commutes with each D. Also R R*≤∫D F D by Cauchy–Schwarz applied to R* on a vector using normalization. Taking W₀ trace gives Tr W₀ R R*≤5r g₀ by D²≤5r D. Since W₀ has condition number at most 1/α, Tr W₀ R* R≤5r g₀/α. Thus Tr W₀ G²≤5r g₀/α.

**Defect control.** For any system Hermitian contraction U, its restricted mean commutator with every system observable vanishes by traciality. By [1073](../phase-1073-modular-stability/FINAL-MEMO.md), |Tr W[U,Z]|≤2ε √(Tr W Z²) for every full Hermitian Z, by real projection of ZΩ. Average conjugation by Hermitian unitary reflections if available, or use arbitrary system unitaries V. For V split into real and imaginary Hermitian contractions; for Z=G V* split into real and imaginary parts. The sum of their squared W norms equals Tr W(G²+V G² V*)/2. Thus

    |Tr W[V,G V*]| ≤ 4 ε √(Tr W(G²+V G² V*)).

Averaging over a unitary error basis sends W to W₀ (cyclic shifts and diagonal roots of unity first erase off-diagonals then average the diagonal). Also W≤k I/d tensor I by block Cauchy–Schwarz in the environment basis, since each diagonal block is ≤I/d. Hence W≤(k/α) W₀. Averaging and Jensen now give

    −Tr W G ≤ −g₀ + 4 ε √((1+k/α)5r g₀/α).

Maximizing over g₀≥0 proves the system-dimension-free estimate

    J(N)−J(M) ≤ 20 r (1+k/α)/α ε².

The payoff of Y is unchanged because the system marginal is fixed. All joint POVMs are covered.

## NRM2 · PROVED · Intrinsic noise and matching order

Take d=3,k=2, c=1/8 and 0<z≤1/2. Set W_h=(I+h z diag(1,−1,0))/6 on flag blocks h=±1. For each of three unordered pairs ij let S_ij=c times the symmetric off-diagonal matrix unit pair. For sign triples u take subnormalized states

    (W + Σ u_ij {W,S_ij}/2)/8.

These sum to W. After conjugation by W^(-1/2), each Jordan term has norm ≤2c since weight ratios are at most three. Thus all states are faithful. The separate scores are the displayed common S in both algebras, L=0, and σ=I/2.

For the restricted experiment write each effect as a density matrix P times its trace. The posterior estimates are 2c Re P_ij. Their squared sum is at most 4c² Σ_{i<j} P_ii P_jj ≤4c²/3. Equality requires equal diagonals and saturation of every pair with real phase, hence rank one on a real sign vector divided by √3. There are four rays modulo overall sign. Equal weights resolve identity, uniquely since the three sign products and the constant are orthogonal on these four rays. Thus the unique optimal reported POVM has four nonorthogonal rank-one effects of trace 3/4. Its intrinsic noise is positive: the ij first moment is (2c/3) times the symmetric pair, while its second is (4c²/9)I, leaving the third diagonal uncovered.

Read h and apply the same POVM. Conditional posteriors multiply each original report by 1+h z (l_i+l_j)/2 for l=(1,−1,0), since each ray has constant diagonal. Averaging their squares improves payoff by 2c² z²/9. As in [1079](../phase-1079-linear-sharing-loss/FINAL-MEMO.md) the graph polarizers act by entry, with no off-flag mixing. For each transition the log weight ratio varies by at most 2 log((1+z)/(1−z))≤8z across flags. Approximating by the first block output and using half-Lipschitz polarizers gives ε≤4z. Hence the worst gap at defect budget δ≤1 is at least c²δ²/72 by setting z=δ/4. The exponent in NRM1 is sharp even with an intrinsically noisy winner.

## Limits

The tracial marginal is essential to this proof. [1079](../phase-1079-linear-sharing-loss/FINAL-MEMO.md) rules out unconditional extension to biased means. Next remove dependence on environment purity or find a singular counterfamily. Priority OPEN.
