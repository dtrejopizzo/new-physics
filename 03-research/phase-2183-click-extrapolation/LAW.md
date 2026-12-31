# A strict record comparison by singlet extrapolation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [shared acquisition and risk](../phase-2182-joint-audit/LAW.md), [collective obstruction](../phase-2181-lossy-audit/LAW.md), [ideal binomial test](../phase-2180-source-audit/LAW.md), [exchange symmetry](../phase-2172-exchange-symmetry/LAW.md). Internal proof. Counts, score coefficients, margin and critical value were tuned before the final uniform checks. No priority assertion.

## CE2183A · CONDITIONAL · Experiment
Keep JA2182A–D, replacing N by 88000 independent pairs and retaining 1800 initial calibration pairs. Each two-orbital pair has equal marginal s throughout |s|≤.15 and fixed tensor T, h=−tr T/3. The input singlet probability is S=(1+3h)/4. The test must have size ≤.05 for S≤s₀=.7645 and power ≥.95 at S=.775. Compare scaled unconditional reconstruction risk 2N E|ŝ−s|² throughout h≥.686 with the adaptive separable floor. Keep the independent p in [.47,.53] spectator occupations, independent efficiencies η_i in [.95,1], no false clicks, common occupied z rotation π+δ with |δ|≤.2, logged fair switch and independent signal survival q=.9702.

Use the same raw record as JA2182B. For complete pairs, the initial block always receives clicked π corrections and cube readout. In the main block route a fraction .17 by independent coin of discordant flags to signed uncorrected exchange and use the corrected cube otherwise. Keep detector order for cells, restoring source order for the exchange sign. The audit conditions on the sequence of cell and instrument labels and survival, averaging over switch assignments. Equal independent occupations make the assignment fair conditional on detector flags. Never condition this calculation on the realized estimator.

## CE2183B · PROVED · Exact cancellation
For a missed detector i (no click) write r_i=p(1−η_i)/(1−pη_i)≤.054 for the posterior chance of an occupied site. In a single-click cell indexed by its silent detector i, the mean corrected relative phase factor, clicked side relative to silent side, is

    c_i=(1−r_i) exp(iδ)−r_i.

Let k=−(Txx+Tyy)/2, x_i=Re c_i, y_i=Im c_i. The signed exchange mean is H_i=k y_i by XS2172C: an actual vacancy contributes k sin δ and a missed occupation contributes zero after skew averaging. Write S_i for the corrected single-click singlet mean, Z for the no-click singlet mean. By the same symmetry and independence of the two posterior occupations,

    A_i=S−S_i=k(1−x_i)/2,
    S−Z=k[1−Re(c₁ conjugate(c₂))]/2.

For the second identity multiply both silent phase factors by the same inverse clicked factor, which cancels from the relative cosine. Thus for k>0,

    S₁+S₂−Z = S−(2A₁A₂+H₁H₂/2)/k.

This is a phase-sensitive identity. The product of two exchange means supplies the imaginary part missing from a purely singlet extrapolation.

## CE2183C · PROVED · Independent cells and a uniform mean gap
Use the first 16000 complete double clicks, 17500 complete zero clicks, 15500 complete single clicks per silent detector in the cube branch, and 2960 complete exchange readings per silent detector. If any count falls short, make no declaration. Otherwise hats denote those sample means and B counts singlets in the double clicks. Conditional on availability labels these six samples are independent with laws fixed by their cell. In particular B is binomial with probability S. Define d=.70 and

    Y=Ŝ₁+Ŝ₂−Ẑ + 2(s₀−Ŝ₁)(s₀−Ŝ₂)/d + Ĥ₁Ĥ₂/(2d).

In the region S≥.74, positivity throughout the marginal ball gives (4S−1−.70)/2≤k≤d by XS2172B. We have 0≤A_i≤A=d(.054+.01)=.0448 and 0≤S−Z≤2d×.054, by considering the probability that exactly one missed site was occupied. Put e=S−s₀. The exact mean is

    E Y=S+(1/d−1/k)(2A₁A₂+H₁H₂/2)+2[e²−e(A₁+A₂)]/d.

For .74≤S≤s₀, H₁H₂≥0 and 2(|e|+2A)/d<1. Hence E Y≤s₀. At S=.775 necessarily k=d, so E Y≥s₀+.008127. No assumption about equality of the two efficiencies enters this result.

## CE2183D · PROVED · Moment price
With v(p)=p(1−p), put P=v(S_min−A)/15500, Q=v(S_min−.108d)/17500, R=.85/2960. For the near-null take S_min=.74 and S_max=s₀. For the endpoint take both equal to .775. Bernoulli variance decreases above .5, and XS2172C bounds the exchange second moment by .85. Expanding the two independent products in Y into centered linear terms and orthogonal centered products gives

    Var Y ≤ Q + 2[1+2(S_max−s₀)/d]² P + 4P²/d²
              + [2d²R/25+R²]/(4d²).

Indeed the single-click linear coefficients are 1+2(S_j−s₀)/d, positive over these ranges, and |H_i|≤d/5. The [replay](checks/control.py) records separate variance ceilings for both regions. No Gaussian approximation is used.

