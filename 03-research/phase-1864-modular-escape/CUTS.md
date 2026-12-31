# A fixed-width countermodel and a missing spectral cut condition
## Record check
[Design](DESIGN.md), [sources](bibliography/), [ME1864A](ESCAPE.md), [ME1864G–I](WEIGHTS.md). Separate the regular identities from the stronger assumption that loss approaches 12/5. All examples below have M=5, L=1, T=6. The countermodel is for the identities only.

## ME1864J · PROVED · Realizing prescribed weights
Use ordinary matrices and density notation for functionals as in MD1863B. Given a symmetry S and any positive trace-one H, set

    Y=(9H+5SHS)/56,   B_j=3I±S,   ω_j=B_j Y B_j.

Then Tr Y=1/4, 9Y−5SYS=H and ω₁−ω₂=6(SY+YS). When Y is invertible this last difference is strictly positive on the positive subspace of S and strictly negative on its complement, with no cross terms. Thus S is the classifier symmetry, the correct and incorrect masses are 4 and 1, and the allocation contacts Y₁=Y₂=Y are exact. Also

    W=9Y+5SYS=(106H+90SHS)/56.

Prescribe any faithful common density P before normalization, and any strictly positive matrices ν_j of combined trace one. Take A_j=√ω_j and choose bottom densities by

    Q_j⁻¹=A_j⁻¹ P^(−1/2) ν_j P^(−1/2) A_j⁻¹.

Normalize all three blocks by their combined trace. Use upper score blocks A_j times the normalized Q_j inverse square root and the usual symmetrized velocities. The graph vector P^(1/2) A_j Q_j^(−1/2) has left density ν_j, unaffected by the common normalization. The finite faithful model therefore has the prescribed budgets for every choice, including arbitrarily small eigenvalues. This construction controls the individual masses, not the mixed graph equation.

## ME1864K · NO-GO · The regular equations alone cannot give the comparison
Work on four coordinates split into two pairs. Let J=diag(1,−1), V the real Hadamard matrix with rows (1,1),(1,−1) divided by √2, c=1/2 and b=√(1−c²). Use

    H=diag(0,0,1/2,1/2),
    S=[[cJ, bV],[bV*,−cV*JV]].

Multiplication gives S²=I. The supports of H and SHS span the space since bV is invertible, so the construction in ME1864J applies. For n≥2 take P_n=diag(exp(kn)) for k=0,1,2,3 and

    ν₁,n=ν₂,n=((1−1/n)H+I/(4n))/2.

Every regular sequence is asymptotically diagonal in norm. Indeed a time π/(|k−l|n) changes the sign of its k,l entry, forcing that entry to tend to zero by uniform continuity. Conversely bounded asymptotically diagonal sequences are regular by a finite prefix argument. The induced flow on the quotient by norm-null sequences is trivial. For Gaussian-smoothed sequences with fixed positive width, any fixed complex translation still kills the off-diagonals by the factor exp(−t(k−l)²n²) times at most exp(O(n)).

The sum H agrees with ν in the limit, and G=−(15SH+6HS)/7 has zero diagonal because V*JV has zero diagonal and H vanishes on the first pair. Hence G agrees with ψ=0 on the regular algebra. Both translated identities in ME1864A hold for every Gaussian test and every fixed complex translate. In fact they hold for every uniformly norm-entire sequence bounded on each fixed horizontal strip, by shifting one unit farther in the direction amplifying each off-diagonal.

For any fixed r,t>0 the filtered classifier x=m_t(S_r) converges in norm to diag(c,−c,0,0) because m_t(0)=1. Thus

    ν(x*x)=ν(xx*)=0,    w(x*x)=w(xx*)=(90/196)c² b²>0

in the limit, since w=W/(7/2). This is a nonvanishing failure of every finite comparison factor on the very squares in G. It requires neither moving test widths nor vanishing flag weights. It does not show that the absolute cost B(x) diverges, or that genuine near optimizers violate the comparison.

## ME1864L · PROVED · A stronger moving test for actual approaching sequences
In the type I setting let p and q be spectral projections of the common density P with spectra respectively above a and below b₀, where 0<b₀<a. For e=√(12/5−C)≤1/100, one has

    ||q K_j p||₁ ≤ 34 e + √(b₀/a) ν_j(1).

