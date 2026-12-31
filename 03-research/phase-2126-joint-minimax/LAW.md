# When a commuting mark changes minimax risk
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TC2123](../phase-2123-tag-covariance/LAW.md), [OR2125](../phase-2125-orientation-risk/LAW.md), [SB2112](../phase-2112-short-batches/LAW.md). The diagonal perturbation certificate was chosen after inspecting the corner. Priority open.

## JM2126A · CONDITIONAL · Common decision problem
Use OR2125A, Gaussian line, maximal independent diffusion variance 1/4 per coordinate and batch. Let H_i be batch i's tag fraction and Y_i its three pointer averages. For B=83, m=1200, N=Bm, use

    estimate = mean_i [α + k H_{−i}] Y_i − λ T,

where H_{−i} averages all batches except i and T averages the oriented tags. Undo the common frame. Optimize all real coefficients against squared error before projection. The baseline optimizes α,k with λ=0. This is an absolute-risk comparison. For each nuisance point write h=EH_i and g=α+k h. Only at a fixed h may g and k be treated as free coordinates without converting back. A smaller diffusion variance reduces the risk by the lost variance times the expected squared gain weights, since translations are independent. No claim about wrapping, phase flips or projected risk.

## JM2126B · PROVED · Radial reduction
At a fixed bath and gain c use OR2125B with t_j the mean matched derivative for report position j over its six permutations, and f_j the central longitudinal mean conditional on longitudinal assignment there. Their three-position averages are t,f. Write l as in OR2125. Put

    a_j=c t_j,    b_j=c h [(1−f_j)/3−t_j]/m.

Conditional on rotated input u the batch mean is a_j u_j and Cov(H,Y_j)=b_j u_j. For the mean, proper signs remove the intercept and mismatched slopes. In TC2123C the remaining average of x_i F_{ij} has linear part f_j u_j/3. Its quadratic terms require three distinct sign indices. The longitudinal index is already used, so the two others pair a real transverse score with an imaginary derivative or conversely. Each averaged earlier channel preserves real versus imaginary matrix type, since it involves only even commutators with a generator of definite type. The mixed trace vanishes. Thus no fourth directional moment is needed for the squared covariance.

Let x=|u|². Use K=E|mean Y|² including frame averaging. It is affine in x: conditional on earlier momenta a marginal second moment involves one-site squares and distinct-site products of affine means. The common signed frame removes the linear terms and replaces u uᵀ by xI/3. Put

    M=x Σa_j²/3,  D=x Σa_j b_j/3,  E=x Σb_j²/3,
    S=h(1−h−h x/3)/m,
    V=S(K−M/B)/(B−1)+E/[B(B−1)].

Here S is frame-independent by balanced loading. In TC2123B substitute the gain variance k²S and the conditional covariance k times the tag covariance. The average batch trace variance is B(K−M). The two gain-variance terms then combine into the first term of V.

## JM2126C · PROVED · Exact matrix
With P from OR2125C set

    H=h[c t x/3+c(1−f−l x/3)/N],    J=h(1−2h)c t x/(3N).
    R = [ g k λ 1 ]  L  [ g k λ 1 ]ᵀ,
    L = ( K     D/B    −H    −c t x )
        ( D/B    V     −J       0   )
        ( −H    −J     hP      h x/3)
        (−c t x  0     h x/3    x   ).

The last column follows from the three means. The orientation cross terms follow from the two disjoint index collisions in OR2125C, now with arbitrary k. Only V can be quadratic in x. Thus for given coefficients and nuisance, the exact radial supremum tests both endpoints and the vertex if concave and interior. A two-endpoint rule without this sign check could miss the worst risk.

## JM2126D · PROVED · Full-box decision certificate
Use the compact bath rectangle, c interval and closed squared-radius interval. Convert L to common α,k,λ coordinates first. The matrices are continuous by bounded score averages and finite Gaussian moments. Each leading three-dimensional block is strictly positive definite. Indeed independent additive diffusion forces every coefficient α+k H_{−i} to vanish almost surely for a zero second moment. The leave-out tag count has positive variance, forcing α=k=0. Then E|T|²>0 forces λ=0. Compactness gives uniform positive curvature. The supremum is coercive and strongly convex, so each optimization has a unique solution.

At the baseline minimizer extended by zero let A be its active nuisance and radius points. Let d be the full three-coordinate gradient of R there. Form the interval of averages of d₃ over probability mixtures on A whose first two averaged components vanish. This interval is nonempty. **Strict improvement is equivalent to exclusion of zero from this interval.** If it lies above zero, a descent direction has negative λ component, and conversely below zero.

