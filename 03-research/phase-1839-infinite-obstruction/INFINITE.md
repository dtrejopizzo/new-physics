# A discontinuity of uniform recovery
## Record check
[Design](DESIGN.md), [search](bibliography/), [1837](../phase-1837-free-return/DRIFT.md), [1838](../phase-1838-reference-transfer/TRANSFER.md). Reopen 1838-6 without assuming a centralizing state. No need for a trace on the score algebra.

## IO1839A · PROVED · A single sequence with pointwise convergence
Use 1838A's fixed finite generating symmetries H_j of A inside M, faithful normal s, centered exponential tangents and summed stored SLD loss δ. Use 1837's moduli b,f,e,j for pointwise contractions, free common return, stationary common return and pointwise projection-to-effect error. For any mutually orthogonal projections p_n in A, take B=M and storage adjoint

    L_n(x)=p_n x p_n+(1−p_n)x(1−p_n).

This is normal unital CP and its output reference is faithful. For every fixed bounded x,

    ||x−L_n(x)||_s ≤ ||x|| √s(p_n) + √s(x* p_n x) → 0.

No traciality is needed. Use the identity

    x−L_n(x)=(1−2p_n)[x,p_n].

The left multiplier is unitary. Both squared terms on the right of the bound are summable by orthogonality and normality. In 1838A test with y=L_n(H_j). As y and its square are fixed, the residual is exactly ||H_j−y||_s². Hence

    Σ_n δ(L_n) ≤ 4m

for m generators. The identity return is free and works pointwise, uniformly on any norm-compact target set by operator norm contractivity. It need not preserve s.

## IO1839B · NO-GO · An infinite unit prevents uniform recovery
Suppose A contains an isometry w with r=1−ww* nonzero, the definition of an infinite unit. The projections p_n=w^n r (w*)^n for n≥1 are orthogonal to r and each other since rw=0. Put q_n=r and v_n=w^n r. More generally any partial isometries with initial q_n orthogonal to final p_n work below. Set

    U_n = v_n+v_n*+1−p_n−q_n,     F_n=(1+U_n)/2.

These are respectively a symmetry and a projection. For any contraction y, p_n L_n(y)=p_n y p_n, whereas p_n U_n=v_n. Left compression in the reference Hilbert space therefore gives

    ||U_n−L_n(y)||_s ≥ √s(q_n)−√s(p_n).

For a stored effect y apply this to 2y−1 to get half this bound for F_n. No cross term was dropped by assuming a tracial state. Thus for every t>0, b(t), f(t), e(t) are at least √s(r)>0 and j(t) at least √s(r)/2. An infinite unit rules out even separate recovery uniformly over the projection lattice. Infinite dimension alone does not suffice, as the finite tracial product of 1835D illustrates.

## IO1839C · PROVED · Maximal obstruction for properly infinite units
If the unit contains two orthogonal copies of itself, take isometries a,b with orthogonal ranges. The isometries u_n=a^n b have mutually orthogonal ranges p_n. Now use q_n=1−p_n and v_n=u_n q_n. Its final projection is a subprojection of p_n, so in B's symmetry formula replace the final projection by v_n v_n*, leaving the pinching projection unchanged. Then p_n U_n=v_n+(p_n−v_n v_n*). The summands have orthogonal ranges, giving ||p_n U_n Ω_s||≥√s(q_n). Thus the same lower bound tends to one. The stationary return x↦s(x)1 has squared error s(x*x)−|s(x)|²≤1 on contractions. The effect 1/2 always works within 1/2. Consequently for every t>0,

    b(t)=f(t)=e(t)=1,                 j(t)=1/2.

For completeness this covers every type III factor here. Take the isometry w of B and its nonzero defect r. In a factor every nonzero projection f contains a nonzero subprojection equivalent to a subprojection of r, by polar decomposition of a nonzero f x r (the central support of r is one since the join of its unitary conjugates is central and nonzero). A maximal orthogonal family of such subprojections exhausts the unit and is countable by faithfulness of s. Transport the corresponding subprojections of r into distinct even copies w^(2n) r (w*)^(2n), and separately into odd copies. Strong sums of the partial isometries with orthogonal initial and final projections give the required two isometries. This also proves the assertion for any infinite factor with a faithful normal state.

