# Orient the random endpoint toward higher occupation
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [RR2465](../phase-2465-random-rows/LAW.md) at its split-noise step. All constants may depend on the fixed band count.

## OB2466A · CONDITIONAL · Class
Keep RR2465 including its decomposable pair envelope. Replace the marginal bound by this hypothesis: eigenvalues of R above 1/m lie in at most K intervals [t,2t] of unknown locations, with fixed known K. Arbitrary multiplicities and orientations are allowed. Include also the case of R≤4I/m by allowing K≥2. This permits macroscopic single occupation when r vanishes. The previous bound does not imply this scale-count hypothesis.

## OB2466B · PROVED · Learn bands
On independent first-batch data fit R to operator error 1/m with exponentially small failure in m. Use SS2463C's single-orbital polarization on the whole clique. Trace ≤2 gives quadratic variance O(m), so the median net error is O(m/√N)=o(1/m) as N grows faster than m⁴. Group fitted eigenvalues below 4/m together and use dyadic bins thereafter. Ordered eigenvalues move by at most 1/m by the variational principle. Each occupied high bin therefore meets a broadened true interval [t−1/m,2t+1/m] with t≥3/(2m), spanning at most four bins. Cap the count at 4K+1 and return zero on overflow.

Conditional on success write P_i for these projectors in descending order, k_i their ranks and b_i their upper edges plus 1/m. Then R compressed to band i has norm ≤b_i and k_i b_i≤C by trace and the eigenvalue error (also for the bottom bin). The combined span of any bands i≤j has compressed norm ≤b_i by the same operator estimate. No eigengap assumption occurs.

## OB2466C · PROVED · A cross-band small-ball estimate
Use independent complex Haar centers a as in RR2465, with contraction X conjugate(a) in column coordinates for the skew coefficient matrix X of x. Its squared Frobenius norm is 2r. For r>0 some i≤j satisfies ‖P_j X conjugate(P_i)‖_F²≥c r by skew symmetry and bounded band count. Put u=X conjugate(a), v=X conjugate(P_i a). For this fixed pair the real part of ⟨P_j u,P_j v⟩ is a Hermitian quadratic form in conjugate(a) with matrix H, trace ≥c r and trace norm ≤2r by the Frobenius product inequality. Thus for 0<t≤1,
    Pr(m |⟨P_j u,P_j v⟩| < t r) ≤ C t^(1/4).
Indeed write the Haar direction as a normalized complex Gaussian. Its squared length exceeds m/√t with probability at most √t. The unnormalized real form divided by r is a sum of independent mean-one exponentials weighted by eigenvalues of H/r. If one absolute weight exceeds t^(1/4), conditioning on the others bounds the probability of an interval of length 2√t by 2t^(1/4). Otherwise variance is ≤2t^(1/4) and Chebyshev applies around the mean ≥c, enlarging constants at large t. This argument allows cancellation between bands.

## OB2466D · PROVED · Stable projected row
For analysis choose the best of 64 independent centers by the following quality. For a center let
    W=1+m a*Ra + m(‖u‖²+‖v‖²)/r + m‖P_i a‖²/k_i,
    Z=min(1,m |⟨P_j u,P_j v⟩|/r,1/W).
The expectation of W is bounded by trace and isotropy. By C the largest Z, denoted z, has lower tail ≤min(1,(C t^(1/4))^64). Negative moments through order 10 are uniformly bounded by integration. The algorithm keeps all centers and all ordered band pairs, so this selection uses no signal oracle.

For that center use RR2465C's row estimate yy* (rank at most one) for uu*, in the complement of a. Its operator error is ≤C ε/(m√z) off exponentially rare events by W. Thus after phase alignment ‖y−u‖²≤C ε/(m√z) by RD2417C. Consequently
    |⟨P_j y,P_j v⟩| ≥ z r/(2m)
provided r≥C' ε z^(−4), by Cauchy and ‖v‖²≤r/(mz). On this event ‖y‖²≤C r/(mz). Normalize the wedge of P_i a and P_j y. Before normalization its pairing contraction has modulus |⟨P_j y,P_j v⟩| by skew symmetry, so it is nonzero. Its squared norm is at most C k_i r/(m² z²). The normalized wedge h therefore has A=|h*x|²≥c z⁴ r/k_i. Even near parallelism is harmless since orthonormalization stays inside the same band sum. Discard zero wedges.

## OB2466E · PROVED · Charged lift
Use RR2465D on all candidate wedges in batch two, at constant fractions. Their generation uses only independent band and row fits from batch one. Both orbitals in an orthonormal realization of the good wedge have occupation ≤b_i≤C/k_i. Thus the raw coincidence probability averaged over the fresh random wedge and phases is O(A+1/L+1/(m k_i)) by the pair envelope and split products. The conditional expected missed mass is bounded by
    C D²/N [1+1/(m z⁴ r)]
using k_i≤m. When r≥C' ε z^(−4) this is O(ε) by the two balances in RR2465D. Otherwise charge r≤C' ε z^(−4), integrable by D. First-batch failures cost exponentially little after clipping. Independent validation as in RR2465E applies since the number of retained columns is bounded independently of m.

## OB2466F · PROVED · Consequence
The combined two-batch order of RR2465F persists: its sign family has clique marginal norm ≤4/m, giving the converse. For example a mixture of vacuum and a single occupied orbital with fixed positive weight obeys A at r=0 while violating the earlier marginal bound for large m. Adding a sufficiently small coherent clique pair on orthogonal modes with pair mass twice its squared amplitude preserves positivity when the remaining vacuum mass is ≥1/2. This yields nonzero examples by keeping the pair mass below 1/m and choosing an early coordinate. Arbitrary numbers of occupied scales and concentrated unrelated pair populations remain open.

## OB2466G · NUMERICAL · Checks
[Controls](checks/control.py) check orientations, bin counts and powers. No continuous anti-concentration claim relies on the grids.
