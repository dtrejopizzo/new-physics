# Finite-population solution for coherent two-branch storage
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1849C–E](../phase-1849-coherent-invariant/INVARIANT.md). Reopen 1849-4,5 by retaining separate common-mode intensities rather than just limiting fidelity. Use [1845A](../phase-1845-shared-spectrum/SHARED.md) squared pointer cost for a single classical record.

## FF1850A · PROVED · Exact reduction to three intensities
Keep 0<r≤1/16, q=1−2r, v=1−r, 0≤λ≤1, a=(1+λ)/2, b=1−a, c=|cos φ|. Write P=diag(a,b). The stored reference is qP ⊕ rI. The two velocity upper blocks are v P M_j/2 with

    M₁=diag(1,exp(−iφ)),    M₂=[[0,1],[exp(iφ),0]].

For a nonnegative triple (S,T,D) set

    N=a² S+b² T+2ab c √(ST),     m=q(aS+bT)+rD,
    f(S,T,D)=max_{0≤t≤1} [√2 v t √(DN) − t² m].

Here S,T are common intensities and D rare intensity. At m>0 choose t=min(1,v√(DN/2)/m). At zero take t=0. Then the optimal worst squared error is

    J²=v−max Σ_i f(S_i,T_i,D_i),    Σ_i (S_i,T_i,D_i)=(1,1,2).

Three triples suffice. Each gives four effects. This is a finite-population formula, not a small-r expansion.

Proof. For a rank-one effect vector (u,z) with |u₁|²=S, |u₂|²=T and ||z||²=D, the two real linear coefficients are v Re⟨u,PM_j z⟩. Their Euclidean norm is bounded by v√(DN), since for every real unit direction n,

    ||(n₁M₁+n₂M₂)* P u||²
      = a²S+b²T+4ab n₁ n₂ cos φ Re(conj(u₁)u₂) ≤ N.

The average improvement over zero reporting for report vector h is its dot product with the coefficients minus m||h||²/2. Setting ||h||=√2 t gives f as an upper bound, including the range constraint. The maximum risk dominates the average. Finite rounding and rank-one refinement with unchanged reports suffice for arbitrary POVMs. Completeness fixes the three sums.

For attainability put η=sign(cos φ), with value one at zero. For s=±1 take u_s=(√S,sη√T), n_s=(1,s)/√2. Set z_s proportional to (M₁+s M₂)* P u_s/√2 with norm √D. Its direction has components proportional to (A,s conj(A)) where A=a√S+bη exp(−iφ)√T. For N=0 use (1,s)/√2 as direction. Use four effects from vectors

    (ε u_s,z_s)/2,     ε,s=±1,

and report ε t (1,s). The sum of effects is diag(S,T,D/2,D/2), because the ε sum cancels cross blocks and the s sum cancels internal off-diagonals. For N D positive the coefficient vector before scaling is parallel to ε n_s by saturation of the norm bound, with magnitude v√(DN). Hence the average gain f is attained with equal coordinate gains. At zero gain take zero reports. At b=0 one may retain the null coordinate for the construction and compress away afterwards. The measurement is single-copy and does not need the unknown answer.

## FF1850B · PROVED · Three-variable dual and finite certificate
The same maximal gain is the minimum of α+β+2γ over nonnegative α,β,γ satisfying for every 0≤y≤1

    M(y)=(γ+ry)(diag(α,β)+qyP) − (v²/2)y K ≥ 0,
    K=[[a²,ab c],[ab c,b²]].

Indeed f is continuous, homogeneous of degree one and bounded on the unit simplex. Divide each triple by its sum and give it weight equal to that sum divided by four. Maximizing the average of f at the fixed interior barycenter (1,1,2)/4 takes the upper concave envelope. Compactness of the graph hull gives attainment. A supporting affine majorant exists at this relative interior point, and can be written αS+βT+γD on the simplex. Values on vertices force nonnegative prices. The contact points lie in a plane, so Carathéodory there needs at most three. This proves the size claim and equality of primal and dual.

To check domination fix y=t²>0 and maximize over √D. Completing its square leaves the displayed matrix test on (√S,√T). Nonpositive off-diagonals make testing the positive quadrant equivalent to positive semidefiniteness by taking absolute values. At zero use continuity and the separate nonnegative price constraints. The two diagonal quadratics and the determinant of degree at most four need only be checked at endpoints and real interior critical points, with constant polynomials tested once. For an exact certificate one supplies feasible prices and a primal decomposition of matching value. The formula itself does not depend on finding numerical roots.

## FF1850C · PROVED · Criterion for the single triple
Write C=a²+b²+2ab c, k₁=a²+ab c, k₂=b²+ab c. At (1,1,2) the report amplitude is v√C<1 and the gain is v² C. This triple is optimal iff the following prices are feasible in B:

    α=v²(k₁−q C a),   β=v²(k₂−q C b),   γ=v² q C/2.

Indeed they are the gradient of f there, and any touching homogeneous majorant must have that gradient. Conversely their objective is v² C. This only characterizes this particular four-effect construction.

