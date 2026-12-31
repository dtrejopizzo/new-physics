# CLOSED · A finite reconstruction comparison
## Record check
[Screen](bibliography/). Reopen [1754](../phase-1754-calibrated-aperture/FINAL-MEMO.md) with finite estimators, exogenous block drift and a paid but unused reference allocation. The radius, six exponents, weights and offset test are design choices made during analysis. No experimental data.

## DR1755A · PROVED · Pair converse
Use independent positive-energy preparations from [1753](../phase-1753-aperture-clock/FINAL-MEMO.md) with a common unknown rail disk vector θ. For R=.1 use density (k+1)(1−|θ|²/R²)^k/(πR²) inside radius R, zero elsewhere. Compare integrated squared Euclidean error. Give the competitor up to 100000 ideal inputs, arbitrary POVMs in disjoint batches of one or two and unlimited classical adaptation between batches. The fixed sea and orbital encoding are parameter-independent channels from the rail qubit, so pulling back effects only enlarges access to ideal qubits.

Write a=|θ|². From [1754 C](../phase-1754-calibrated-aperture/FINAL-MEMO.md), trace per copy ≤b(1+a)/(1−a)² with b=4/3 for pairs and b=1 for singles (the one-site majorant is identity). This is ≤b(1+3a/(1−R²)²). Scores of successive conditional measurements are orthogonal by conditional centering, including stopping padded with empty reports. The variable a/R² has density (k+1)(1−t)^k on [0,1]. Thus E a=R²/(k+2) and prior score variance per axis is J=2k² E[a/(R²−a)²]=2k(k+1)/((k−1)R²) by integration. For any estimator project onto the disk first. Integration by parts of the joint density against the error gives expected inner product with the joint score equal to two (zero boundary). Derivatives can pass through report integration since finite product states on this disk have uniformly bounded relative derivatives per step, using conditional effect trace measures. Prior and data scores are orthogonal. Cauchy gives risk at least
    L=4/[100000 b(1+3R²/((k+2)(1−R²)²))+2J].

## DR1755B · PROVED · One explicit decoder
Keep the 1754 allocation with 775 blocks each orientation, 768 reference slots and 32 idle. The estimator ignores the standards. It needs trusted parameter ranges, not point values. Condition on any exogenous path changing between blocks within 1754 A ranges, constant within each block with independent resets. No stationarity between standards and signals needed. Allow also additive shifts of each accepted sign mean of magnitude ≤δ, preserving the conditional independence among the direct signs and across blocks. No independence between direct and memory signs in the same block is required.

For each coordinate sum direct signs from one orientation with weight A=.992 and terminal signs from the other with weight B=4.86. Replace rejected blocks by zero. Divide by Z=M D+1/w where M=775, D=64A²+B² and w=R²/[2(k+2)]. Project the resulting vector to radius R. Before division each coordinate has variance ≤MD. Indeed for direct success probability P and sum conditional mean m, variance ≤64P+P(1−P)m²≤64 since |m|≤64(R+δ)<8 for δ≤10^−6. The other orientation contributes at most one per block before weighting.

Denote s=.1249, t=.1251, p=.99999, H=(63t/A)²/6. Before offsets the mean numerator divided by Mx for coordinate x≠0 lies between g−h x² and 1.03D where
    g=p^64(64A²+B·64p·.999s·.608),   h=B·64t·.608H.
Indeed the direct coefficient is between A and one. In [1754 B](../phase-1754-calibrated-aperture/FINAL-MEMO.md) the memory derivative at ξ is at least 64p·.999s·.608 times (1−(63tξ/A)²/2), positive throughout. Integrate from zero and use success ≥p^64. For the upper bound |z|^63≤(1−s²(1−R²))^(63/2)<.62 so derivative ≤64t·.62. Oddness handles either sign.

For the tested k, Z>1.03MD. Hence before offsets the absolute bias per coordinate is ≤(d|x|+Mh|x|³)/Z with d=Z−Mg. Radial integration and angular means of cos², cos⁴, cos⁶ (1/2,3/8,5/16 by binomial expansion) give second moment w, fourth m4=3wR²/[2(k+3)], sixth m6=5m4R²/[2(k+4)]. Thus a variance plus squared bias bound is
    U=2(MD+d²w+2dMh m4+(Mh)²m6)/Z².
With offsets use (√U+E)² by the triangle inequality on bias and standard deviation together, E=2M(64A+B)δ/Z bounding Euclidean bias shift. Projection cannot increase loss.

## DR1755C · NUMERICAL · Finite verdict
[Exact replay](experiments/local.txt) separates five of six priors at zero offset. For k=20 the bounds overlap. For k=100 even with δ=10^−6 the clock risk is below 22912 × 10^−9 against pair risk above 22964 × 10^−9 and single risk above 28401 × 10^−9. This is an integrated comparison for a specified source distribution. It neither orders all states nor beats all signal-subspace measurements. The reference shots cannot certify such narrow tolerances against arbitrary drift.

## DR1755D · NO-GO · Unrestricted calibration transfer
If signal gain u may depart arbitrarily from pilot gain independently of q, keep pilots and all other controls fixed. Two interior signal vectors θ and 2θ with respective gains .8 and .4 have identical accepted states and flags under extra depolarization. Every decoder then has maximum squared risk at least |θ|²/4 by the midpoint identity. This counterexample lies outside the certified ranges. OPEN — derive tolerances from a physical drift process with observed controls or replace this interaction by a more robust one. All gates remain open.
