# Fixed assignments with drifting joint vacancy ratios
## Record check
[2333 F](../phase-2333-fixed-wiring/LAW.md) required stable ratios. Searches across the project including context for gain-weighted masks, vacancy ratios and negative-frequency references located that boundary. [Screen](bibliography/). The change is to estimate gain-weighted exposure during signal acquisition. It is unnecessary to infer the mask process at each attempt.

## DW2334A · CONDITIONAL · Scope
Use [2332 A](../phase-2332-correlated-masks/LAW.md) with fixed assignments as in 2333, dropping Q_i=C_i H. The four conditional vacancy probabilities Q_i(r,s) can drift arbitrarily and covary with the predictable physical gains. They are fixed before private settings and independent of current ideal outcomes conditional on the past and nuisances. Keep the exact flag, matched thermal blanks, known positive compact temperature interval, complex Lipschitz profiles with slack and the two aggregate floors. Negative modulation of a capture row is allowed under the original slope and peak caps. Incident excitations still have positive frequency relative to the edge. Rates suppress fixed log powers.

## DW2334B · PROVED · Threshold
For fixed positive margin g=max(2κ−1,κ−√v)≥g₀>0 the worst expected absolute error for the normalized bare late-bin probability has order

    max(n^(−2α/5), (v/n)^(1/8)),    α=arctan(θ)/π,

up to logs uniformly in v in that region. At g≤0 it stays of constant order. The two lower bounds and the nonpositive-margin erasure follow from the stationary submodels in 2333B–C. The positive upper bound uses only private waveform choices, with no pre-readout swaps. No uniform claim as g₀ tends to zero follows.

## DW2334C · PROVED · The quantity to learn
Write λ_i=η_i1 η_i2 |g_i1 g_i2|² for physical gain and define, over the signal epoch of length N comparable to n,

    B_rs = N^−1 Σ_i λ_i Q_i(r,s),    B_bar = (Σ_rs B_rs)/4.

Every B_rs has a fixed positive floor by 2333B and the signal activity promise. For a given pair of private polarized probes estimate each successful observed vacancy product Y Z_1r Z_2s as in 2333E, retaining the four cell scores separately. Here Z_jr is one minus the recorded bit. After polarization and strength extrapolation its conditional mean is λ_i Q_i(r,s) times the same cell's ideal joint click functional at unit scalar gains up to negligible bias. Constant and one-bit terms disappear under the two independent phase averages. This also applies to equal arguments, using the fourth-root polarization of [2330 C](../phase-2330-noisy-bin/LAW.md). Responses at zero strength are linear in each gain power, even when higher-strength survival is nonlinear.

Use private inverse selection for all labels so the integrated multiplier is B_rs for every term. The ideal cell functional for each fixed probe is independent of i conditional on the calibration design. Multiplying the integrated means by W_rs=B_bar/B_rs and summing with signs (−1)^(r+s) therefore produces exactly the desired common-gain functional by 2309B. This statement is pathwise about sums of predictable means. The weights themselves need not be predictable. An unweighted dark-run mask average would not give B when gain and mask drift together.

## DW2334D · PROVED · Pilot and reference leakage
In calibration use only the two physical blank slots for paired moment queries, as in 2333D. The phase averages condition on the mask, so the monitor factor is λ_i Q_i(1,1) times the anchor factors. The single-rail thermometer and paired floors still work by 2333D without ratio stability. Use the stopped pilot P of [2314 B](../phase-2314-detail-sketch/LAW.md) for the anchor-normalized centered profile G of each rail. The candidate-temperature proxy of 2322D differs by O(n^−1/2) in Lipschitz norm. On an event with failure O(n^−6),

    ||P−G||∞ = O(n^−1/6),    ||P−G||_(H¹₀)* = O(n^−1/3),

and P has a positive modulus floor and bounded slope up to logs. For the second assertion take pilot mesh k comparable to n^(1/6). Apply [2313 D](../phase-2313-replica-calibration/LAW.md) to each normalized sine of index l≤k. The conditional variance bound is O(k l²) and range O(k³). Bounded martingale concentration uniformly over stopping prefixes gives coefficient noise O(√(k/n) l+k³/n), including the monitor error by its fixed floor. Squared summation with l^−2 weights gives root O(k/√n+k³/n). Above k use the sup error divided by k in L². The deterministic approximation uses the O(k^−2) weak bound of 2313B. This proves the displayed bounds with log allowances.

