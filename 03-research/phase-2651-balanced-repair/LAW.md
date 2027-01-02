# Repairing the weak coordinate with paid standards
## Record check
[Screen](bibliography/), [JS2650](../phase-2650-joint-scores/LAW.md), [CS2649](../phase-2649-score-compression/LAW.md), [PT2644](../phase-2644-peak-tomography/LAW.md). Reopen 2650-6 with two settings, full-ball risk and biased competitors. Priority open.

## BR2651A · CONDITIONAL · Experiment
Use the Paper 02 incident two-packet Bloch ball and PT2644 capture with fresh independent copies. Loss is squared trace distance, equal to squared Euclidean Bloch error divided by four. Report the square root of worst-case expected loss. Benchmark: 100000 unknown copies with JS2650's fixed tilted Y setting (derivative coefficients 0.0008,1,0), all four words, known exact instrument, any estimator. Competitors must learn their affine response, including offsets. Assume access to prepared signed Pauli-axis states and specified settings. No trial is reused. Loading and synthesis costs are not included.

## BR2651B · PROVED · Hard alternatives
Take equal prior on the incident Bloch vectors ±v, v=(0.6,0,0.0624). For the fixed instrument write the four laws as p±Dv. Let A=Σ_i √(p_i²−(Dv)_i²). For N copies the affinity is A^N by independence. The posterior-mean estimator minimizes squared error. With the two product masses P,Q, its Bayes risk is

    ||v||²/4 Σ 2PQ/(P+Q) ≥ ||v||² A^(2N)/4.

Indeed the posterior sign variance is 4PQ/(P+Q)² and Cauchy–Schwarz bounds the squared affinity by the sum displayed. The estimate lies in the ball. The same lower bound therefore applies to worst-case risk, including estimators using independent randomization. D certifies root risk above 0.18. The direction approximates the weak inverse-information column and was chosen after inspection.

## BR2651C · PROVED · Two-settings estimator
Use the two CS2649 sector analyzers for X and Y separately (no JS2650 tilt). Pair independent shots, one per setting, solely by classical indexing. For word 10 set U=−1, for 01 set U=1, otherwise zero. Set V=1−2 times the indicator of 00. Retain

    W=(U₁,U₂,(V₁+V₂)/2).

Each pair yields a mean c+Tr for Bloch vector r and real three-by-three response T. The full covariance trace is ≤5/2 because the first two variances are ≤1 and the last ≤1/2. The coordinates are not assumed independent. For any a,b,d the contribution aU₁+dV₁/2 has range at most max(2|a|,|a|+|d|), whose square is ≤4a²+4d²/3 by completing the square. Similarly for the second setting. By independent shots and Hoeffding's lemma, the centered projection of W has sub-Gaussian variance proxy at most a²+b²+d².

Use m=5400 pairs per signed axis standard and n=17600 pairs for the unknown, costing 64800 calibration and 35200 signal copies. Estimate T by half differences and c by the six-mean average. Invert the fitted affine map on the signal mean and project to the unit ball, returning zero for singular fit. The nine entries of the centered slope error E are jointly sub-Gaussian with isotropic proxy 1/(2m) by the preceding projection bound and independence across axes. Thus as in PT2644E, using a nine-component standard Gaussian to integrate the moment generating function,

    Pr(||E||_F>h) ≤ 5^(9/2) exp(−0.8 m h²) = B,   h=0.067.

At the true r the pilot weights 1/6±r_j/2 have squared sum ≤2/3. The prediction residual has expected squared norm ≤V₀=(5/2)(1/n+2/(3m)). On the good event the empirical inverse norm is at most 1/(s−h) for smallest singular value floor s. Projection is nonexpansive. Bounding the bad-event distance by one and using the unconditional residual moment gives squared risk ≤B+V₀/[4(s−h)²]. No independence of fitted slope and residual is used.

## BR2651D · NUMERICAL · Certificate
[Control](checks/), [output](experiments/control.txt). The fixed-setting affinity lower endpoint exceeds 0.99999507. Use the actual interval endpoint in repeated squaring; the lower bound on root risk exceeds 0.184. For the controlled pair, the first two slope rows are 01 minus 10 and the last is minus the sum of the two 00 rows. All leading minors of TᵀT−0.30² I are strictly positive. For a passive control use the original plane and PT2644's Ysign and Z imbalances, with outcome labels oriented to give these signs. Its third row is twice the slope of N−J. The same test passes at s=0.25. The resulting uniform root bounds are below 0.047 and 0.059 respectively. The tail calculation replaces the exponential denominator by its positive Taylor sum through degree 64 and √5 by 9/4 above. The two upper bounds alone cannot rank the competing protocols.

## BR2651E · PROVED · Response mismatch
Allow an unknown common affine instrument within total variation 0.002 per setting at every input relative to the specified one. Additionally allow each independent shot's law to differ by at most 0.001 in total variation from that common instrument, including the standards. This covers deterministic nonstationarity under the stated envelopes, not correlated runs. A bounded signed statistic has mean shift at most twice the total variation. Thus each true common slope entry shifts by ≤0.004, and the pilot expectation adds slope bias ≤0.002. Together the operator perturbation is at most 0.018 by Frobenius norm. Concentration about the actual expectations is unchanged.

For prediction at the target the common perturbation cancels. The six weights have absolute sum ≤2 by Cauchy–Schwarz, so residual bias is at most 0.006√3 in norm. Minkowski gives residual root second moment below 0.0213+0.0104. Replace s−h by s−0.018−h and V₀ by (0.0317)². The checked root bounds become 0.075 for the controlled protocol and 0.097 for the passive one. These are sufficient tolerances, not measured errors.

## BR2651F · NO-GO · Attribution
The conjecture that the unstable fixed receiver can match both calibrated protocols by better nonlinear processing fails by B–D. The passive control also disproves necessity of sector rotations for this particular repair. Neither statement compares the global minimax values of the two measurement classes. All bounds concern repeated preparations in the specified packet span.