## IO1839D · PROVED · Exact zero can be different
At δ=0 restrict B to the support of σ=sL (compression preserves L by Schwarz). For each H, 1838B gives contractions y_n=y_n* with residual tending to zero. In a normal Stinespring representation a subnet converges ultraweakly in B to y, so π(y)VΩ_s=VHΩ_s by weak convergence. The positive residual operator in M vanishes by faithfulness, hence π(y)V=VH. Thus y lies in the multiplicative domain of L and maps to H. This domain is a von Neumann algebra by the reducing projection criterion, and L is injective on it by faithfulness of σ. Its normal faithful representation has von Neumann image and normal inverse on that image (equivalently use ultraweak compactness of the unit ball and Kaplansky density). Restriction gives a normal unital homomorphic lift J of A.

Therefore b(0)=j(0)=0. If an s-preserving normal expectation E:M→A exists, JE is a stationary return, so f(0)=e(0)=0. A supported return can be extended by a scalar state on the discarded corner. Conversely e(0)=0 requires that expectation by 1838D. In particular for M=A properly infinite the jump from zero to the maximum occurs for arbitrarily small positive budgets. This is a supremum over channels, not a claim that every noisy channel loses all observables.

## IO1839E · PROVED · Fixed targets under arbitrary channels
Post-design strengthening of A. For any sequence of channels with δ→0, every fixed contraction x of A has pointwise contraction error tending to zero. Indeed the bounded self-adjoint output replacements y_{jn} from 1838B have

    π_n(y_{jn})V_n η − V_n H_j η → 0

in norm for each fixed input vector η. This follows directly from the two resolvents in 1838B. By telescoping with bounded left factors this intertwining holds for every fixed star polynomial evaluated on the tuples. Such evaluations have a uniform operator bound given by the sum of absolute coefficients for that polynomial.

To constrain the output norm, replace a polynomial value b by b f(b*b), f(t)=1/max(1,√t). This is a contraction. Uniform polynomial approximation on the fixed bounded spectral interval preserves intertwining by the triangle inequality. If the input polynomial value already has norm ≤1, it is unchanged. Kaplansky density for the generated C*-algebra followed by norm approximation and rescaling allows such input polynomial values arbitrarily near x on Ω_s. Compression by V_n* proves the claim. For a fixed projection use self-adjoint polynomials and continuous clipping to [0,1] to obtain effects. The same reasoning applies to any fixed effect.

Distance to a set in the reference norm is 1-Lipschitz in the target. Finite nets thus give uniform convergence on every totally bounded target subset in that norm, even when it is not operator-norm compact. This gives independent target-by-target approximants. It does not construct a common positive decoder on those targets.

## IO1839F · PROVED · Consequence for stationary recovery
Use the standard finite von Neumann algebra trace theorem (a finite algebra has a faithful normal center-valued trace, hence here a faithful normal scalar trace by composition with the faithful state on its center). With this standard structural input, uniform stationary RMS tending to zero is equivalent to all three conditions:

1. A is finite in the sense of having no proper isometry.
2. There is a normal s-preserving expectation E onto A.
3. A has the tracial rigidity criterion of [1835C](../phase-1835-recovery-rigidity/RIGIDITY.md) for a faithful normal trace.

Indeed B and D force the first two. Given them, for any such trace τ the state τE is faithful normal and centralizes A. Apply [1838F](../phase-1838-reference-transfer/TRANSFER.md) for necessity and sufficiency of the third. In particular the ambient algebra may be type III, but the generated algebra must be finite for this uniform guarantee. This statement concerns the fixed-generator SLD loss, with no inference for a stronger loss probing all modular translates.
