# Two finite-shot regimes for pair latency
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BL](../phase-2371-band-latency/LAW.md), [LL](../phase-2368-log-law/LAW.md). Shift, timing, thresholds and shot counts chosen after design. Neither regime settles unshifted n=1.

## SL2372A · CONDITIONAL · Experiment
Use BL's sea, dimensionless time and private independent fresh single-electron trials. No holes, label side channel or shared preparation memory. Measure a binary early effect once per trial. The null may use prior records and independent apparatus, subject to BL prefix locality conditional on each history. The ideal target resets. No detector loss, calibration cost or claim of available electronics. For the negative result also allow arbitrary joint measurement on predetermined product outputs.

## SL2372B · PROVED · Vacancy certificate
For the original LL plane take normalized basis √30 g and √840 (t−1/2)g. LL2368D's beta formulas show its positive Gram matrix is an integral of outer products of (1,−i√28 v/3) with weight
    30 λ(v−n) (π/2) sech²(πv) (v²+1/4)²/4.
For integer n≥2 this decreases in Loewner order with n. At n=2 the weight is bounded by
    30 (44/7) (v²+1/4)² exp(−6 dist(v,[0,2]))/(4·160000)
using sech²≤4 exp(−2π|v|), λ(y)≤min(1,exp(2πy)), exp(12)>160000. Its determinant bound is (28/9)(I₀I₂−I₁²) for moments of the majorant, below 0.000007 by direct integration in the checks. This determinant bounds the probability b of an empty pair on the sea by the Slater rule (squared norm of the two added positive projections wedged together). Adding a single positive packet further projects both off that occupied direction and cannot increase the determinant.

## SL2372C · NO-GO · Original carriers n≥2
Compare the ideal pair channel with zero-delay identity. The no-jump overlap with each pure input is 1−cb where b is its empty probability and c=1−√(1−1/n²)<.135. Using the no-jump environment as the identity purification, the overlap for N product trials is at least (1−.135·.000007)^N. The trace distance after discarding environments is at most √(2N·.135·.000007) by the two-vector trace distance and Bernoulli inequality. The same bound holds for classical adaptive choices with immediate measurements: conditional classical square-root affinity is at least the purification overlap by measurement Cauchy–Schwarz, multiply lower bounds down the history tree and use total variation ≤√(1−affinity²). For N≤100000 distance is below .44, so equal-prior success is below .72. This rules out 1% errors against the entire faster class for these carriers. No coherent adaptive query bound is asserted.

## SL2372D · PROVED · Translated target
Change the plane explicitly. Set a=.4, K=20000 and multiply both LL n=1 modes by exp(iKt), keeping p=1. Test d≤.2 through x=a. Define e on (0,a) by normalizing t(a−t) times the common phase exp(iKt−i log(t/(1−t))). Define h on (.6,1) using the reflected polynomial and the same phase. Let r be a unit combination of the first four Dirichlet sines on (0,a) multiplied by exp(iKt), orthogonal to e and the two plane vectors (solve three homogeneous constraints). Extend by zero. Use BL's hopping effect with r,e.
For the shifted projector P, PL2370D's kernel gives
    ⟨e,Ph⟩ = 900 (X²−28Y²)/a⁵ = −18364/78125,
where X=a⁴/12−a⁵/20 and Y=a⁵/20−a⁶/30−X/2. The cross coefficient for the empty sea is thus greater than .235/2 in BL's response. For the filled sea choose plane basis f₁ along Pe and f₂ orthogonal. The anticommutator of a(f₁)(1−N₂) with a*(h) has expectation differing from ⟨f₁,h⟩ by at most twice the trace of the negative Gram matrix, by the CAR and Cauchy–Schwarz on the two occupation entries. This trace is ≤2·100²/K²: before shifting both normalized modes have derivative norm ≤100 by differentiating their explicit polynomials (the phase derivative cancels t(1−t)), then use Plancherel. Hence real target response on (r,h) exceeds (.235−.001)/2. The null response there vanishes exactly by BL.

## SL2372E · PROVED · Physical band inputs
For each random equiprobable sign σ take the auxiliary unit vector v=(r+σh)/√2. After demodulation its derivative norm is ≤33. Indeed r costs ≤4π/a, and h costs ≤√10/a+√10/(.6a)<22 from polynomial derivative and phase. Combine in quadrature on disjoint supports (the checks use the 4π bound). Multiply its spectrum by a smooth taper in [0,1] equal to one on [10000,30000] and compactly supported in (5000,35000), then normalize to obtain f. By Plancherel the omitted norm is at most 33/10000 and ‖f−v‖≤66/10000. These are actual pure added electrons. Energy is below 35000 ℏ/T. The auxiliary vectors need not be positive energy.

## SL2372F · PROVED · Decision
For binary outcome Y score σ(Y−1/2). The mean equals half the difference of diagonal responses on the two physical packets, since the common sea baseline cancels. For any effect the BL response norm is at most 2 by subtracting half the identity before both brackets. Replacing the unit vectors by their auxiliary versions changes the mean by at most 4·66/10000<.027. The auxiliary mean is the real cross response. Thus conditional null mean ≤.027 and target mean >.089. Decide target above average .058 over 4000 trials. Conditional range one gives each error ≤exp(−2·4000·.030²)<.001 by Hoeffding's martingale bound. This separates a specified delayed channel from all d≤.2 under A. It neither resolves infinitesimal delay differences nor demonstrates an information gain over signal-subspace benchmarks.

## SL2372G · NUMERICAL · Controls
[Checks](checks/control.py) certify polynomial integrals, rational margins and positive exponential sums. Priority and experimental feasibility remain open.

Check correction: a preliminary derivative comparison used three sine frequencies, then omitted the factor 1/2 in the squared norm of the normalized sum and failed. The final check uses four frequencies and the normalized sum.
