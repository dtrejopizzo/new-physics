# Exact joint linear supports and a finite-risk consequence
## Record check
[Design](DESIGN.md), [screen](bibliography/), [continuum reduction](../phase-2026-span-frontier/LAW.md), [previous floor](../phase-2039-parallel-relaxation/LAW.md). The overlap split, trial slopes and integer cuts were selected during analysis. Priority open.

## CS2040A · PROVED · Linear decision problem
Retain PA2039A including arbitrary parallel arms, two counted ports, stationary nuisance box, 100000 fresh trials, θ in [−0.8,0.8] and squared intrinsic phase loss. At fixed phase on the PR2035A path and fixed clocks let v(d) be the four real response coordinates of SF2026B at delay d. One can equivalently use endpoint coordinates by an invertible change in each pair. A linear objective is the sum over ports of a_j t_j+b_j d_j with arbitrary real coefficients, where d_j is the derivative of excess t_j along the path. Let T_j be its Hermitian form on the corresponding coordinate pair padded by zeros to dimension four. Indeed for row c and amplitude cw the two forms are |cw|² and 2 Re(conj(cw) cw'). Each linear combination vanishes on the kernel of w in row space and has at most one positive eigenvalue.
The linear optimum equals
    inf_{Y≥0, Y≥T₁, Y≥T₂} max_{0≤d≤1} v(d)* Y v(d).
To recall the argument, maximize Σ Tr(T_j X_j) over positive matrices with sum below G in the convex hull of v v*. Replacing X_j by its square root sandwiching the positive spectral projection of √X_j T_j √X_j does not lower the value, decreases the matrix and gives rank at most one. The two rows then have a physical dilation by SF2026B. The separating argument of SF2026C gives the displayed dual, including singular hulls. This works for both signs of both derivatives.

## CS2040B · PROVED · Two columns suffice in the dual
Let F=[f₁,f₂] have four-dimensional complex columns with f_j f_j*≥T_j. Let C be positive definite of size two with diagonal ones. The same optimum equals
    inf_{F,C} max_d ‖C^(−1/2) F* v(d)‖².
Indeed FC⁻¹F* dominates each column outer product by Cauchy–Schwarz. Conversely take any feasible Y and replace it by B=Y+εI. Each B^(−1/2)T_j B^(−1/2) has at most one positive eigenvalue, strictly less than one. Write its positive part as u_j u_j*, allowing zero. Put U=[u₁,u₂], F=√B U and C=U*U+diag(1−‖u_j‖²). Then f_j f_j*≥T_j and C is positive definite. Since U*U≤C, FC⁻¹F*≤B. The added objective is at most ε max_d ‖v(d)‖² and tends to zero. This proves equality of infima without assuming invertibility at the optimum. In particular, restricting Y to rank at most two preserves the infimum. The columns in this equality may mix clock blocks. The computation below uses a restricted family and claims no exact numerical minimization.

## CS2040C · PROVED · A common cap with unequal slopes
For a port consider the functional σ d_j−p t_j, σ=±1. In the two endpoint coordinates write the matrix with diagonal x,y and off-diagonal z. Use the PA2039B cap when Re z<0 and |z|>max(x,y). If M_j denotes the endpoint support, then M_j≤|z| and the majorizer has rank at most one, with common phase chosen to factor its off-diagonal. Inflate both supports to any common M≥max M_j by scaling these outer products along their own directions. If M_j=0 the original form is nonpositive and any such direction works. The response factors become √M times
    g_j(a)=α(a)+exp(iφ_j)β(a),
where cos φ_j=Re z_j/|z_j|≤−s for any common certified lower bound s≥0 on the negative cosines. The slopes need not agree. Use the coordinate bounds of PA2039B, q=a², D=q(1−q). They give
    |g_j|² ≤ 1−1.366(1+s)D,
since (α+β)²≤1+0.134D and αβ≥0.75D.

## CS2040D · PROVED · Phase alignment using clock separation
Write a≤b for the two absolute distances to a common delay, reordering only for the scalar bounds. For clock gap at most 0.58 we have b−a≤0.58. For larger gap, 0.58≤a+b≤1.42 by the interval geometry. In the first case define W=α₁β₂+β₁α₂, in the second W=α₁α₂+β₁β₂. Section H proves
    W≤6(D₁+D₂).
Choose a single unit complex factor multiplying conj(g₁)g₂. For close clocks center the phases 0 and φ₂−φ₁ about zero. For distant clocks center the phases φ₂ and −φ₁ about zero, representing them near π before centering. Both selected terms then have real factor at least s, because each φ_j can be represented within arccos s of π. The unselected terms have real factor at least −1. Hence the rotated real overlap is at least
    s−(s/24+6(1+s))(D₁+D₂)
by (α₁+β₁)(α₂+β₂)≥1−(D₁+D₂)/24. This phase depends on the two scores and clock gap but is common to every arm.

## CS2040E · PROVED · Coupled cuts
Take the off-diagonal entry of C with modulus u≤0.11 and phase giving the rotated overlap in the negative cross term of the inverse. Sections B–D imply
    Σ_j (σ_j d_j−p_j t_j) ≤ 2M(1−us)/(1−u²).
Indeed the coefficient of D₁+D₂ in the numerator is nonpositive since 0.22(6+1/24)<1.366. The bound improves on 2M for 0<u<s. It holds for every clock pair and any number of arms. The zero multiplier recovers the independent common cap. Unequal individual cap values can make inflation to M expensive.

## CS2040F · PROVED · Integrating coupled rather than independent bounds
On each PA2039 phase slab form the outer polygon for (t,|d|) with the same single-row supports. For each of four derivative sign pairs, intersect the product of the polygons with one inequality E at a time. For a single cut the only possible vertices are retained product vertices and intersections of the cutting plane with product edges: a point internal to a face of dimension at least two still admits a line segment in that face after a single equality. A product edge varies one port along an edge while fixing the other at a vertex. The cell information is convex by FC2037A, so these checks give a global upper bound. Take the smallest of the certified upper bounds over individual cuts, including the uncut product, then the largest over signs. No joint attainability of the polygon vertices is assumed.
By H the prior-averaged information per trial is below 0.001423205. The conditional score sum and IR2032B integration by parts imply
    worst MSE ≥ 1/(100000·0.001423205+9.87/0.8²) > 0.006339.
This improves the certified floor 0.006254 from PA2039. Both floors concern the same minimax quantity. This is a change in what is proved, not a measured improvement of an apparatus.

## CS2040G · OPEN · Remaining comparison
The direct lower bound is below the priced storage upper bound 0.006669. It leaves the sign unresolved. The exact dual permits nonlocal columns and unbalanced norms. A sharper test should retain these freedoms and the simultaneous intersection of multiple supports, or provide a feasible direct estimator that settles the ordering by other means.

## CS2040H · NUMERICAL · Arithmetic and scope
[Code](checks/control.py), [output](experiments/control.txt). For D bound α≤1−q and β≤q(6−q)/5. On a 200 by 200 closed subdivision of the ordered distance square use the minimum of q(1−q) at interval endpoints. The near case includes all index differences through 117, the far case all index sums from 114 through 284. In the omitted near corners both distances are below 0.1 or both at least 0.9: use respectively W≤1.2(q₁+q₂) or W≤(1−q₁)+(1−q₂). In the omitted far corner one distance is below 0.1 and the other at least 0.9, so W≤1.2q₁+1−q₂. Each gives the required bound directly, also at the corner itself.
Use PA2039's outward arithmetic and integrated cosine weights. Integer slope pairs in thousandths are (15,15),(20,20),(25,25),(30,30),(35,35),(20,25). Skip a cut unless C is certified for each port, round s down and take u=min(0.11,s/2) rounded down. Round the right side up. The nonnegative polygon roof is replaced by the upper convex hull of its outward vertices with vertical sides down to zero. For each crossing enclose the changed two coordinates by adjacent integers and check every corner. Swapping rows with simultaneous derivative reversal preserves information, allowing one edge routine for both ports. The arithmetic asserts positivity of the whole uncut product via its vertices and all extra crossing boxes. The finite list of slopes limits sharpness, not coverage of physical designs.

## Correction · 2026-12-31
RETRACTED — The block-mixing remarks in B and G are false for a form with a positive direction. A component outside its own block would allow cancellation against a positive test vector. See [SD2041A](../phase-2041-seven-delays/LAW.md). The dual equality and numerical certificates stand. Correlation between blocks occurs through C.