## CE2183E · PROVED · Random threshold without an asymptotic tail
Set K=16000 and b=.11. Require B/K≥.752 and B at least the independently randomized rounding of

    12323.90 − K b (Y−s₀).

Round to the adjacent integers with probabilities preserving the real mean. For any fixed binomial success probability let F(j)=Pr(B≥j) on all integers, extended by linear interpolation. Write D for the largest absolute adjacent difference of binomial masses, with zeros outside the support. Then for any independent random real threshold T,

    |E F(T)−F(E T)| ≤ D [Var(T)+1/4]/2.

To see this, round T as above to J. Its variance is at most Var(T)+1/4. On integers both Dj²/2+F(j) and Dj²/2−F(j) are convex in finite differences. Interpolate both linearly, apply Jensen at E J and use that the interpolated square there is at least (E J)². This proves both inequalities and handles thresholds outside the support.

For the near-null replace the double-click success probability by s₀ by monotonicity, then use E T≥12323.90. For the endpoint use E T≤12323.90−Kb×.008127. Apply the preceding penalty with Var(T)≤(Kb)² Var Y. The gate only decreases size. For S<.74 its upper tail is ≤exp(−2K×.012²)<.05. At the endpoint subtract at most exp(−2K×.023²) for gate failure. These additive tail bounds follow by exponential Markov: the centered Bernoulli log moment generating function vanishes with its derivative at zero and has second derivative at most 1/4 (a tilted Bernoulli variance). Integrate twice and optimize the exponent.

## CE2183F · NUMERICAL · Count and arithmetic certificate
Write n=N−1800, c=q²×.95×.47×.53. Lower count means are N q²(.4465)², N q²(.47)², N×.83c for each single-click cube cell and n×.17c for each exchange cell. Indeed pη_j(1−pη_i)≥.95p(1−p). Initial cube pairs only improve the single-click bound. For a threshold k below a lower mean μ use exp[−(μ−k)²/(2μ)] by SC2179F, valid also for independent unequal Bernoulli trials by multiplying their moment generating bounds. A union bound gives failure below .000338821.

For the binomial tails in E the replay fixes a mode mass at 10²⁴ before normalization and propagates outward by successive binomial ratios rounded down. The ratios are at most one, so every unnormalized error is at most K. The difference ceiling uses the largest absolute neighboring difference plus 2K divided by the lower total. Any interpolated tail error is at most 2K(K+1)/10²⁴ < 10⁻¹² by bounding numerator and normalization errors separately. Positive exponentials in denominators use degree-54 lower Taylor sums. The [table](experiments/control.txt) reports the near-null size ceiling .049992640 and endpoint power floor .950678273 including count failures. The far-null gate bound is smaller. All tuning choices are fixed over the covered parameters.

## CE2183G · PROVED · Strict information loss under deletion
Restrict to the isotropic center pair of SA2180F with p=.47, η_i=.95, δ=0 and h=.686 or .70. Let the restricted record retain ancillary flags, survival, settings and double-click data only. No messages from other signal outcomes enter the settings of this fixed acquisition. Force any restricted test to make no declaration above 17100 complete double clicks. The power lost is at most exp[−(17100−ν)²/(2×17100)] with ν=N q²(.4465)² by SA2180G. The truncated record is simulable from 17100 ideal inputs with independent labels. SA2180F's exact integer likelihood-ratio rule and the overflow allowance give maximum restricted power at most .947072145 at size .05, and .948618329 at size .0515.

Consequently no hypothesis-independent randomized simulation from the restricted record can approximate both full-record laws to total variation ≤.0015 (supremum over events). Otherwise running E on the simulated record would give size ≤.0515 and power ≥.950678273−.0015=.949178273, a contradiction. In the opposite direction deletion is exact. This is a one-sided deficiency certificate on a specified two-point subexperiment, and therefore a lower bound on the worst simulation error for any larger experiment containing it with the same record map. A first attempt to exclude .002 did not separate: the relaxed size .052 power ceiling was .949112341. No sharp deficiency is asserted.

## CE2183H · NUMERICAL · Joint result and open boundary
The estimator of JA2182C–D is unchanged except for n=86200 and halves of 43100. The same count-failure bounds follow with initial mean above 1600, pilot mean above 6500, data means above 35000 and reference means above 7500 per half. The replay recomputes the 76 by 76 continuous cover, and the adaptive floor at N=88000, prior radius .052. Scaled unconditional risk is at most 3.222339 throughout h≥.686 against separable floor 3.326019 for the same budget. At .70 the ceiling is 3.102495 and conditional on declaration it is at most 3.263455 by division by the unrounded power floor. The comparator is unconditional. No selection independence is assumed.

This reduces the joint upper budget from 94500 to 88000 pairs (176000 signal electrons plus spectators), below the previous 89001 necessary for a double-click-only audit. The general lower budget remains 25860 by LA2181D. The comparison proves the utility of additional records in this experiment, without a universal detector claim. Next determine whether an analogous strict loss persists on a continuous family when the marginal itself varies and calibration is a nuisance, instead of a fixed center subexperiment. Independent priority, latency and gate validation remain open.
