# Estimating the inverse profile by local quadratic differences

## Record check
[2313](../phase-2313-replica-calibration/LAW.md) supplies the linear detail estimates and identifies the cost of a full replica product. [2312](../phase-2312-weak-calibration/LAW.md) gives thermal blank queries. [Screen](bibliography/) is preliminary. This analysis selects meshes by balancing directional noise with local approximation, not by inspecting observations.

## DK2314A · PROVED · Bound and conventions
Under 2312A with Lipschitz profiles, two public drift epochs and calibrated temperature, expected bare half trace loss is at most

    polylog(n) n^(−min(1/10,2α/5)).

In particular the nominal power holds for α≥1/4. This is a sufficient threshold. Suppress powers of log n in bounds below. Take dyadic K comparable to n^(1/5), k₀ comparable to K^(5/6), and integer H comparable to K^(1/3). Norms called weak are dual to H¹₀. Work on the unit interval by translation.

## DK2314B · PROVED · Normalization and a stopped pilot
For rail j let a_j be the integral of F_j against the real unit-mass anchor of 2312D. Put G_j=F_j/a_j. A simultaneous pair of blank queries from 2312D, using the other rail's anchor on both sides, measures a linear moment of G_j times

    d_t=λ_t |a₁ a₂|².

Indeed the two blank records are conditionally independent given private settings and nuisance, so multiply their randomized scores using independent private choices. Use both anchors for a scalar monitor of d_t. The common factor is bounded above and its sum over the calibration epoch is ≥c n for known c>0 by the stipulated product floor. Scores for bounded zero-endpoint test rows with slope O(k) have conditional second moment O(k²) and absolute bound O(k²) up to logs by 2312C, since only one rail uses a high slope. Extrapolation errors can be made ≤n^−10 by the same logarithmic strength count.

Use half the private choices for the monitor with inverse probability weighting. End the pilot the first time its cumulative estimate exceeds cn/3. With probability 1−O(n^−10) its cumulative error at every prefix is O(√n) up to logs by the bounded-increment argument of 2313D and a union bound. Thus both parts have order n trials and integrated factor at least cn/4 for large n. If stopping fails or a required denominator is too small return an arbitrary density. No fresh floor is assumed. In either part divide weighted sums by its monitor sum, clipping below cn/5. On the good event this replaces normalization by the true integrated factor with relative error O(n^−1/2).

Use pilot nonmonitor trials for 2313C–D linear synthesis through k₀. Each averaged node has error O(k₀²/√n) simultaneously up to logarithms, also at the stopping time by the same union bound. The mean is the hat average A_{k₀}G after normalization. Thus the interpolated pilot P has sup error O(1/k₀) and Lipschitz constant O(1) up to logs, by the nodal slope bound and 2313B. Clip by aborting on violation of these observable magnitude and slope bounds (use half the known modulus floor). Denote r=G−P. All estimates below are on these high-probability events. For martingale bounds one can stop on pilot failure or use the bounds for each fixed admissible pilot conditional on its history.

## DK2314C · PROVED · Linear term
After stopping use fixed positive fractions of private choices for monitor, linear synthesis through K and quadratic queries. Linear estimate X of G has sup error O(K²/√n+1/K)=O(K^−1/2) and slope O(K^1/2) up to logs. Against any fixed H¹₀ test conditional on the pilot, expected absolute error is O(√(K/n)+K^−2)=O(K^−2) times its H¹ norm by 2313B,D. This includes Hilbert-valued tests by squared summation. The random denominator is handled by bounding its inverse by C/n on centered sums, and using the separate monitor error on the mean. The expected weak norm is O(K/√n+K^−2)=O(K^−3/2). The deterministic signal direction after dividing by P is fixed conditional on the pilot.

## DK2314D · PROVED · Reducing the square to sparse forms
Estimate r² against normalized real sines w of index l≤H. The omitted weak tail costs O(1/(H k₀²))=O(K^−2) by Parseval. Replacing r² by (A_K r)² costs O(K^−2) weakly by 2313B and the bounded Lipschitz multiplier r+A_K r. Telescope from k₀ to K. At k>k₀ use fine hat averages x_i of r (interior i), with endpoint copying. The form

    ∫ w [(A_k r)²−(A_{k/2}r)²] = Σ B_ij x_i x_j

is symmetric without conjugation. By the refinement in 2313C both interpolants use the same x_i with locally supported synthesis functions. Thus B has bounded row degree, |B_ij|≤C/k and only neighbors at distance O(1/k) occur. Its row sum is the integral of w against the corresponding difference d_i because both lists reproduce constants. This is O(l/k²) by zero integral in the interior and vanishing of w at the endpoints. Use the exact identity

    Σ B_ij x_i x_j = −Σ_{i<j} B_ij (x_i−x_j)² + Σ_i (Σ_j B_ij) x_i².

Dropping the last sum costs O(l/(k k₀²)) per coefficient. Even the crude maximum times the summable squared weak weights costs O(H/k₀³)=O(K^(−13/6)) after summing k. For the initial form ∫w(A_{k₀}r)² keep all entries as products x_i x_j. Thus every retained form is a sum Σ b_e u_e v_e with O(k) terms, |b_e|≤C/k, and |u_e|,|v_e|≤C/k up to logs. Each factor is a local average or difference, with bounded incidence per node.

## DK2314E · PROVED · Sketch design
At level k set S=(K/k)^4. Ignore sine indices l>S as well as l>H for this form. Each omitted coefficient is O(k^−2) by D, so its total weak tail at the level is O(k^−2/√S)=O(K^−2). For each remaining l take M=ceil(S/l) independent random sign lists indexed by e. Each gives two scalar queries

    A_s=Σ ε_e √|b_e| u_e,    B_s=Σ ε_e sign(b_e) √|b_e| v_e.