To prove this, in either dimension the origin must lie in the convex hull of active gradients at a minimum. Otherwise the negative closest hull point has strictly negative directional derivatives on the compact active set, hence on a neighborhood. Outside it a uniform risk gap remains, and bounded quadratic coefficients make a short step improve the supremum. Conversely a zero gradient mixture supports the supremum from below by a convex quadratic minimized at that point. Compactness of the hull follows by reducing any finite mixture to dimension plus one points: an affine dependence allows moving weights until one vanishes, preserving the mean. Hence three contacts suffice for the baseline and four for the joint law. Applying the two tests at the baseline proves the assertion, including the sign by pairing a strict descent direction with a baseline mixture. This argument supplies lower bounds from any finite prior, but requires a continuum upper check for equality.

## JM2126E · PROVED · Matched corner certificate
Fix bath factors (1/2,9/80), c=.997. Retain every incident direction and radius including zero. This is an easier nuisance experiment and gives lower bounds on each full-box optimum. It retains the same noisy tag statistic in both fits. Let X be the downward rational approximation to 1/√100000 at 110 decimal places. Evaluate the matrix at x=rX for r in [0,1] to represent true squared radius r/√100000.

The [replay](checks/control.py) specializes the TC2123 moment computation to its first corner pair, retaining the three position means before averaging. In SB2112B notation the local squared-score sum contributes c² times the sum of 18 permutation-position expectations divided by 6N. The shared mean squares average over six permutations before squaring, the local mean squares after squaring. The latter are subtracted with weight 1/N. Both slope sums carry the frame factor x/3. Add 3B(25/4+1/4)/N². This yields K in matrix(). The earlier-angle expansion, generator norm checks and integer precision are those of SB2112C. The batch counts enter only through normalized averages, local subtraction and additive variance. Thus K error is below 10⁻¹³ and each retained scalar t_j,f_j,l error below 2·10⁻¹⁵. The code uses the same first-corner rational scores in all terms.

For clarity, the scalar approximation in SB2112C is the RMS degree-34 remainder bounded by L²(2L/5)^35 √(2^70·69!!)/35! with L=1.005001005, plus less than 630·10⁸·10²⁵·10⁻¹¹⁰ rounding. Products cost below 5·10⁻¹⁵ each. The shared and local sums each have three intercepts and nine slopes weighted by x/3, the local sum also divided by N. The single-site second moments are averaged with total weight 3/N. These bounds fit the K allowance. With |a_j|<2, |b_j|<.001, h<.1, |x|<.004, the a,b errors are below 3·10⁻¹⁵ and 10⁻¹⁷ respectively. Hence M,D,E errors are below 10⁻¹⁵ by the product rule. Since S<.001 and |K|<20, substitution in C bounds every entry error by 2·10⁻¹³ including radius rounding. Maximum row sum gives a symmetric matrix error bounded between ±10⁻¹² I.

## JM2126F · PROVED · Two-sided optimization
For each class minimize the lower perturbed endpoint quadratic by exact elimination with positive pivots. It bounds the true minimax value below even for arbitrarily large coefficients. For the upper bound choose the unperturbed computed endpoint minimizer, kept as a rational vector. The three degree-two Bernstein controls of its computed radial risk are R₀, 2R_half−(R₀+R₁)/2, R₁. The check confirms increasing controls, so the convex combination never exceeds R₁. Add the diagonal tolerance times the squared augmented vector norm. No rounded displayed coefficient is used for certification.

## JM2126G · NUMERICAL · Strict comparison
[Output](experiments/control.txt) gives approximate (g,k,λ) in millionths truncated toward zero, radial diagnostics and outward intervals in trillionths of squared Bloch error.

| Capture | Baseline minimax ×10¹² | Joint minimax ×10¹² | Guaranteed saving ×10¹² |
|---|---:|---:|---:|
| .9 | 194080689–194080861 | 194018832–194019028 | 61661 |
| 1 | 169557013–169557116 | 169500939–169501053 | 55961 |

The feasible joint fits use negative λ, adding the oriented record. Strict improvement here is small. OR2125G held the gain fixed and tested incremental loss at every radius. Neither condition applies to this comparison.

## JM2126H · OPEN · Remaining decision
The corner fits know the nuisance restriction. A difference of lower bounds cannot price the full-box advantage. Locate active contacts in common coordinates and certify a whole-box upper against a baseline prior lower, or certify equality via D. Only then price finite readout and projection for the selected design.
