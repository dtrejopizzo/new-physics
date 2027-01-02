# Blind calibration without transferring a gain
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SC2604E](../phase-2604-self-calibration/LAW.md), [BS2603B](../phase-2603-blind-stopping/LAW.md), [PM2595B](../phase-2595-mismatch/LAW.md). Reopen 2604-5 by dispensing with the separate pilot. Scope is the routed score, not the unrestricted quantum state.

## UT2605A · CONDITIONAL · Unequal routes
Use the geometric hidden column experiment of GM2602. For each selected data route i versus slot 0 allow its own stable hit probability q and complex amplitude C, with 0<|C|≤q/2. At axis α the signed score has mean Re[C exp(i(φ+xβ_i+α))] and second moment q. Assume the same response for both types x=0,1 on that route. This includes different static PM2595B packet overlaps, losses and phases across routes provided that formula holds for each and fresh shots are conditionally independent. The physical drift is common within the active candidate pair. No equivalence across routes or transfer from a data-data pilot is used.

Take one signal then one standard per candidate using independent fair quadratures as in RM2601C. A product hit occurs with probability s=q². Given hits and path the complex products are independent, bounded by four and have means μ exp(iβ_i) on active pairs and zero otherwise, μ=|C|²/q². Indeed the complex responses multiply as C times its conjugate. Define U=sμ². All these scales are unknown. Each row costs 2L six-electron shots. Run the following rule separately on fresh rows for each coordinate.

## UT2605B · PROVED · Parallel scans and a fallback without a scale pilot
All tests use the same stream from its beginning. For j=1,2,... let k=2^j. For each scale divide rows into successive windows ending when all columns have k hits, using the first k hits of each column. For window w≥1, test every column mean with radius

    t = sqrt(4096 log(10⁴ L j² w²)/k).

In parallel use the first Lk hits per column from the start and sum the L column means, with radius

    t' = sqrt(4096 log(10⁴ j²)/k).

At each row process every newly completed test (only finitely many). Skip radii above one. Stop at the first modulus ≥16 times its radius and normalize, breaking ties deterministically.

Given the full hit pattern and path, all target means are nonnegative multiples of the same unit phase. The centered component estimate in BS2603B bounds each complex deviation beyond its radius by 4 exp(−k radius²/256). For the sum this follows by multiplying L²k component moment bounds with weights 1/(Lk), giving the same variance proxy 16/k in the exponential moment and admissible Chernoff parameter k times radius/64. Thus the chance of any failure is below 1/10000 by summing both grids (use Σ j⁻²≤2). The accepted direction has chord error ≤1/8 otherwise. The summed risk is at most 2(1/64+4/10000)<1/16. The error event is simultaneous; the expected time proof below does not discard exceptional paths.

## UT2605C · PROVED · Expected rows
Put b=1+log(1+log(1/μ)). Constants below are absolute. For the pooled grid a dyadic k₀ of order b/μ² suffices for t'≤μ/256 thereafter: substitution gives log j=O(b+log log A) for k₀ rounded up from A b/μ², and increasing A absorbs this term. Radii decrease thereafter. Let K=Lk. Among the first n=floor(K/(2s)) rows, with probability ≥1−(L+1)exp(−K/32), no column exceeds K hits and at least K/8 active hits occur. Indeed hit flags are independent given the path. For the upper tail use multiplier 2 per hit as in BS2603C. For the lower tail use exp(−count), giving exp(K/8−ns/2)≤exp(−K/32) for K≥8. The conditional pooled modulus is then at least μ/8. Failure to trigger at this scale requires a deviation ≥μ/16 or the bad flag event. Its probability is at most

    (L+1) exp(−K/32) + 4 exp(−kμ²/65536).

The completion time of K hits in all columns has second moment O((K/s)²): above 4K/s the tail is ≤L exp(−ns/4) by BS2603B, and summing (2n+1) times this bound gives the claim since K≥L. Charge completion at k₀, then at each doubled scale charge its completion time only if the preceding pooled test failed. Cauchy-Schwarz and the displayed exponential tails give a convergent sum bounded by C L b/U. This proves almost sure termination, including for arbitrary exogenous location paths.

For slow refresh put ℓ=log(2L) and take an analysis-only dyadic k of order (ℓ+b)/μ² large enough for t≤μ/32 through w=L. The same substitution proves existence. Expected window length is ≤C k/s by the hit tail since k≥ℓ. For δ≤1/2 the chance of no refresh within the window is at least exp(−C δ k/s) by Jensen. Conditional on its hits and a constant path the active column triggers except with probability ≤4 exp(−kμ²/1024)≤1/2 by enlarging k. Thus each window, given previous windows of this scale, succeeds with probability ≥p=exp(−C δ k/s)/2. Use potential windows irrespective of other tests. Expected rows through first success or L windows are at most C k/(sp). To cover failure of all L, the pooled stopping time has second moment O((L b/U)²): repeat the doubling proof in L² using the fourth moment O((K/s)^4) from the same tail and the fourth root of each failure probability. Hence residual expected cost ≤C L b exp(−Lp/2)/U≤C b/(Up). Altogether

    E rows ≤ C min{L b, (ℓ+b) exp[C δ(ℓ+b)/U]} / U

for δ≤1/2, with the first bound always valid. These are upper bounds for a score rule. They do not identify the sharp intermediate exponent.

## UT2605D · NUMERICAL · Accounting
[Checks](checks/control.py) test scalar envelopes and the stopping intervals below. The large constants do not establish a laboratory budget.

## UT2605E · NO-GO · Why a constant blind overhead cannot hold for these scores
Restrict to L=1 and the fixed paired record in A with q fixed. The independent uniform origin of each pair erases the single-shot mean. Given both axes and both hits the two signs have probabilities (1+σ₁σ₂ μ cos(β+α₁−α₂)/2)/4 by averaging the common origin. All other outcomes have the null law. Relative to μ=0 each row likelihood ratio therefore has second moment ≤1+sμ²=1+U. The same bound applies given past records. An independent second route of fixed known law cannot help.

Any rule with chord risk ≤1/16 distinguishes β=0 from π by nearest direction with error ≤1/32. Take μ_j=1/(4j!), U_j=sμ_j², and suppose eventually both expected times are ≤ε log(j)/U_j for ε=1/32. Set N_j=ceil(8ε log(j)/U_j). By N_{j−1} the total variation between opposite laws is o(1), since each squared likelihood moment relative to null is ≤exp(N_{j−1}U_j)=1+o(1). Thus under phase zero the chance of a correct zero decision by that earlier time is ≤1/32+o(1). By Markov and the error bound, the event of stopping in (N_{j−1},N_j] and deciding zero has probability ≥1/2 eventually under phase zero. Cauchy-Schwarz transfers this to null probability ≥exp(−N_j U_j)/4. The sum diverges because 8ε<1, contradicting disjointness. Null termination was never required. Since log(1+log(1/μ_j)) is comparable to log j by bounding j! between (j/2)^{floor(j/2)} and j^j, the worst-phase expected cost is Ω(b/U) along a sequence, matching C for L=1. This is a uniform-adaptation obstruction, not a pointwise lower bound or a restriction on receivers with an additional informative pilot.

## UT2605F · NUMERICAL · Replay
[Receipt](experiments/control.txt) uses exact rational inequalities. Priority and the full-output unequal-transfer converse remain open.
