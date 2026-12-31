# OPEN · Intermediate balanced compressions

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [1825](../phase-1825-pooling-window/FINAL-MEMO.md) by computing its local relaxation rather than taking the projector limit. Rectangle endpoints and six-copy stress test were chosen after exploration. Priority OPEN.

## BM1826A · PROVED · Sharpened relaxation

Keep PW1825 at η=4/5 with the normalized two-axis trace average J, and use its notation. For each donor split all lowering tests into three groups. C sends an intact pair to a single in the opposite branch, D sends it to a single in its own branch, V sends a single to vacuum. In the penalty of PW1825B replace 4 by α=43/25 for C and β=71/25 for D and V. Indeed in off-copy terms a C transition cannot be reversed by any of these terms: a single in the wrong branch cannot be restored to the original pair by adding one orbital. For each fixed input and output of this type the donor matrix element and recipient index are determined. The Hermitian discount of PW1825A therefore applies entry by entry, orthogonally to all other tests. For the remaining transitions use the original unprojected cost β. All local terms use the real adjoint as before.

For eigenvectors u_j of Q and eigenvalues q_j<1 the resulting directional upper bound in units 2h equals

    max_T [2⟨L,T⟩ − ||T||² − Σ_j q_j/(1−q_j) Σ_g ||(D_{u_j}T)_g||²/β_g] / (2h),

where g runs over C,D,V and T is local Hermitian and number preserving on supported columns. To see this, use the eigenbasis in the infimum (unitary recombination of tests preserves each group norm). Write the squared residual as the maximum of twice its real pairing with T minus ||T||². Completing the squares in the tests gives the expression. Equality of the two quadratic optima follows by choosing each test equal to its maximizing T's derivative component divided by β_g(1−q_j), which solves both stationarity equations. Zero eigenvalues need no test. For eigenvalue one impose D_u T=0 by finite-dimensional Lagrange multipliers on the independent constraints. This proves monotonic decrease in each eigenvalue for fixed eigenbasis. It is a relaxation of the physical problem.

For scalar Q=tI the expression is β_C(1−t)/(2t+β_C(1−t)). In fact the derivative of the score has only C components and the sum of their adjoint images is twice L by the two ways of removing an orbital from each swapped pair. Thus the maximizer is the stated multiple of L. In contrast the original coefficient 4 gives 2/3 at t=1/2, above 5/9 even though the sharpened ceiling is 43/93 there. This already falsifies using the original local relaxation as an exact law.

## BM1826B · PROVED · Symmetry reduction

Consider blocks with A=B proportional to identity with the same scalar and cross block proportional to a unitary. Independent branch basis changes rotate the two score axes and preserve their summed quadratic optimum. Thus take eigenvalues x≥y on the plus and minus planes spanned by (e_i±f_i)/√2 respectively, i=1,2. Here x,y denote eigenvalues, not disk coordinates. Evaluate the real and imaginary scores separately in that basis.

The maximizer can be averaged over simultaneous SU(2) rotations of the indices in both branches, over branch exchange with the score sign, and over complex conjugation with the score sign. The quadratic costs are invariant and the objective concave. On singles, commutation with diagonal rotations and the signed index swap forces every two-by-two block to be scalar. On supported inputs A₀=e₁∧e₂ and B₀=f₁∧f₂ the only additional invariant output is C₀=e₁∧f₂−e₂∧f₁: diagonal rotations remove equal-index mixed terms and the signed swap fixes the relative minus. C₀ is unchanged by branch exchange.

For the real score let the pair columns be a A₀+b B₀+c C₀ and its exchange, the single block diagonal d and off-diagonal e on matched indices, and vacuum f. For the imaginary score take i times the first column with a=0, and minus its exchange for the second. On singles map e_i to i e f_i and f_i to −i e e_i (i as a multiplier denotes the imaginary unit). Set d=f=0. All parameters are real. In both cases the objective is 2b minus

    b² + 2c² + e²/2 + a² + d²/2 + f²/16
    + Σ_{s=±1} q_s/(1−q_s) [
        (d−a−s c)²/β + (e−s b−c)²/α + (f−d−s e)²/(4β) ],

where q_+=x, q_−=y. Indeed annihilating the plus or minus orbital in A₀ leaves the other e orbital with amplitude ±1/√2. In C₀ it leaves the corresponding f plus s times e with that same factor. Subtracting the two orders yields the first two squares, and exchange gives equal squared contributions from B₀. On singles the vacuum commutator gives the last square with weight 1/4. The central weights in units h are 1, 1/4 and 1/8 on intact words, singles and vacuum respectively. The strictly positive base quadratic gives a unique solution with optimum equal to the maximizing b.

## BM1826C · NUMERICAL · Exclusion outside a strip

[Exact replay](checks/local.py) and [output](experiments/local.txt). For the average F of the two optima the certificate proves

    F ≤ (5/9)(2−x−y)

outside the closed rectangle 3/5≤x≤31/32, 0≤y≤1/8 in the ordered triangle. The right side is 5/18 times retained trace. Summing excludes any strict physical advantage if all blocks have the stated symmetry and avoid this rectangle.

The code solves both rational linear systems by positive-pivot elimination. On a square use its lower corner for F and upper corner for the affine target. Interchange x,y by a branch sign if necessary. Squares above the diagonal are covered by reflection including their touching corners. Near (1,1) use the direct test F_j=C_j/(2q_j) in the eigenbasis, C_j=D_{u_j}L. The local residual vanishes by A, each squared test numerator has norm h and the normalized penalty is α[(1−x)/x+(1−y)/y]/4. This suffices when y≥4/5, including exact unit eigenvalues. All other squares split into four unless inside the exception rectangle. The run terminates with 396 monotone comparisons, four corner certificates, sixteen reflected leaves and fourteen exception leaves. No sampled interpolation is used.

## BM1826D · NO-GO · Local certificate insufficiency on a realizable plane

On five copies form the missed subspace of the two plus orbitals repeated with all zero-sum copy amplitudes. The missed projector is (I−11*/5) tensor the plus projection, with 1 the all-ones vector. Omit a sixth copy completely. The total missed rank is 8+4=12, exactly half. This requires only a passive unitary on the accessible chiral packet modes. Each first block has x=4/5,y=0. The maximizing b values from B are 169453/231553 and 22953/35053. The sixth block costs zero in the relaxation. The relaxed average is 28136680045/48699763854, strictly above 5/9. This is not an achieved information value. It proves that even the sharpened relaxation alone cannot certify the conjectured universal ceiling.

## Next decision

OPEN. Compute the physical score trace for the retained ten minus modes and two common plus modes, preserving the joint fermionic signs. Determine whether consistency between donors eliminates the excess. Neither the balanced class nor general pooling is resolved.
