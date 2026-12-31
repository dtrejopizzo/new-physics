# CLOSED · Exact gap test for a reciprocal Jordan cycle
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1439-3](../phase-1439-recurrent-recovery/) and [1440-3](../phase-1440-stationary-obstruction/). All traces below are ordinary operator traces on the representation Hilbert space, unless explicitly identified as the finite group trace.

## JG1441A · PROVED · From gaplessness to a central state
Let A,B be bounded strictly positive operators with bounded inverses. On bounded operators and Hilbert–Schmidt operators set V=J_B^(−1/2), S=V J_A⁻¹ V as in 1439. Suppose Sl=l with cI≤l≤CI for positive constants. The Hilbert–Schmidt norm of S as a map is at most one. It equals one precisely when there exists a state on all bounded operators centralizing C*(I,A,B), possibly singular.

For the contraction, use the positive self-adjoint Hilbert operator S. For finite rank self-adjoint X, order comparison with l bounds ||S^n X||∞ uniformly. Thus |Tr(X S^n X)| stays bounded, and the spectral measure argument of 1439 A applies by density.

Assume norm one. By the spectral theorem choose Hilbert–Schmidt unit vectors X_j with ||S X_j−X_j||₂ tending to zero. Let Y_j=l^(−1/2) X_j l^(−1/2), and normalize S to the unital map

    Φ(Y)=l^(−1/2) S(l^(1/2) Y l^(1/2)) l^(−1/2).

It preserves the weight Tr(l² ·) on positive trace class inputs by trace duality and Sl=l. The Y_j have Hilbert–Schmidt norms bounded above and away from zero, and Φ(Y_j)−Y_j tends to zero in that norm. Write the left Kraus factors of Φ as

    K(t,s,r)=l^(−1/2) exp(−tB/2) exp(−sA) exp(−rB/2) l^(1/2),

with measure 2 dt ds dr /(π√(tr)) on the positive octant. This is the product of the inverse integrals of 1439 (tr here means t times r). Integrating (Y_j K−K Y_j)(Y_j K−K Y_j)* gives

    Y_j Y_j* − Y_j Φ(Y_j)* − Φ(Y_j) Y_j* + Φ(Y_j Y_j*).

Its weighted trace tends to zero by invariance and Hilbert–Schmidt Cauchy. The weight dominates c² times trace. Hence the integrated squared Hilbert–Schmidt commutator norms vanish in the limit. At each fixed triple, including boundary points, the norms tend to zero: uniform local equicontinuity follows from norm continuity of K and bounded ||Y_j||₂, and every neighborhood has positive measure.

Consequently W_j=l^(1/2)Y_j l^(−1/2), after Hilbert–Schmidt normalization, asymptotically commutes with the two exponentials separately. It commutes asymptotically with A,B by uniform polynomial approximation of log on their exponential spectra. This extends to the generated C*-algebra by multiplication and norm approximation. The states Tr(W_j W_j* ·) have centralizing cluster states, since the trace norm of each commutator with W_j W_j* tends to zero by the product inequality and the corresponding adjoint test.

## JG1441B · PROVED · Converse
Suppose a centralizing state exists. For any finite collection of unitaries in the generated algebra there are positive trace-one matrices ρ (trace class, possibly infinite rank) arbitrarily close in trace norm to their conjugates simultaneously. Indeed normal states approximate the given state weak-star by separation, since vector states already give the spectral supremum on each self-adjoint test. The tuples of differences thus have zero in their weak closure in the finite product of trace classes, and convexity gives norm closure.

For positive Hilbert–Schmidt P,Q let D=P−Q. Pair P²−Q²=PD+DQ with sign D. The result is Tr |D|(P+Q)≥Tr D² by testing in the eigenbasis of D, where each diagonal sum dominates the absolute diagonal difference. Thus ||P−Q||₂²≤||P²−Q²||₁. Apply this to √ρ and its conjugate. Using the two unitaries exp(iαA),exp(iαB) for α small enough that their spectra admit a continuous inverse angle gives Hilbert–Schmidt unit vectors W_j asymptotically commuting with A,B by continuous functional calculus.

Now S(W_j l)−W_j l tends to zero in Hilbert–Schmidt norm. Move W_j through the left exponential factors in the integral and use Sl=l. Dominated convergence holds by strict exponential decay and ||W_j||₂=1. Since ||W_j l||₂≥c, the norm equals one. This completes the equivalence. For the commuting control B=A⁻¹ with A diagonal, matrix units have eigenvalues 4a_i a_j/(a_i+a_j)² including one on every diagonal, as [checked](experiments/local.txt).

## JG1441C · PROVED · Genuine transience in a semifinite representation
Use the actual A,B of 1440 on C⁴ tensor ℓ² of the free group. Then l=Vh is bounded above and bounded away from zero by comparison with V(I)=B^(−1/2), and Sl=l by the reciprocal identities. Any centralizing state must give weight 1/4 to each corner since the polar partial isometries of 1440 A equate their masses. That phase excluded such a state. Therefore ||S||₂→₂<1.

For a rank-one projection d, Z=Σ_{j≥0} S^j d converges in Hilbert–Schmidt norm by the strict gap, hence in operator norm. It is positive, bounded, and Z−SZ=d. Rescale both Z and d by the same positive constant to arrange Z≤l. This proves a nonzero positive defect for a genuine reciprocal cycle with bounded fixed majorant. It also rules out nonzero normal stationary densities for S in this representation, since trace class lies in Hilbert–Schmidt.

The distinction between traces is essential. The record densities h,k are normalized for the finite group trace and obey the affine order there. The fixed l has infinite ordinary trace, and the constructed Z has not been identified with the specific relative block of 1438. This does not settle recurrence with an integrable fixed density in a finite ambient algebra, nor domination of the stationary extension of 1440. Next address the latter before claiming failure of any interior recovery test. All overall gates OPEN.
