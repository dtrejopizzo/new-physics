# Finite outcome price of a continuum of delayed questions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2012 A–E](../phase-2012-directional-frontier/LAW.md). Count all distinguishable classical outcomes, not unoriented lines. Work on the same Clifford ball with one measured copy. All probabilities and effects below are exact model quantities. No hardware accuracy or novelty claim.

## FD2013A · PROVED · Universal planar obstruction
Let d be minimum contrast, D(v)=Σ p_i |v·z_i| with at most N positive mass outcomes as in 2012A. Write x_N=π/(2N), r_N=x_N cot x_N for N≥2. On any two-dimensional plane parametrize unit directions by angle t modulo π. Then
    mean_circle D ≥ d/r_N.
Indeed for d>0 there are 2≤k≤N distinct knots where nonzero projected scores change sign. In a gap of length l<π the function solves D''=−D. Interpolating its endpoints by the two sine solutions gives integral (D_left+D_right)tan(l/2)≥2d tan(l/2). Convexity and total gap length π yield integral ≥2kd tan(π/(2k)), minimized at k=N by strict convexity through zero. Equality needs N distinct knots, equal gaps and every knot value d. For d=0 the inequality is automatic.

For isotropic access A=aI, averaging over planes gives mean_sphere D≤aκ_m and hence d≤aκ_m r_N, using 2012C. In dimension two this is d≤(a/N)cot x_N. A single outcome always has zero score by centering.

## FD2013B · PROVED · Exactly when the planar bound is attained
Take m=2 and A=aI. Equality requires every score to have length a (by the spherical mean), with equally spaced unoriented lines. All masses must be 1/N: each derivative jump equals 2a p_i and equal gaps with equal endpoints make the jumps identical. After a rotation the zero mean condition is
    Σ_{j=0}^{N−1} σ_j ζ^j=0,    ζ=exp(iπ/N),    σ_j∈{−1,1}.
If N is a power of two this is impossible. The minimal polynomial is X^N+1 by Eisenstein at 2 after shifting X by one (all intermediate binomial coefficients are even by repeated squaring modulo two). For fixed N strict nonattainment also means a strict gap by compactness of the weights and scores with zero masses permitted and continuity of the minimum.

Otherwise write N=hk with k>1 odd. Set σ_{r+hl}=(−1)^l for 0≤r<h, 0≤l<k. The inner sum is geometric with ratio −exp(iπ/k), a nontrivial kth root of unity. Thus the oriented unit vectors u_j=σ_j ζ^j have mean zero, with complex numbers identified with plane vectors. Their mean outer product is I/2 by summing ζ^(2j). Measure effects (I+u_j·X)/N, score z_j=a u_j, and return the state with S coordinates u_j. The contrast is invariant by shifting one gap, concave between knots and has equal endpoint minima, hence saturates A. The Fisher matrix is a²I/2 and the return map on coordinates is aI/2 with zero offset. Thus the continuous companion costs V=4/a² and E=s(1−a/2)/2 are attained exactly. This construction requires neither a hidden seed nor doubled outcomes.

## FD2013C · PROVED · Budget inversion
For 0<ε<1 let N₀≥2 be the first integer with r_N≥1−ε. The least outcome budget retaining both continuous companion costs and guaranteeing that contrast fraction equals N₀ if it is not a power of two, and is between N₀ and N₀+1 otherwise. If equality r_N₀=1−ε occurs at a power of two the extra outcome is necessary. The optimum within the strict gap for powers of two is not solved here. Since r_N increases to one and 1−r_N=π²/(12N²)+O(N⁻⁴) by analyticity at zero,
    N_min ~ π/√(12ε).
These are relative contrast guarantees. For fair sign success the fraction applies to the excess above chance, not to the entire probability.

## FD2013D · PROVED · Unequal access converse
For fixed m≥2 let L=E||A⁻¹U|| for uniform U and d_*=κ_m/L. Put W(v)=det(A)||Av||^(−m−1) and w=min W>0. Polar change of variables gives
    E D(A⁻¹U)=∫ W(v)D(v)dσ(v),    ∫W dσ=L