Indeed for a contraction x=p x q with both spectral intervals compactly contained in (0,∞), the modular orbit is norm-entire and α_{i/2}(x)=P^(−1/2)x P^(1/2) has norm at most √(b₀/a). Apply MD1863A and take the supremum over the corner. Truncating q away from zero and using trace-class convergence proves the general case. This estimate does not sum errors over individual matrix entries. The same bound holds for the opposite corner of H by Hermiticity after summing the two edges. The analogous bound for q G p follows by subtraction, with 68e and total mass one.

In K take q the first pair, p the last pair, b₀=exp(n), a=exp(2n) before common normalization, with endpoints included. Then q G p=−(15b/14)V has trace norm 15b/7 independent of n. Thus the regular countermodel fails the moving test. In fact if e≤1/100 then 15b/7≤0.68+exp(−n/2), impossible for n≥2. Its exclusion is independent of any finite-size purity estimate. Tensoring the example by an independent spectator preserves this witness by lifting the same test operator through the product modular action.

For arbitrary von Neumann inputs the same reasoning applies to any bounded sequence of norm-entire contractions with ||α_{i/2}(x_n)|| tending to zero. Both K_j(x_n) must vanish on an approaching sequence, regardless of uniform continuity at real times. This larger class of tests is absent from the regular-limit equations.

## What remains
The spectral cut condition is necessary. It has not been shown sufficient for an anchor-independent displacement floor. Next test whether many separated corners can be combined at bounded cost, allowing for the obstruction of ME1864F.

## ME1864M · PROVED · No bounded number of reference bands suffices
Fix an integer m≥1 and a finite width D. In the matrix class of ME1864L assume the log spectrum of the common density is covered by m intervals of length D. Their locations, multiplicities and matrix dimension are free. There is a uniform strictly positive gap below 12/5 on this class. In particular an approaching sequence would require unbounded covering numbers at every fixed width.

Suppose otherwise and take an approaching sequence. Sort covering intervals by left endpoint. By a subsequence each consecutive spacing has a finite limit or tends to infinity. Merge runs with finite limiting spacings into clusters. For sufficiently late indices the resulting finitely many clusters are disjoint, of uniformly bounded log diameter, with adjacent gaps tending to infinity. Ignore empty clusters after passing to a further subsequence. Write p_i for their projections in increasing order and S_{ij}=p_i S p_j. All bounded diagonal-block sequences are regular since one may subtract a scalar from log P separately on each block.

By L, the off-block corners H_{ij} vanish in trace norm in both orientations and G_{ij} vanishes for i<j. Here and below vanishing may be taken along any fixed free ultrafilter on the subsequence. The block diagonal part of H differs from that of ν by a trace norm tending to zero: the signs of the diagonal blocks of the Hermitian difference form a bounded regular sequence, so apply ME1864A. Write h_i=p_i ν p_i≥0. Since the cluster count is fixed, H differs from the direct sum of h_i by a trace norm tending to zero. Hence for i<j,

    ||15 S_{ij} h_j + 6 h_i S_{ij}||₁ → 0.

Pair with S_{ij}* and take the trace. Both contributions are nonnegative, so both Tr h_j S_{ij}* S_{ij} and Tr h_i S_{ij} S_{ij}* tend to zero. Summing the finitely many terms gives

    R=Σ p_i S p_i,     ν((S−R)²) → 0.

To justify the last formula with possible off-diagonal entries of ν, apply vector Schwarz to the finite sum of off-block terms, each with squared ν-norm computed from its own diagonal h_j. In particular ν(R²)→1.

For any regular contraction sequence x, H(xS) and H(Sx) can now be replaced in the ultralimit by H(xR) and H(Rx). Indeed use the trace-norm approximation of H by the positive block diagonal state with blocks h_i, and Schwarz for this state. Thus on the regular algebra G=−(15RH+6HR)/7 with H an invariant state and R a self-adjoint contraction satisfying H(R²)=1. Apply the shifted Gaussian proof of MD1863B to R. The correlation measure has mass one, forcing 1≥2√90/7 as the width tends to zero. This contradiction proves the assertion without any requirement that the number of eigenvalues inside a cluster be bounded.

The argument does not give a uniform margin as m or D grows. It excludes arbitrary multiplicity with a fixed number of separated bands, a regime in which neither a dimension cap nor a common spectral condition number is available.