For a direct test let h=y/(v² C)−1, w=ab λ(1−c), and L=[[1,−1],[−1,1]]. The matrix in B divided by v⁴ C/2 becomes

    (1+h)ab c L + q h diag(−w,w) + 2rq C h² P.

Its trace is nonnegative for h≥−1. Its determinant is h² times

    B(h)=2rq C ab c(1+h) − q² w² + 2r q² C w λ h + 4r² q² C² ab h².

Hence nonnegative prices and a single quadratic minimum on [−1,1/(v² C)−1] decide the test. A negative price alone excludes this optimum. In particular for any fixed 0<λ<1 and c<1, β/v²=−w+2r C b becomes negative for small enough r. Simply using the limiting scalar at positive r would miss this change.

## FF1850D · PROVED · Closed solution for c≥1/2
Post-design refinement. If b=0 the full triple is optimal by C directly. Otherwise define

    r_* = a λ(1−c)/(2C).

For r≥r_* the full triple is optimal and J²=v−v²C. Indeed α/v²=w+2r C a, β/v²=−w+2r C b. The sign test on β is exactly r≥r_*. The derivative of B at −1 is 2rq C ab times c+qλ²(1−c)−4rq C, strictly positive since c≥1/2, r≤1/16 and C≤1. Convexity and the nonnegative price test at y=0 then imply B≥0.

For 0<r<r_* use one triple (1,z²,2) plus the unused common direction (0,1−z²,0). Here z is the positive root of

    ac(qa+2r) + [b(qa+2r)−qa²] z − qab c z² = 0.

Write U=a+bz², m=qU+2r, N=a²+2abc z+b²z². Then exactly

    J²=v−v² N/m.

Proof. The polynomial is the derivative sign of N/m after removing positive factors. It has one positive root, is negative at 1 by the price β of C and positive at c since its value there is c[2r+qab(1−c²)]. Thus c<z<1. At the root,

    N/m=(b+ac/z)/q = a(a+bc z)/(qa+2r) ≤ U ≤ m.

The second identity follows by subtracting the second-coordinate stationarity equation times z² from the numerator. Hence the report amplitude v√N/m is strictly below one.

Use prices from the gradient at (1,z²,2), namely β=0,

    γ=v² N qU/(2m²),       α=v² N/m − 2γ >0.

They support that triple to first order and vanish on the spare direction. To verify global feasibility, M₂₂(y)=y[q b(γ+ry)−v² b²/2] is positive for y>0 since q² U N/m²>b. The last inequality reduces via the root equation to q U ac/z>2rb, true from U≥a≥1/2, c≥1/2, z≤1 and the parameter ranges.

The determinant polynomial has root zero and a double root at y₀=v²N/m². Indeed the dual slack minimized over √D at common vector (1,z) is its quadratic form in M(y) divided by γ+ry. At y₀ the maximizing √D equals √2 by the formula for γ. The slack and its first derivatives in the common vector and y vanish there by the gradient prices and optimal report amplitude. Hence M(y₀)(1,z)ᵀ=0 and the derivative of the determinant vanishes by the adjugate formula. Its quartic leading coefficient is r²q²ab>0 and its derivative at zero is M₁₁(0) times the positive derivative of M₂₂ there. Thus it factors as y(y−y₀)² times a linear function with positive slope and positive intercept. Positivity of the second diagonal gives the matrix test, including at zero by continuity. The matching decomposition proves optimality. The unused direction needs only one zero-report effect.

## FF1850E · PROVED · Checks and scope
Take λ=1/8, |cos φ|=1/2. Then C=193/256 and r_*=9/386. At r=1/16 the exact squared noise is 18015/65536. At r=1/64 the price β of the full triple is negative and D's interior root gives a strict gain (the derivative at one is negative). At the switch z=1 and both formulas agree.

At λ=0 the full triple works for every c. In C the term w vanishes and B is nonnegative, giving v−v²(1+c)/2 as in 1847. At c=1 this same test yields v−v² for all λ. At c=0 the optimization is the perpendicular problem already solved by [1848B](../phase-1848-coherent-branches/COHERENCE.md). The two variational descriptions have identical admissible readout tasks, including the visibility endpoints. For 0<c<1/2 A–C still solve the problem by finite optimization, without a complete analytic classification of active effects.

The coefficients have an intrinsic interpretation within this channel family. The common and rare output sectors are the images of the common input and the rare pair, not a diagonalization chosen at random. The common conditional state's eigenvalues give a,b. For ab>0 the half trace norm of Z from [1849C](../phase-1849-coherent-invariant/INVARIANT.md) gives d and hence c²=(d²−λ²)/(4ab). When b=0 the answer is independent of c. Thus r, the common spectrum and the circular-link invariant suffice at finite population here. No sufficiency assertion for arbitrary pairs of velocity matrices is implied.

## FF1850F · NUMERICAL · Exact certificate replay
[Code](checks/frontier.py) and [output](experiments/frontier.txt) check E and a separate interior case a=3/4, c=1/2, r=3/70. Here z=3/4 and the exact squared risk is 737/3584. Five distinct rational evaluations check the quartic identity since both sides have degree at most four. The positive linear factor and matrix kernel are checked separately. These examples do not replace the general argument.