Their mean product over signs is the desired form. The fourth moment of a signed sum is bounded by three times the squared sum of squared coefficient moduli by expanding and pairing indices. Thus sketch averaging alone has root mean square error O(k^−2/√M). The average expected squared magnitudes of each list are O(k^−2). These statements concern the true sums conditional on the pilot; the lists may be revealed after generation, since subsequent common drift normalization cancels from the mean.

Each sum is measured by a single linear profile query minus its known pilot integral. The test function is a signed combination of normalized averaging hats, with sup O(√k) and slope O(k√k) by bounded incidence. Divide by √k before B's query then multiply back. Subtract the pilot integral times a randomized scalar monitor score (or use a half-probability choice between the two), so the conditional mean is d_t times the desired sum. Second moment is O(k³) since the pilot integral is O(√k). Treat A_s and B_s as distinct labels even if identical. Choose levels uniformly, indices with probabilities proportional to 1/l on their retained set, and each label uniformly within its index. Thus each label has probability at least 1/S up to logarithmic factors. Average by inverse probability as before. All private labels use the same post-pilot trial stream.

## DK2314F · PROVED · Noise with adaptive drift
Fix k,l. For clarity first divide all centered sums by n. For the 2M label vector the conditional covariance of a centered increment has operator norm at most V=C k³ S up to logs, because raw labels are mutually exclusive and their inverse-weighted second moments have this bound. The conditional mean vector has entries d_t A_s,d_t B_s up to negligible extrapolation errors. Replace n by the monitor sum only after bounding centered terms. The linear cross terms in the average product have root mean square O(√(V/(n M))/k) by the covariance bound and the sketch second moments, since the true sums are fixed after the pilot and sketch draw. The random common denominator and integrated factor cost bounded multipliers after normalization. Monitor relative error on the true product contributes O(n^−1/2) up to logs by bounded pilot residuals.

For the product of centered errors sum separately over distinct trial times and equal times. With the later increment last, the earlier vector partial sum has expected squared norm ≤2M n V. Martingale orthogonality and the operator bound give variance ≤2M n² V² before division by M² n⁴ for each time ordering. The equal-time terms have expected absolute average O(√V/n) or smaller: the raw pair product vanishes and each mean is bounded, so only mean times raw and mean times mean remain. This latter bound also holds in root mean square by the triangle inequality. Consequently total root mean square error per coefficient is bounded up to logs by

    k^−2/√M + √(V/(n M))/k + V/(n√M) + √V/n + n^−1/2
    ≤ C √l K^−2.

Indeed M≥S/l, n comparable to K⁵, and k≤K. Squared summation with weights l^−2 and triangle across levels cost only logarithms. Extrapolation errors of order n^−10 remain negligible under these polynomial multipliers.

Let Y be the sine polynomial of the resulting square estimate. Project its coefficient vector in weak norm onto the closed L² ball of radius C/k₀² (with the pilot logarithmic allowance). This cannot increase weak distance to the truncated true square by the projection inequality in this finite weighted Hilbert space. Thus E||Y−r²||_weak=O(K^−2), while ||Y||∞≤C√H/k₀² and ||Y'||∞≤C H^(3/2)/k₀² by Cauchy-Schwarz.

## DK2314G · PROVED · Only one rough correction per query
Use the pilot inverse 1/P on every leg as the base. Add four terms, each replacing just one inverse by

    −(X−P)/P² + Y/P³

with conjugation according to the analysis convention. Sum the estimates linearly using a private random choice of term with inverse weighting. The exact correction 1/G−1/P equals −r/P²+r²/P³ up to O(k₀^−3). The directional error for a single replacement is O(M₀ K^−2) by C and F for the probe slope scale M₀=max(i,j) of 2311E. The other legs contain only pilot factors. Products of two exact corrections cannot simply be discarded on sup bounds alone. To bound them note that P is a pilot estimate with weak error O(k₀/√n+k₀^−2)=O(K^−5/3) by the 2313D weak bound, valid at stopping by summing stopped martingale variances. Multiplication by the bounded Lipschitz inverses preserves this weak order. On a second leg use the sup error O(K^−5/6); the spectator argument in 2313G gives O(M₀ K^−5/2), negligible. Discarded events in the observable clipping rules cost negligible risk by returning a fixed density. No small-error test using the unknown G is required: analyze on the concentration event and use bounded normalized loss outside it.

Only one rail per term now needs slope O(M₀+K^1/2), the other O(M₀), up to logs. Use different nominal scaling per rail in 2312C. The product standard error carries factor M₀(M₀+K^1/2) instead of M₀² by exclusion. With P₀=ij and shifted index sum b the trace costs up to logs are therefore

    exp((1−α)b) [P₀⁴ n^−1/2 + P₀² n^−2/5],

because P₀ min(i,j) M₀=P₀². The second term includes calibration bias. Keep P₀⁵ exp b≤√n and P₀³ exp b≤n^(2/5); the same omitted-tail and retained-error comparison as 2312G proves A. Normalization absorbs the common epoch scalar and anchor constants. This construction uses no additional drift floor beyond the original two epochs.

## DK2314H · OPEN · Boundary
[Checks](checks/control.py) verify finite identities and costs only. The remaining low-temperature gap is between powers 2α/5 and min(1/10,α/2) for α<1/4. A converse would need to handle intentionally repeated directional measurements, not just independent coefficient noise.
