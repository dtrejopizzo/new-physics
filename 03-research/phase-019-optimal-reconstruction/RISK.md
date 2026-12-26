# Reconstruction from the reports and the single null

## Record check

12 December 2026. Reviewed the [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 018-14](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [design](DESIGN.md), [SE1–SE2](../phase-015-spatial-scores/ELECTRON.md), [HR1–HR3](../phase-018-receiver-dependence/REDUCTION.md) and [previous conclusion](../phase-018-receiver-dependence/FINAL-MEMO.md). Project searches covered minimax risk, weakest directions, Fisher information, linear unbiased estimation, van Trees and finite support. SE2 fixes one isotropic law. Here the reporting kernel can vary with sample size and a nonzero reporting mean changes the likelihood on failure.

**CITED.** [Gill and Massar, v2, pp. 7–8, Theorems II, VI and VII](../../00-references/optimal-reconstruction/quant-ph-9902063v2.pdf) bound the classical Fisher information relative to the quantum information for separate measurements on mixed states. Their qubit attainability results allow a measurement tailored to a reference point or a preliminary estimate. Here one fixed parent and one reporting rule must serve every state. [Zhu, v2, pp. 3–4, (7)–(8), and p. 6, (27)](../../00-references/optimal-reconstruction/1404.3453v2.pdf) gives the best linear unbiased estimator at a specified state and identifies its covariance with inverse Fisher information in affine coordinates. [Caprotti, Morris and Dakić, v1, pp. 3–4, (7)–(10)](../../00-references/optimal-reconstruction/2601.16266v1.pdf) optimize worst-state variance over unbiased linear reconstructions of one observable. RR2 uses the sum of three variances at a **common** state. Its quadratic risk bound makes one choice of reconstruction coefficients sufficient.

**CITED.** [Dykstra, Theorem 2.1, pp. 175–177](../../00-references/optimal-reconstruction/dykstra-1990.pdf) shrinks the sample mean toward the mean of a maximum-variance law with weight $1/(\sqrt N+1)$ on that target. Exact finite-sample minimaxity there uses all distributions on a compact set. RR3 uses the same weight for an upper bound within the restricted family of output laws. For the converse see [Gassiat and Stoltz, v1, pp. 6–7, Theorem 12 and (vTm)](../../00-references/decision-count/2402.06431v1.pdf) for the multivariate van Trees inequality and [Yoon et al., v1, pp. 6–7, Theorem 7](../../00-references/optimal-reconstruction/2509.24173v1.pdf) for a uniform lower bound over channels in discrete distribution estimation. [Bárány and Karasev, v1, p. 1](../../00-references/optimal-reconstruction/1112.5942v1.pdf) recall Fenchel's support reduction. [Kiefer, 1974](https://doi.org/10.1214/aos/1176342810) is a precedent for equivalence theorems in optimal design, checked at bibliographic and abstract level. See [RP0](bibliography/PRIORITY.md) for search terms, reading depth and limits. No priority claim or new apparatus.

## RR1 · PROVED · Compact designs and a rank test

Use the [design](DESIGN.md) with the same calibration on every copy. More generally, keep any finite qubit parent. Index the allowed nonzero effects by $1\le i\le h$, writing them as $w_i(I+p_i\cdot\sigma)$ with $w_i>0$ in the same x,z,y frame as the logical state $r$. Let $s_i$ be the separate off probabilities and $c_i=s_i/w_i$. Send any zero effect to failure, which can only reduce the off cost. Keep every veto, with just one observed null from all causes. Let $0\le v\le1$, $B\ge0$, $0<t\le1$, $|m|\le v$ and $t(1+|m|)\le1$. The last condition is positivity of the specified null. At $t=1$ one needs $m=0$ and omits that null. At $t=0$ all failure is feasible and gives minimax risk one for every sample size by testing two antipodes. An empty allowed list precludes positive mass.

For positive t form the compact convex set of possible conditional word shares
$$
 U=\left\{u\ge0:\ \sum_i u_i=1,\quad |p(u)|\le v\right\},
 \qquad p(u)=\sum_i u_i p_i .
$$
A design is a Borel probability $\xi$ on U whose mean $z=\int u\,d\xi$ satisfies
$$
 p(z)=m,\qquad t z_i\le w_i,\qquad t\,c\cdot z\le B . \tag{1}
$$
The design space is compact for weak convergence, as probabilities on a compact metric space subject to closed continuous moment constraints. It is convex. Feasibility is the linear test (1) on the probability simplex, since $|m|\le v$ and a point mass at z then works. If the test fails the prescribed experiment is infeasible. There is no minimax precision for that specification.

Indeed, for any reporting kernel the center-weighted sum of its successful word measures equals $t\nu$. Each summand is dominated by that measure. Their Radon–Nikodym derivatives are the shares $u_i(y)$, summing to one, and the normalized successful direction is $p(u(y))$ by equality of effects. Push $\nu$ forward by u to obtain $\xi$. Conversely word i reports in $du$ according to $t u_i\,d\xi(u)/w_i$ and otherwise fails. This is normalized by (1) and uses no knowledge of the source status. Labels with the same p can be pooled. Their likelihood ratios agree at all states. All calculations below also apply directly to the original labels. There is no accessible flag telling which word supplied a particular share.

Let $P_0$ denote the **whole** output law at the center. Its successful part is $t\xi$, and its null has mass $1-t$. Define the normalized effect vector X by
$$
 X=p(u)\ \text{on success},\qquad X=-tm/(1-t)\ \text{on a positive-mass null}.
$$
Then $|X|\le1$, $E_0X=0$ and $dP_r=(1+X\cdot r)dP_0$ for $|r|\le1$. For $|r|<1$ the information per incident copy is
$$
 J_\xi(r)=E_0\frac{XX^\top}{1+X\cdot r}. \tag{2}
$$
Call the domain **strict** when $v<1$ and either the null is absent or $t(1+|m|)<1$. Then $|X|\le\rho<1$ uniformly for every design, and (2) is smooth on a neighborhood of the closed ball. This holds at the two physical means and common yield in the design. The general result uses the open ball for information if strictness fails.

All interior information matrices have the same kernel, the orthogonal complement of the essential span of X. The null lies in the span of the successful vectors by the mean constraint. For a singular design opposite unit vectors in the kernel induce identical experiments for every N. The average squared error on that pair is at least one, attained in the worst case by estimating zero.

**Existence of a nonsingular design.** Exactly two conditions are needed. First $|m|<v$. Second some feasible z in (1) has the $p_i$ with $z_i>0$ spanning $\mathbb R^3$ **linearly**. Necessity follows from the support of the shares and from $E|p-m|^2\le v^2-|m|^2$. For sufficiency give mass $z_i$ to $u=(1-\epsilon)z+\epsilon e_i$ for each positive entry, with $e_i$ a simplex vertex. Small common $\epsilon>0$ respects the contrast bound and preserves z. The new p vectors span m by averaging, hence every active $p_i$ by subtraction. To test this criterion, maximize each coordinate of z separately under (1) and average witnesses for the positive maxima. Linear span here can have dimension three even when the normalized parent points lie in one affine plane away from zero.

## RR2 · PROVED · A single reconstruction works on the whole ball

Fix a nonsingular design, suppress $\xi$ and set
$$
 F(r)=\operatorname{tr}J(r)^{-1},\qquad
 C=\sup_{|r|<1}F(r).
$$
This is finite since $J(r)\succeq J(0)/2$. On a strict domain C is the maximum over the closed ball. For a reference state r in the interior, or anywhere on the ball in the strict case, put
$$
 A_r=r+J(r)^{-1}\frac{X}{1+X\cdot r}.
$$
Here r is a fixed calibration choice. Since $E_0X=0$, $E_s[X/(1+X\cdot r)]=J(r)(s-r)$, so $E_s A_r=s$ **at every true state s**. At r its covariance is $J(r)^{-1}$. Any other square-integrable globally unbiased one-record estimate A has $E_0(A-A_r)=0$ and $E_0[(A-A_r)X^\top]=0$ by the affine likelihood. Thus $A-A_r$ is orthogonal under $P_r$ to each component of $A_r-r$. This proves the pointwise covariance minimum, including among estimators using the full labels.

For arbitrary true s on the closed ball,
$$
 E_s|A_r-s|^2=F(r)+g(r)\cdot(s-r)-|s-r|^2,\qquad
 g(r)=\nabla F(r)=E_0\frac{X\,[X^\top J(r)^{-2}X]}{(1+X\cdot r)^2}. \tag{3}
$$
Indeed the second moment about r is affine in s with that slope, also obtained by differentiating (2) and the inverse. Subtract the squared displacement by unbiasedness. This expression bounds $F(s)$ from above wherever defined by the preceding minimum. Consequently $F(s)+|s|^2$ is concave, as the infimum of its affine majorants with equality at every reference point. This strict curvature of F prevents a second maximizer.

On the strict domain let $r_*$ be the unique maximizer. The necessary and sufficient test is
$$
 g(r_*)=\lambda r_*,\qquad \lambda\ge0,\qquad \lambda(1-|r_*|^2)=0 . \tag{4}
$$
Indeed the gradient must have nonpositive inner product with $s-r_*$ for every s in the ball, and (3) proves sufficiency. With $A=A_{r_*}$,
$$
 E_s|A-s|^2\le C-|s-r_*|^2\qquad (|s|\le1). \tag{5}
$$
No preliminary state estimate is required. Using the center as reference is justified by a vanishing gradient there. Zero report mean alone does not imply this. For example, take a uniform choice of coordinate axis. On the first axis use vectors $a e_1,-b e_1$ with probabilities $b/(a+b),a/(a+b)$ for $0<b<a<v<1$. On each remaining axis take opposite vectors of length a with equal weights. The centered information is diagonal and (3) gives $g_1(0)=t\,ab(a-b)/(3J_{11}(0)^2)>0$. This example is a valid abstract measurement by taking the reports and null as the raw effects.

**Possible unit effects.** For completeness maximize F on $|r|\le1-\delta$ with $0<\delta<1$ and denote the solution by $r_\delta$. Its gradient is zero or outward radial at radius $1-\delta$. In the latter case nonnegativity of (3) at $s=0$ gives $|g(r_\delta)|\le C/(1-\delta)$. Hence
$$
 E_s|A_{r_\delta}-s|^2\le C/(1-\delta)-|s-r_\delta|^2
$$
on the full ball, also when the gradient vanishes. Along a sequence $\delta\downarrow0$ take $r_\delta\to r_*$ and a weakly convergent subsequence of the estimates in $L^2(P_0)$, bounded by the inequality at zero. The limit A is globally unbiased since every likelihood ratio is bounded. For each s multiplication by $\sqrt{1+X\cdot s}$ is a bounded linear operator, so weak lower semicontinuity of squared norm gives (5) for this same A at every s. This avoids evaluating a score at a zero-probability outcome. For a finite design this step is just a subsequence in finite dimensions.

## RR3 · PROVED · Uniform finite bounds and the exact minimax coefficient

Let $R_N$ be the minimax squared Euclidean risk on the closed ball in one fixed experiment repeated independently N times, allowing arbitrary measurable estimators. For $C<\infty$ and every $0<\delta<1$,
$$
 \frac{(1-\delta)C}{1+3\pi^2(1-\delta)C/(N\delta^2)}
 \ \le\ N R_N\ \le\
 \min\left\{N,\frac{NC}{(\sqrt N+1)^2}\right\}. \tag{6}
$$
The same statement holds with the infimum of $R_N$ over the feasible designs and C replaced by
$$
 C_{\rm opt}=\min_{\xi\ \mathrm{feasible}}\ \sup_{|r|<1}
                  \operatorname{tr}J_\xi(r)^{-1}, \tag{7}
$$
using infinity for singular information. In particular the limit of N times the optimized risk is (7). On the strict domain the inner supremum is $\max_{|r|\le1}$, including a boundary maximizer. If all feasible designs are singular then $R_N=1$ for every N and the coefficient is infinite.

**Attainment above.** Average the N independent estimates of RR2 and move this average toward $r_*$, keeping weight $\sqrt N/(\sqrt N+1)$ on the average. Its variance trace is bounded by $(C-|s-r_*|^2)/(\sqrt N+1)^2$ and its squared bias is $|s-r_*|^2/(\sqrt N+1)^2$. Projection onto the closed ball can only reduce loss. Estimating zero gives the other bound.

**Converse including bias.** Fix any interior r. Center a product prior at $(1-\delta)r$ with each displacement x of density $a^{-1}\cos^2(\pi x/(2a))$ on $(-a,a)$, $a=\delta/\sqrt3$. The closed cube lies strictly inside the ball. At every prior point s,
$$
 1+X\cdot s\ge(1-\delta)(1+X\cdot r),\qquad
 J(s)\preceq J(r)/(1-\delta).
$$
The prior information is $\pi^2 I/a^2$ by direct integration. Project an arbitrary estimate onto the ball first. For the gradient S of the joint log density of state and observations, integration by parts gives $E[(\hat r-s)S^\top]=I$. The prior vanishes at the faces, the estimate is bounded and the likelihood relative to $P_0^{\otimes N}$ is smooth and positive on the cube. Conditional independence and zero conditional mean of the likelihood scores give $M=E[SS^\top]=N E J(s)+\pi^2I/a^2$. Expanding the second moment of $\hat r-s-M^{-1}S$ shows that the Bayes error matrix dominates $M^{-1}$. The worst risk therefore obeys
$$
 N R_N\ge\operatorname{tr}\left(J(r)/(1-\delta)+3\pi^2 I/(N\delta^2)\right)^{-1}.
$$
For eigenvalues $d_j$ of $(1-\delta)J(r)^{-1}$ the right side is $\sum_j d_j/(1+b d_j)\ge\sum_j d_j/(1+b\sum_j d_j)$ with $b=3\pi^2/(N\delta^2)$. Take the supremum over interior r to obtain (6). The prior serves only to bound the risk.

For each interior r, (2) depends continuously on the design. The extended inverse trace is lower semicontinuous since a vanishing eigenvalue sends it to infinity. The supremum retains this property, so compactness gives a minimizer of (7). Both bounds in (6) are nondecreasing in C. The lower bound thus applies even to a sequence of different designs chosen in advance for each N, with singular designs covered by their exact risk. Use one optimal design in the upper bound. Taking $\delta\to0$ with $N\delta^2\to\infty$ proves the limit without interchanging a pointwise asymptotic expansion and design optimization.

**Checks.** The weakest local direction has information $\lambda_{\min}J(r)$. With $e=\inf_{|r|<1}\lambda_{\min}J(r)$ one has $\lambda_{\min}J(0)/2\le e\le\lambda_{\min}J(0)$ and $1/e\le C\le3/e$ for a nonsingular design. This diagnostic alone does not encode the three inverse eigenvalues. In [SE2](../phase-015-spatial-scores/ELECTRON.md), $X=vn$ on uniform reports and zero on failure, so $J(0)=tv^2 I/3$, $g(0)=0$ by reflection and $C=9/(tv^2)$. Even for a state-dependent null the two pure antipodes orthogonal to m have the same all-failure probability $(1-t)^N$. Averaging loss on this common event gives the additional lower bound $R_N\ge(1-t)^N$.

## RR4 · PROVED · At most fifteen successful labels for seven words

For h allowed nonzero words, at most $h+8$ successful labels suffice to attain (7), plus the single null. Assume first a strict domain and a finite optimum. Take an optimal design with worst state $r_*$ and write $M=J_\xi(r_*)^{-1}$. Match its expectations of the following functions on U, using $p=p(u)$.

* The first $h-1$ shares, fixing z and therefore **all** constraints and the null.
* The six independent entries of $p p^\top/(1+p\cdot r_*)$, fixing J and M at that state.
* The three components of $p\,|M p|^2/(1+p\cdot r_*)^2$, fixing the gradient g there.

The new information is positive definite at that state and hence throughout. Equation (4) still holds and (3) still proves global optimality in the state variable for that design. Its worst value is exactly the previous one. Matching information without matching the gradient could move the maximizing state.

For detail, the vector of these functions has $d=h+8$ entries and its image is compact and path connected, by convexity of U and continuity. Its expectation is in the convex hull. Indeed any finite combination can be reduced to at most $d+1$ entries by moving weights along an affine dependence until a weight vanishes. This makes the hull compact and finite approximations to the integral suffice. To see the connected improvement, only a positive combination of $d+1$ affinely independent image points remains to consider. Move the first point continuously along the image to the second. Until affine dependence the barycentric weights of the fixed expectation vary continuously. Stop at a first zero weight, or at the first dependence if it occurs sooner. In the latter case a limit of probability weights along a subsequence still represents the expectation, and dependence removes at least one term. Thus at most d points suffice.

Give the resulting atoms $u^j$ weights $\theta_j$. On raw word i output label j with probability
$$
 \frac{t\,\theta_j u_i^j}{w_i}
$$
and otherwise the null. The estimator needs only the issued label's $p(u^j)$ or the known null vector. Equal p values may be merged by summing the corresponding probabilities, with no effect on the estimator. There is no access to the underlying word or any auxiliary draw.

For possible unit effects perform the same replacement on an optimal design at $r_\delta$ from RR2, preserving value and gradient for the smaller state ball. On every fixed interior state s, once $|s|\le1-\delta$ the replacement has $F(s)\le C_{\rm opt}$. Pass to a subsequential limit of the d weights and d share vectors in their compact domains. The constraints persist and lower semicontinuity gives this bound at **every** interior s. Hence the limit attains (7). If all feasible designs are singular, one label at a feasible z already attains their common risk.

In the strict case (7) is consequently a finite optimization. Use d atoms, allow zero weights, enforce (1), $|r_*|\le1$, $J(r_*)\succ0$, $M J(r_*)=I$ and (4) with (3), and minimize $\operatorname{tr}M$. Denominators are positive, so these are polynomial constraints after clearing them, with calibrated constants. The support bound concerns the coefficient. It gives no claim of minimal cardinality or exact finite-N optimality.

## RR5 · PROVED · A certificate for design optimality

For a nonsingular candidate on the strict domain find $r_*$ by (4), put $M=J_\xi(r_*)^{-1}$ and define
$$
 H(u)=\frac{|M p(u)|^2}{1+p(u)\cdot r_*}.
$$
The candidate attains (7) **if and only if**
$$
 \int H\,d\eta\ \le\ \int H\,d\xi
 \quad\text{for every feasible design }\eta . \tag{8}
$$
This linear comparison retains the budgets. For sufficiency, for any positive definite J and real matrix M,
$$
 \operatorname{tr}J^{-1}\ge
 2\operatorname{tr} M-\operatorname{tr}(M^\top J M)
$$
by expanding the nonnegative square with $M-J^{-1}$. Apply this at the fixed state $r_*$ to each competitor, with equality for the candidate. The null contribution to $\operatorname{tr}(M^\top J M)$ is common and the rest is $t\int H$. Singular designs cannot improve the result.

For necessity mix $\xi$ with weight $\epsilon$ of a competitor $\eta$. Information is affine along this path, since the atom of failure is fixed and the issued p has the mixed law. Near $\epsilon=0$ information is uniformly positive definite and the value at each state has a uniform first-order expansion by compactness and strictness. Its derivative at $r_*$ is $-t\int H\,d(\eta-\xi)$. The maxima converge in location to $r_*$ by uniqueness and uniform convergence. Evaluating the difference quotient of maxima at the old and the new maximizing states bounds it on both sides by quotients with those respective states fixed. Thus its right derivative is the same number, necessarily nonnegative at an optimum. In particular the optimal design and its worst state form a saddle for the inverse trace criterion.

**Checking the linear comparison.** A useful upper bound on the left side of (8) is
$$
 b+d_0\cdot m+\frac{\beta\cdot w+\gamma B}{t},\qquad
 H(u)\le b+d_0\cdot p(u)+\beta\cdot u+\gamma\,c\cdot u
 \quad (u\in U),\qquad \beta_i,\gamma\ge0 . \tag{9}
$$
This follows by integration. Equality is certified by contact at each candidate atom and zero multipliers on slack constraints. The pointwise inequality becomes quadratic on U upon multiplication by the positive denominator. More generally (9) at any fixed admissible reference state and symmetric trial matrix M gives a lower bound on (7) by the square inequality, subtracting the null term separately.

The infimum of (9) equals the largest feasible mean of H, even without strict budget slack. To see this, take a number L larger than that largest mean. The compact convex hull of $(p(u),u,c\cdot u,H(u))$ is disjoint from the closed convex set of $(m,z',q',y')$ with $z'\le w/t$, $q'\le B/t$, $y'\ge L$. Strictly separate the hull below this set. The linear functional has coefficients $(-d_0,-\beta,-\gamma,\alpha)$ with $\beta,\gamma,\alpha$ nonnegative by the unbounded directions of the second set. Feasibility in (1) excludes $\alpha=0$ because the projections onto the first three blocks meet. Divide to make $\alpha=1$ and take b to be the maximum of the functional over the hull. This gives (9) with bound strictly below L. An attaining multiplier need not be assumed.
