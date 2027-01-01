# Finite chiral alignment without zero-phase standards
## Record check
[Design](DESIGN.md), [search](bibliography/), [fibres](../phase-2251-chiral-frame/LAW.md), [periodic converse](../phase-2249-signed-risk/LAW.md). The sign alignment, quotas and truncation radii are post-design. Loose separate fourth-moment bounds for the leading gain and phase errors overlapped even at 300000. The certificate below uses their orthogonal coefficient directions. This is a sufficient budget, not a sample complexity threshold.

## FC2252A · CONDITIONAL · Experiment and allocation
Use CF2251A on the exact triples. The receiver knows its signed design, handedness and a stable signal quadrature reference, but no actual tag orientation, phase or visibility v in [.89,.91]. Compare minimax mean squared unit-chord loss for three unrestricted angles with delayed labels and individual adaptive measurements. Survival is q=.85. On plus use T attempts equally across six settings as in CF2251D. Use the first n surviving samples per entry and sector. All are unknown signals. Count a shortfall as full loss. The remaining N−T attempts use a common learned tag direction and sector-dependent perpendicular phase corrections. The minus comparator may use all N attempts, with true geometry supplied. By SR2249C applied at v₀=.89 its minimax risk is at least 1/(1+N q v₀²·7/45). This compares worst risks over the visibility box, not every fixed visibility.

## FC2252B · PROVED · Simultaneous pilot event
Let M_j=v a_j x_j^T be the three true matrices with unit axis a_j and phase vector x_j. Conditional on quota success their errors have independent centered entries. Require the combined Frobenius error ≤d=.32. As in CF2251D, using 18 coordinates, the probability of any shortfall or a larger error is at most
    F=18 exp(−(μ−n)²/(2μ)) + (x/18)^9 exp(−(x−18)/2),
    μ=Tq/18, x=nd², μ>n, x>18.
Write W_j for errors divided by v and w_j for their Frobenius norms. Then sum w_j²≤t² with t=.36 on success. In the proof use phase coordinates x_j and its positive quarter turn, writing X_j,Y_j for the corresponding columns of W_j. Rotated errors need not have independent entries.

## FC2252C · PROVED · Align by a proper rotation
Take paired leading singular vectors. For analysis align both acutely with the true factors as in CF2251E. Each left angle has sine ≤w_j. Indeed the normalized empirical matrix has singular gap at least 1−2w_j, and by projection the sine is ≤w_j/(1−w_j)<1/√2. In its right singular basis the best column lengths for the ideal matrix given the empirical orthogonal left directions leave squared error at least the smaller of sine squared and cosine squared of the left angle: the squared projections retained are at most the weighted average of those two numbers with weights the squared right overlaps. This gives the claim and the transpose gives the right-angle version. Each cosine exceeds .93. Thus the total squared chord distance of the acutely aligned left triple from the true one is ≤2t²/1.93<.14.

Choose the signs minimizing the Frobenius distance to any allowed rotated template. This recovers the acute signs. To see it, let B be the template with correct handedness. Distinct sign choices give template orbits separated by more than twice √.14. For a sign diagonal S, the minimum squared distance is 6 minus twice the maximum of tr(R B S B^T) over proper rotations R. For odd flips the determinant is negative. Diagonalizing the symmetric matrix leaves a weighted orthogonal trace with determinant −1 after absorbing eigenvalue signs. Its value is at most the sum of singular values minus twice the smallest, since a real orthogonal matrix of determinant −1 has trace ≤1. The sum is at most 3 by the rank-one triangle inequality and the smallest at least .6 by the minimum singular value of B squared. For two flips, the difference of the two flipped columns is an eigenvector with eigenvalue −.6. The remaining two eigenvalues have sum −.4 and product −1.08 by det(B)^2=.648. Their absolute sum is √4.48. The resulting orbit distance squared is at least 6−2(.6+√4.48)>.56. Triangle inequality proves uniqueness of the correct sign assignment. The paired right vectors now give oriented phase estimates.

## FC2252D · PROVED · A local phase remainder
Let δ_j denote estimated minus true pilot angle. Then
    |δ_j| ≤ |a_j·Y_j| + 1.3 w_j².
In the right Gram matrix split the contribution from row a_j, namely the outer product of (1+u,y) with u=a_j·X_j, y=a_j·Y_j, from a positive remainder of trace l=w_j²−u²−y². The row angle is bounded by |y|+|uy|/(1−t). For a two-by-two symmetric matrix its top angle is half the argument of (diagonal difference, twice off-diagonal). The first term gives length ≥(1−t)² and the remainder length ≤l. Hence the additional rotation is at most arcsin(l/(1−t)²)/2≤1.3l by the derivative bound 17/16 for arcsine up to 1/3. The acute right-vector convention precludes a half-turn. Also |δ_j|≤arcsin w_j and the unit chord error is ≤1.02w_j by C.

## FC2252E · PROVED · Common gain expansion
Set α=√.6, β=√.4 and r the nominal sum direction in the unknown frame, so a_j=αr+βu_j with u_j transverse unit vectors. Average the three measured matrices applied to their own estimated right vectors and normalize. The unknown common scale v cancels. Before normalization this gives αr+L, with
    L=mean X_j + H,
    ||H||≤mean(δ_j²/2 + w_j |δ_j|) ≤1.6 mean w_j².
