# CLOSED · A paired environment and an arbitrary probe

## Record check

[Design](DESIGN.md), [Gaussian derivative and channel sources](bibliography/), [ES1](../phase-078-environment-stability/FINAL-MEMO.md). No priority is asserted for the Gaussian state bound.

## MS1 · PROVED · A reference-uniform estimate

Use real Majoranas c(u) with anticommutator 2 times the real inner product. All smeared fields are bounded with norm ||u||. Write G(u,v)=(i/2) expectation of [c(u),c(v)]. Thus the contraction is (u,v)-i G(u,v). An even quasifree state has vanishing odd moments and even moments given by the Pfaffian of the skew matrix whose strict upper triangle lists contractions in word order. Its real skew covariance has norm at most one. Conversely on a finite space any such matrix gives a state by orthogonal two-plane reduction and products of densities (1+g i c_1 c_2)/2 on each plane. On an odd-dimensional subspace add an unused direction. Consistent restrictions by the moment formula define the infinite-dimensional state. This also justifies every straight covariance interpolation used below.

Let (A,B) map a real 2m-dimensional output isometrically into signal plus environment real one-particle spaces. These may be time-window spaces of unlimited dimension. Restrict along c(u) mapped to c_S(Au)+c_E(Bu). Take any signal state with an ordinary retained reference R and an independent even quasifree environment, meaning the graded product after moving environment factors to the right. R commutes with the fields. Assume normal reference functionals. For two bath covariances G and G' define

    D = B* (G'-G) B,    d = half the functional norm of the joint output difference.

Then

    d <= min(1, ||D||_1 / 4).

Here || ||_1 on D sums real singular values with both members of each skew pair. The coefficient is sharp for each simple nonzero D. No signal Wick rule or commutativity of the two covariances is required.

### Proof

For any ordered word of distinct output basis Majoranas times a reference element, expand the field sums. Each choice of an even environment subword contributes the remaining signal expectation multiplied by the permutation sign and an environment Pfaffian. The latter uses the upper entries of B*B - i B*G B. Only the second term changes. The basis words span the finite matrix algebra, so this gives a polynomial with values in the joint predual, including for a noncommutative reference. The polynomial may be differentiated formally outside the physical covariance set.

Take the unit skew direction supported on an oriented orthonormal plane u,v with entry +1 at (u,v). Place these two Majoranas last in the word order. The derivative vanishes unless both occur. For a word Y c(u)c(v), the derivative pairs the last two environmental factors, with positive pairing sign. Moving this pair past any other factors gives even permutation sign. All other terms are exactly those for the restriction of the current output to the remaining directions and R. Thus the derivative on this word is -i times the expectation of Y. This reasoning applies in any orthogonal basis, as follows also by expanding alternating Clifford words under basis changes.

Represent the plane by the last tensor factor, with its two Majoranas carrying the same parity string of the earlier factors. Their product acts only on the last factor. Set Z=i c(u)c(v), with eigenvalues ±1 there. The derivative just computed is

    rho_rest tensor Z/2

with ordinary matrix trace on the last factor. It has norm one. This remains true if the signal has odd moments. Decompose D orthogonally into oriented planes with positive weights d_j. On the physical line segment the derivative norm is at most sum_j d_j=||D||_1/2 by linearity. Integration gives MS1. For a single plane, the complementary restriction is constant throughout, so the difference is exactly d_1 rho_rest tensor Z/2. Measuring Z attains d=d_1/2 independently of the reference. If G'-G changes only the normal complex block, each complex eigenvalue difference of the compressed normal block in a complex-linear capture contributes twice its absolute value in each of two real singular slots. This recovers ES1.

## MS2 · NO-GO · Two omissions

On two complex modes take the normalized even vectors (|00> ± |11>)/sqrt(2). Each is a Bogoliubov vacuum since the operators (a_1 ∓ a_2*)/sqrt(2) and (a_2 ± a_1*)/sqrt(2) satisfy CAR and annihilate it, with |11>=a_1* a_2* |00>. Both normal occupation matrices are I/2. The pure states are orthogonal. All number-conserving effects see the same diagonal mixture, whereas their pairing signs differ. Ordinary occupation data alone cannot replace D for paired outputs.

Conversely uniform mixtures on the even and odd two-mode occupation strings have identical complete Majorana covariance zero, with disjoint parity outcomes. Their fourth moments differ. Thus dropping Gaussianity of the bath invalidates a covariance-only estimate even under charge conservation. These are controls on scope.

## Next dependence

The optimal bilinear Z for rank two can mix particles and holes. Determine the exact cost of a detector forced to use charge-preserving modes, and the criterion for k simultaneous counters to retain the full sign. Whether the two inputs arise from an electronic source with matched resources must be tested separately.
