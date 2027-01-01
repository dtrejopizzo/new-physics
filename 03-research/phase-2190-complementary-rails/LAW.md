# Certifying detector dependence while retaining the source record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DP](../phase-2189-dependent-paths/LAW.md), [IP](../phase-2188-independent-path/LAW.md), [BG](../phase-2187-blind-gates/LAW.md), [RF](../phase-2186-redundant-flags/LAW.md), [continuous orbital model](../phase-2184-orbital-orbit/LAW.md). Internal results, priority open.

## CR2190A · CONDITIONAL · Fixed-charge standard
Use DP2189A with both private failure probabilities ≤.01 and arbitrary feasible within-site dependence. Keep independent fresh pairs, independent site masks given the common live bit L of mean λ≥.95, spectator occupations O_i of load .47≤p≤.53, symmetric independent jitter ≤.2 rad and common offset ≤.2 rad. The two positive-band orbital registers have equal unknown marginal s with |s|≤.15 and fixed T physical throughout this ball. Write h=−tr T/3. Complete signal survival is independent with probability q²=.9702².

After the controlled phase interaction apply RF2186D's controlled swap to a fresh one-electron two-rail pointer for each attempt, before the private gates. Read both rails. A fresh independent fair swap bit R per pointer makes the incident rail J=O_i XOR R. Decode with R on a hit. Assume ideal preparation and writing, no dark or wrong-rail hits, and independent downstream detector successes given incident rails and live masks, with stationary rail-specific efficiencies ≥.95. The original spectator need never be destructively measured. The controlled swap preserves charge and only writes a number projector. Tracing the spectator gives the same classical occupation mixture because the control sectors are orthogonal. No arbitrary orbital state is copied.

## CR2190B · PROVED · Erasure reduction
Conditional on the entire occupation string, the vector of incident rail indices is uniform product. After discarding R except to decode, the hit pattern is therefore independent of the occupations, jitters and conditional signal preparation. Effective efficiencies are arithmetic averages over the two rails. This reduction requires gates insensitive to the randomization except through the incident rails. On a hit the decoded occupation is exact, including vacancy. A miss is a marked erasure.

Use two bypass pointers at each site. For bypass live probability y and efficiencies e,f the site reports with probability y[1−(1−e)(1−f)]. Thus pair availability is at least

    ρ=(.99 × .9975)².

Use only these bypasses for source inference throughout. The ordinary branch may completely share its private failures with the bypass. The guarantee survives because erased pairs are discarded independently of the physical variables. Conditional on accepted indices the retained signals and labels have their ideal law, by product factorization. In contrast, the single-rail experiment of DP2189F admits identical full outputs for different source classes at these caps. This compares specified records with different hardware.

## CR2190C · PROVED · Identifying the gates
For the first 1500 pairs add two ordinary pointers per site behind L and the ordinary private gate U. Denote bypass gate by V. For hit indicators H,K in the same branch the efficiency of H is Pr(H|K), since K certifies branch survival. Cross-site ordinary hits give λ=Pr(H₁)Pr(H₂)/Pr(H₁H₂). Dividing ordinary, bypass and within-site cross-branch hit rates by their attempt efficiencies and by λ wherever ordinary is involved gives x=E U, y=E V and w=E UV. The covariance is w−xy. This uses the fixed charge, including on vacant shots. No p enters the inverse. With m reference pairs all ratios have denominators above .7, so plugging frequencies clipped in the denominators at .7 gives mean squared error O(1/m) by Lipschitz continuity. Use physical bank indices under the fair assignment switch.

## CR2190D · PROVED · A finite test on a specified bank
Before inspecting outcomes select physical bank one. Retain the first 1200 of the initial 1500 pairs with either ordinary pointer reporting at bank two, regardless of signal loss. This certifies L=1 and leaves bank one's private law intact. The selection probability is ≥.95×.99×.9975. The binomial shortfall is below 10⁻⁶ by the exponential bound in H. On shortage do not reject.

For branch attempt OR efficiencies u,v≥.9975, the conditional probability of both branches silent at bank one is

    π=(1−xu)(1−yv)+uv Cov(U,V).

