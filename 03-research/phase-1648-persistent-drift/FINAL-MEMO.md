# CLOSED · Persistent trains with blind attenuation and phase curvature
## Record check
[Screen](bibliography/). Reopen [1647 D](../phase-1647-persistent-source/FINAL-MEMO.md). Grid and highlighted length selected after analysis. Priority OPEN.

## PD1648A · PROVED · Matched marginal benchmark and controls
Use the 1647 continuous moment prior, unit-or-zero realization, 100000 slots, b copies per independent train and raw capture at t=.95. Allow arbitrary extra exogenous vacuum attenuation down to l in each individual rail and slot. The phase in a train is any real lift with second differences bounded by κ plus additive jitter of absolute value at most j per slot. More precisely the bound applies before adding jitter. Paths are independent of signal and private settings and may be fixed adversarially. Condition on them throughout. The prior center is D=cI, c=.16, and v≤V=E||M−D||²≤V₀ as in 1642.

As in [1623 A](../phase-1623-survival-calibration/FINAL-MEMO.md), every classical adaptive protocol with one local effect per slot in the span of identity and one-body bilinears has exactly zero prior risk reduction at optimum. Expand any path of effects on the independent input slots conditional on latent amplitudes. Each slot contributes at most two source fields, whose moments are amplitude independent including vanishing odd moments. Remaining bath terms can correlate across time without introducing amplitude dependence. Thus the entire record is independent of M and the center attains risk V. This holds for the same persistent preparation. It excludes coincidences and quantum memory across slots.

Work henceforth on the vacuum component of 1638. Use 1647 local Walsh or complementary reports W with the same fixed normalization t, and R equal to the observed double-survival indicator divided by t². Let u=E R, q=(t−l)/(t+l). Then (l/t)²≤u≤1 and
    E W=u β exp(iφ) z,   1−q²≤β≤1.
Indeed on the two rail pairs (1,3),(2,4), u is the product of arithmetic mean powers divided by t². The coherence uses geometric means instead. Each geometric-to-arithmetic ratio is at least √(1−q²).

Conditional on survival, each complementary block mass differs from its equal-power value by a factor 1±δ₁δ₂ with δ the two signed pair imbalances (difference divided by sum), |δ|≤q. Walsh effects have equal squared minors within each complementary block by the six rows of 1624 B, as do complementary projections. Thus the diagonal part of every success probability grows by at most 1+q² relative to the equal-power conditional law. Phase reversal cancels the linear part in second moments. Averaging independent disk angles gives diagonal complex second moment and zero pseudo-moment. Hence E WW*≤u H I, H=(1+q²)h with h=32/(3t²) or 8/t² respectively. Conditional on the full survival mask the mean of W is R β exp(iφ) z. No pilot or known loss path is used.

## PD1648B · PROVED · Overlap bound with a measured control
Let T be the oriented quartet mean of 1647 per train and S the same mean replacing all four reports by R. Compute in quadratic time: bin symmetric pair tensors by index sum, add the outer products of bin totals and subtract each pair self-product, then divide by N oriented rows. Equal-sum distinct pairs are disjoint. The same identity applies to the scalar control.

For sorted quartet positions i,i+a,i+d,i+a+d with a<d, the phase contrast is a sum of ad second differences plus four jitter terms, by telescoping twice. Its absolute value is at most θ=κ(b−1)²/4+4j. Pairing reverse orientations gives a real multiplier. Set ρ=(1−q²)⁴(1−θ²/2) and assume ρ≥1/2. Given M and mask, E T=G M with ρS≤G≤S by the cosine bound. Put m=(1+ρ)/2. Since R is nonnegative and independent of M in vacuum, the prior-averaged second moment of T−mSD is at most that of T: the correction is ||D||² E[m² S²−2mSG]≤0.

Let a,d,f now denote maximum oriented-row incidences for one ket index, one ket pair, and one ket plus one bra index as computed in [checks](checks/). Set r=floor(100000/b). For a fixed first row the four factors u multiply to its expected survival weight. Each distinct index in the second row adds at most one further factor u≤1. Opposite-side overlaps vanish as in 1647. A matching shared index replaces a unit-vector contraction by a second moment bounded by H after extracting u. For clarity the one-side factors for zero, one and two matches are bounded by 1, 3H/2 and 3H²: partial contraction of the symmetric projector with a unit vector has trace 3/2, and the full projector has trace three. For zero amplitude only identical rows remain. There are at most 4a single matches, 2d same-side doubles and 4f split doubles. Three matches force identity. Averaging over first rows and using unit probability 3c after prior averaging gives
    E||T||² ≤ E S · r U,
    U={3c[1+(6aH+(6d+9f)H²)/N]+9H⁴/N}/r.
This retains the factor E S even for adversarially varying transmission.

## PD1648C · PROVED · Blind risk
Use the average of T−mSD over trains, times w, added to D. Write μ for the train average of E S and γ for that of E G. Then (l/t)⁸≤μ≤1 and ρμ≤γ≤μ. Given M the trains are independent on the fixed path. The average variance after prior integration is at most μU. Its mean before scaling is γ(M−D)+(γ−mμ)D. Thus the squared risk before clipping is at most
    V−2wρμv+w²μB,   B=V₀+3c²((1−ρ)/2)²+U.
Choose w=ρv/B. Projection onto the radius-four ball and the global raw noise allowance ε of 1638 give a recovered fraction at least
    (l/t)⁸ wρv/V₀ − 64ε/v.
All parameters used are public box bounds or prior constants. The excess loss budget is charged to all slots, including failed detections.

## PD1648D · NUMERICAL · Scope
[Exact sweep](experiments/local.txt) uses κ=1/50000 radians per slot squared and j=.01 radians, illustrative assumptions with no hardware validation. At b=160 (625 independent draws), powers [.90,.95], the passive fraction is at least .186500 and the complementary fraction at least .230407. At [.80,.95] the floors are .067878 and .083900. These exceed the independent-quartet ceiling on a different preparation. On this same preparation they bound improvement over the one-body local benchmark. Comparing two achievable floors does not order the two receivers. All signal-subspace strategies, physical calibration of the phase box and implementation costs remain unresolved. Next test a stronger matched benchmark retaining complete signal-subspace records, rather than comparing to single occupations alone.