Take a smooth compact interior real unit L² bump u with factorial-square derivative bounds as constructed in 2329B. Put w=u exp(−2πiJx), J=ceil(log^6 n). Query w divided by conj(P) in the analysis-row convention. Before scalar gain and after zero-strength extrapolation the effective vector is a fixed nonzero anchor scalar times w conj(G/P). Its overlap with any positive-frequency H¹ amplitude f is bounded by O(n^−1/3)||f||_{H¹}. Indeed the positive line Fourier tail of w is negligible by the integration-by-parts bound of 2329C. Pair the residual against w times f divided by the pilot with appropriate conjugations. This zero-trace test has H¹ norm at most polylog times ||f||_{H¹}. The estimate holds with a Hilbert spectator by duality. In contrast the thermal quadratic form μ_j of this vector is bounded below by a positive constant: the multiplier tends uniformly to one below −πJ, the remaining norm of w is negligible, and the pilot sup error tends to zero.

## DW2334E · PROVED · Simultaneous exposure meter
In every signal block reserve a fixed private probability for the two reference probes of D. Use diagonal polarizations on both rails, logarithmic attenuations and randomized interpolation as in C. All four scores have polylog range, and their weighted sums divided by N have errors O(n^−1/2) around the summed predictable means by martingale concentration with failure O(n^−6). Acquisition labels use the complementary probability with inverse weighting. This is a pilot-fixed measurement schedule for the whole epoch.

For these probes every unit-gain joint functional in C equals

    Pr(Y=1) μ₁ μ₂ + O(n^−2/3).

For two blank slots this is exact. For a signal slot use [2309 B](../phase-2309-heralded-pair/LAW.md). Each non-background term contains a squared overlap on at least one rail with a filtered positive-frequency amplitude. D bounds it by O(n^−2/3) times the squared incident H¹ norm, since hole filtering is contractive there. The other coordinate uses a bounded contraction or a bounded vector, and the ensemble has a fixed mean energy bound. The common leading term has a positive floor by D and the success floor. Consequently the four empirical scores estimate a common unknown positive constant times B_rs to O(n^−1/2). Divide their average by each real score with a fixed lower-denominator safeguard. This estimates W uniformly to O(n^−1/2) on the good event. The common constant, which depends on the unknown sea and source, need not be fitted.

## DW2334F · PROVED · Random weights and rare counts
Apply [2331 C–F](../phase-2331-noise-frontier/LAW.md) to the acquisition terms. The summed mean error from the fitted ratios is O(R/√n) before shifted amplification as in 2333E: the true functional per normalized label is bounded and there are at most R labels up to logs. The monitor weights multiply only the integrated means. For the centered fluctuations it would be invalid to insert the fitted ratios inside a martingale bound. Instead decompose the four accumulated centered cell sums in the deterministic basis obtained by expanding a weight matrix about entry 00, as follows.

* The constant matrix contracts the signed vacancies into a product of two differences.
* Each first difference multiplies a single vacancy times a difference on the other rail.
* The mixed difference multiplies a product of two vacancies.

All four sums use the same sampled label, phases and strength nodes in each block. Center each of the four basis scores at its own predictable mean. On the good event the coefficients of these already accumulated sums are respectively O(1), O(√v+n^−1/2) and O(v+n^−1/2). This follows from 2333F applied to the λ-weighted average of Q with positive floors and the fit in E. These are deterministic bounds up to logs, even though the coefficients are random. Multiply the bounds by the unconditional root second moments of the centered sums, using the triangle inequality on the good event. No independence of fit and acquisition is used.

Explicitly put p=max(√v,n^−1/2) and L_j equal to the sum of the two ideal bits on rail j. The constant basis squared score before rescaling is bounded in conditional expectation by the flag times L₁L₂+√v(L₁+L₂)+v after averaging the mask. For the single-difference bases the corresponding cost is at most L_j+√v and for the last at most one. After multiplying by squared coefficient bounds and summing, the cost is at most a constant up to logs times

    Y [L₁ L₂ + p(L₁+L₂) + p²]

in the ideal conditional average (retain Y in every basis). The same bound prices the centered sums since conditional variance is bounded by the raw second moment. This is exactly the comparison needed by 2331E, with five cutoffs as there. The extra n^−1/2 floor contributes at most n^−1/4 in final risk. The remaining common factor B_bar has a fixed positive floor, so the two-mass clipping argument of 2327F applies. Exceptional histories cost bounded loss. This completes B.

## DW2334G · NUMERICAL · Limits
[Controls](checks/control.py) check gain-weighted ratios, basis decomposition and failure of unweighted calibration on finite histories. Full proof and priority audit remain open. This result assumes matched physical probes and a predictable mask acting only after capture. It does not cover setting-dependent noise, an unknown shifting bath or a shrinking exposure margin.