Under Cov≤0 it is at most (.012475)². At Cov≥.006704431 it is at least .9975²×.006704431. This alternative includes the positive extremizer at the single-rail impossibility threshold. Declare positive dependence for at least three double silences. Conditional on reaching count, the trial law is binomial by independent marked selection. This tests a specified positive alternative. Nonrejection does not certify independence, and the test is not a scan over banks.

## CR2190E · PROVED · Joint source test and continuous reconstruction
Keep the first 19500 complete bypass-reported double vacancies for the singlet test. They enter the same cube measurement in both blocks. The count mean is at least Nρq²(.47)² for N=100000. Shortfall costs below 1/140000, with no declaration on shortage. Their singlet parameter is exactly (1+3h)/4, hence ≤.7645 under h≤.686 and .775 at h=.70. Allocate .049 size to this test. Declare above 15006, and at equality randomize with probability (.049 minus the strict upper null tail) divided by the null mass at equality. The gate test consumes at most .001 size. Union bounds apply even though both decisions use overlapping records. Joint power refers to the intersection of both alternatives.

For continuous estimation, the complete reported double vacancies alone permit ordinary Pauli tomography of s with O(1/N) squared risk, since the vacancy branch undergoes no rotation and has probability bounded below. A zero return for an empty sample costs exponentially little by binomial thinning. The OO2184G prior lower bound persists since the ancillary operations are input-independent channels on the incoming pair with a fixed environment. Thus the minimax order is 1/N even at perfect gate correlation. The sharper finite comparison below uses more branches.

## CR2190F · PROVED · Shared finite estimator
For h≥.686 use RF2186F–G's estimator, taking complete reported pairs only. The first 1500 pairs estimate the activation fraction by both decoded bits and supply cube outcomes. On the remaining 98500 allocate a .17 signed exchange pilot on discordant occupations, otherwise correct occupied registers by π and measure the cube. Use RF's estimated angle, transverse divisor .992 and ball projection. Set the estimate to zero on any empty required count. The gate diagnostic never alters routing.

By B the ideal formulas of RF hold with x=p and zero label error. Retain its conservative moment and angular allowances. Each inverse-count bound F(j,r) becomes (1+3/(jρq²r))/(jρq²r), since the count is binomial with event probability at least ρq²r. The smallest mean exceeds 1350, so the same empty-count allowance suffices. Conditional on routing counts the samples have the ideal branch laws. The scaled bias coefficient is 2N(.15)²=4500. These are the only changes needed in the RF bound. Revealing rotations and losses still gives the restricted separable comparator its ideal information upper bound, so the prior floor 3.326019 transfers as in IP2188G. It applies to unconditional risk only.

## CR2190G · NO-GO · A common error before encoding
Suppose every pointer instead writes O_i W_i with the same unobserved independent Bernoulli writer-live bit per site, after the physical phase interaction. Downstream gates can all be perfect. BG2187F at p=.53 and c=√.97 has writer failure .47(1−c)/(1.06c)<.01. Compare to p'=.53 times writer survival, perfect writer, no jitter and the contracted source. The labelled signal laws for O_i W_i coincide by BG2187F, with h=.70 and .686 respectively. Every randomized complementary record is a common channel of those labels and signals. Thus even perfect gate calibration and unlimited repetitions cannot certify the source under this writer model. The obstruction is a wrong logical bit, distinct from erasure.

## CR2190H · NUMERICAL · Accounting
[Exact rational replay](checks/control.py), [results](experiments/control.txt). Gate size ≤.000943 and power ≥.986513. Source power ≥.966286. Joint power ≥.952800 by adding the unrounded bounds and subtracting one. Scaled unconditional risk ≤3.257145, endpoint risk conditional on source declaration ≤3.264457, and conditional on both declarations under both alternatives ≤3.310663 by dividing the endpoint bound by the respective power floors.

The 1500 reference pairs are included in the 100000 pairs. Charge cost includes 200000 signal electrons and 406000 prepared pointer electrons, plus spectator preparation. There are 812000 rail detection opportunities, 406000 controlled writes and up to as many random swaps. No physical timing or independent priority certification. This is a pair-budget result. The next dependency is an independent check on logical writing without a trusted copy of the same bit.