for normalized sphere measure σ. Indeed integrate the homogeneous function D(A⁻¹x) against a standard Gaussian, substitute x=Ay and divide by the mean Gaussian radius. The radial exponent gives the factor ||Av||^(−m−1). Replace D by the norm for the second identity. Using 2012C and averaging A's circle inequality over uniformly rotated planes,
    κ_m ≥ d L + w d (1/r_N−1).
Thus d/d_*≤[1+(w/L)(1/r_N−1)]⁻¹. This gives an Ω(ε^(−1/2)) necessary budget at fixed access, without imposing companion costs.

## FD2013E · PROVED · Finite designs with the exact companion matrices
Use h(u)=||A⁻¹u||. Partition the sphere into O_m(δ^(1−m)) cells of diameter ≤δ, 0<δ<1/4, each of measure O_m(δ^(m−1)). For example project the faces of the unit cube radially onto the sphere after subdividing into meshes of side ≤δ/(2√m) and comparable lower size. Normalization is 2-Lipschitz there and surface Jacobians are bounded on compact faces. Assign boundaries arbitrarily and use closures for nodes.

Within each cell match the conditional uniform integrals of
    h, u, hu, uuᵀ, uuᵀ/h
by a positive probability quadrature on its closure with at most 2+2m+2m² nodes. Indeed these integrals are in the compact convex hull and affine dependence eliminates excess points. Combine with cell masses into a probability rule ν. Use reference outcome weights h(u)ν(u)/L, scores u/h(u) and returned coordinates u. The first three moments ensure normalization, zero score and zero return offset. The last two give exactly B=I/(mL) and F=E_σ[UUᵀ/h(U)]/L. The POVM effects are the weights times I+Σ (A⁻¹u)_i X_i/h(u). Consequently both endpoint costs in 2012D hold exactly.

Only cells crossing the equator v·u=0 contribute quadrature error for |v·u|, because first moments match. Their union lies in |v·u|≤δ, of measure O_m(δ) by spherical slicing, and integrands there are ≤δ. Thus uniform relative contrast loss is O_m(δ²) since D(v)=∫|v·u|dν/L for unit v. In particular the planar exponent in D is sharp even at unequal access.

## FD2013F · PROVED · Improved existence bound in higher dimensions
For m≥3 a randomized choice of the finite rules yields a deterministic design with uniform relative loss
    O_m(δ^((m+2)/2) √log(1/δ)).
Here are details to avoid assuming unbiasedness of an arbitrary moment rule. Fix a Euclidean τ-net of unit questions with τ=δ^((m+2)/2), size at most (1+2/τ)^m by disjoint balls. First match the moments in E and every net integrand exactly on each cell by a larger finite rule, by the same convex hull argument. On its finite support the weights satisfying just E's moment equalities and normalization form a compact polytope. Decompose the larger rule into a lottery on its vertices by splitting along null directions until the positive support is independent. Each vertex uses at most the node count in E. Draw independently by cell. Each draw matches all companion moments, and every net estimate is unbiased.

For a fixed net direction only crossing cells vary. Each weighted term has range length at most δ times its cell mass. The sum of squared ranges is O_m(δ² δ^(m−1) δ)=O_m(δ^(m+2)) by maximum mass and strip mass. The centered log moment generating function of a variable in an interval of length b is at most t²b²/8 at parameter t by integrating the tilted variance bound b²/4 twice. Multiplication, exponential Markov and optimization give two-sided tail ≤2 exp(−2x²/Σ b²) at error x. Taking x a sufficiently large m-dependent multiple of τ√log(1/δ) makes the union probability below one. Fix a successful draw. Unit-direction integrands are 1-Lipschitz in direction, so extension costs at most 2τ. The lottery is only an existence proof, not extra run-time information. Thus
    N_min = O_m((log(1/ε)/ε²)^((m−1)/(m+2)))
for m≥3 by substitution. This upper bound and D do not match in general. No optimal exponent above the plane is claimed.

## FD2013G · NUMERICAL · Controls
[Exact rational checks](checks/control.py) enclose π by Machin's identity and bound sine and cosine by alternating series, certifying consecutive threshold crossings and sign balancing. [Output](experiments/control.txt) gives the planar integer budgets. No higher-dimensional lottery is numerically instantiated.