The last bound uses 1−cos δ≤w²/1.93 and chord ≤1.02w in the original vector difference (for the displayed angle-only bound use arcsin(w)/w≤1.03 for w≤.36, by integrating the derivative or its power series). Thus ||L||≤t/√3+1.6t²/3<.28. Denote the normalized vector by rhat. Then
    |a_j·rhat−α−(β/α) u_j·mean X_i| ≤ (β/α)||H||+1.6||L||².
Indeed the sine of the tilt is ≤||L||/α. Its longitudinal cost is at most .52||L||²/α. For the transverse term write D=||αr+L|| and ψ for the tilt. Since ||L||²=(D−α)²+2αD(1−cos ψ)≥(D−α)²+αD sin²ψ, the error before multiplying by β is |D−α| sin ψ/α≤||L||²/(2α√(αD)). Replacing √(αD) by α−.28 still leaves the combined coefficient below 1.6.

## FC2252F · PROVED · Moment certificate
All norms below are probability L^p norms conditional on quota success, with good-event indicators for nonlinear approximations. Linear moments can always be bounded without truncation. For a unit projection of the stacked W, define P₀=1,P₁=0 and
    P_k=sum from j=2 to k of binom(k−1,j−1) 2^(j−2) n P_(k−j).
Its even kth moment is ≤P_k/(nv₀)^k. Expand over independent centered signs before rotating the coordinates. Each repeated index block of size j contributes at most 2^(j−2) times its coefficient magnitude to power j. Summing the index gives at most n after removing that factor, since the unit coefficients repeat n times. Dropping distinctness across blocks and grouping by the block containing the first position gives the recursion. For the Euclidean length of any orthogonal d-coordinate projection multiply the moment bound by the product of (d+i)/(1+i) for even i from 0 through k−2. This follows by averaging over a unit direction: the reciprocal factor is its first-coordinate moment, obtained by factoring a standard Gaussian into radius and direction and integrating the radial density by parts.

The replay uses these roots as norm(k,d). Write D_k for the angle norm bound from D, h for the fourth norm bound on H and L8 for the eighth norm bound on L. Explicitly
    D_k=norm(k,1)+1.3 norm(2k,6)²,
    h=D_8²/2+norm(8,6) D_8,
    L8=norm(8,3)/√3+1.6 norm(16,18)²/3.
These follow by triangle and Hölder. Let Y=a_j·Y_j and X=u_j·mean X_i. Their coefficient vectors are orthogonal with norms 1 and 1/√3. Expanding covariance pairings as in BO2250C gives
    ||XY||₂≤m=√((1+4/n)/3)/(nv₀²).
For detail, on orthonormal coefficients the covariance scaled by n v² is a contraction with diagonal a,b in [0,1] and off-diagonal c satisfying c²≤(1−a)(1−b) and c²≤ab. Thus ab+2c²≤1: for a+b≤1 use 3ab≤3/4, otherwise use ab+2(1−a)(1−b)≤1 by maximizing at equal diagonals for fixed sum. The fourth cumulant contributes at most 4/n in these units. Also |E XY²|≤2/(n²v₀³) by summing the absolute third moments with coefficient products bounded in sum by one.

## FC2252G · PROVED · Finite comparison
Use g₀=.697. On every main survivor take a perpendicular correction as in SR2249D with gain g_j=v a_j·rhat. The L² norm of its conditional bias is bounded by the norm of |g_j−g₀||δ_j|/g₀ plus D₆³/6. Write A=.008≥|vα−g₀| and B=.91·.633/.7745≥vβ/α. The leading term before division, ((vα−g₀)+vβ X/α)Y, has norm at most
    P=√(A²/(nv₀²)+B²m²+4AB/(n²v₀³)).
Use the full second moment of this signed expression even though estimation is certified only on the good event. By D and E, add the following remainder before division:
    1.3 A norm(4,6)² + 1.3 B norm(8,6)² norm(4,1)/√3
    + .91[(.633/.7745)h+1.6 L8²] D₄.
Indeed the first two terms bound the product of the affine gain with the phase remainder, using |δ|≤|Y|+1.3w², and the last multiplies the gain remainder by the whole angle. Only an absolute-angle bound is needed. The replay subtracts the separately computed leading m term before adding P. Square the resulting bias norm. Add (1/μ'+3/μ'²)/g₀² for μ'=(N−T)q/3 and four times F+exp(−μ') for failures as in SR2249F. This is an upper bound for the plus mean squared chord risk. It does not require unbiased estimation.

## FC2252H · NUMERICAL · Decision
[Exact replay](checks/control.py) and [budget table](experiments/control.txt) show separation at N=200000, T=33360 and n=1300. The plus upper bound is .0000475513 versus minus lower .0000477380. At N=100000, T=23700 and n=900 the upper bound .0001065562 overlaps the lower .0000954715. The pilot failure charge is below .000000036. The squared bias allowance alone is about .0000113, comparable to the entire unresolved gap. These are analytic enclosures, not observed errors. The 200000 comparison is outside the device gate. Next test reuse of the initial phase scores in the final estimator.

## Correction 2027-01-01
RETRACTED prior upper table due to using an eighth root for the twelfth moment. Old 200000 and 100000 upper bounds were .0000474761 and .0001062801. Recomputed above with integer bisection and direct power checks. Decision unchanged.
