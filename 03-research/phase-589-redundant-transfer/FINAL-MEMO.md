# CLOSED · Which transfer errors can redundancy remove?

## Record check

[588-1](../phase-588-affine-tap-balance/FINAL-MEMO.md) reopens for a specified covariance. [Search limits](bibliography/README.md). Gaussian discrimination is background. The witness paths, noise scale and sufficient budget were selected after design. No priority inference.

## RTF1 · PROVED · Exact experiment for a classical transfer bottleneck

For a fixed realized positive area vector X, let each of m taps see a classically corrupted waveform with known normalized shape and log amplitude vector

    L_j = log X + log(g) 1 + C + E_j.

Here log is componentwise in graph units, g in [0.99,1.01] is constant throughout the shot, C is a centered Gaussian vector with covariance K common to all taps, and E_j are independent centered Gaussian vectors of covariance S independent of C. These are errors between the effective electron waveform and what the sensors can access. No extra record of the gain fluctuations is supplied. Assume the whole monitor, including any entangled probes and adaptive reads, depends on X only through this classical array and ancillary information identical in the two hypotheses. In particular this lower bound concerns a stand-alone area check with no electron-output side channel.

An orthogonal transform of tap indices with first row constant shows that the sample mean has covariance V=K+S/m. The other coordinates have zero mean, are independent of it by joint Gaussianity, and have parameter-independent laws. Thus one can regenerate the array from the mean using independent randomness. Any monitor pass probability is the expectation of a function of the mean in [0,1], since even conditional quantum processing followed by a binary effect gives such a function.

For two specified mean vectors differing by d, if d lies outside ran V the two affine supports are disjoint. Otherwise let D²=dᵀV⁺d with the inverse on the range and zero on its kernel. For inner rejection α and outer acceptance β the sharp tradeoff for the full array is

    β ≥ Φ(Φ⁻¹(1−α)−D),

with Φ the standard normal distribution function. Indeed whitening on the range and rotating to the separation axis leaves unit normals of means 0 and D and identical independent orthogonal coordinates. The likelihood ratio increases in the coordinate, so filling the lowest values first minimizes outer acceptance at fixed inner acceptance: subtract the threshold rule and integrate against the likelihood ratio minus its threshold value to get a nonnegative difference. This also gives equality for the array. At D=0 use a constant randomized rule. No downstream monitor can improve this bound. For a linear contrast v the mean noise variance tends to vᵀKv, vanishing precisely for v in ker K. A common log offset has no component in adjacent log differences. A pulse-specific shared fluctuation generally does.

## RTF2 · PROVED · Necessary precision on the spectral schedule

Specialize to K=κ²I and S=σ²I. Compare [DPT1](../phase-585-differential-pointer/FINAL-MEMO.md) nominal areas except for X_2=A_2−19b versus X_2=A_2−136b with b=10⁻⁹. Both are downward rescalings on the same padded slots. The first has adjacent deviations −38b and 19b with all others zero and c=0. The second has |Y_2|=272b, impossible at any fit radius 90b since 2R_2−R_1 would have magnitude at most 270b. Give the monitor the same g=1 and the same coarse first reference. The areas must be latent effective amplitudes with identical visible commands. Direct knowledge of their different values would violate RTF1.

Require rejection ≤8·10⁻⁹ on every inner path and acceptance ≤2·10⁻¹² on every path lacking the fit. This is a uniform monitor specification inspired by OAM3, stronger than average benchmark yield. The thresholds imply D>5.5+6.9. Indeed the standard normal upper tail at t>0 is at least t exp(−t²/2)/((1+t²)√(2π)) by integration by parts bounding the remainder by the tail divided by t². The [check](checks/floor.py) uses √(2π)<2.51 and a geometric majorant after 100 exponential terms. As A_2=π·2^36>215·10⁹, log(1+x)≤x yields

    √(κ²+σ²/m) < [117b/(215·10⁹−136b)]/12.4 < 4.4·10⁻²⁰.

Zero covariance meets the necessary inequality directly. At or above that shared standard deviation no number of private replicas suffices. For κ=0 and σ=10⁻¹⁵ the necessary count exceeds 516 million taps seeing slot two. This cost is per fresh waveform. Repeating unrelated electron attempts cannot average away a fresh per-attempt error under the uniform requirement.

## RTF3 · CONDITIONAL · Simultaneous sufficient construction with full records

Suppose one can actually read the array, without disturbing the electron or modifying its feedback path. Condition on the realized path, independent of monitor noise. Keep FDM2 slot ceilings, the DPT2 coarse clock test and missing-data and clean yield conditions. Allow unknown constant g. If √(κ²+σ²/m)≤3·10⁻²¹ then all 58 log means differ from log(gX_i) by ≤t=24·10⁻²¹ except with probability ≤116 exp(−32)<2·10⁻¹², by the Gaussian exponential moment and a union bound. An exactly zero area is allowed if a zero multiplicative reading can be recognized exactly and reported as zero.

Exponentiate means and test each reconstructed |2X̂_k−X̂_{k−1}|≤64b. On the stated event each signed comparison differs from gY_k by at most 1.01·868·10⁹ t/(1−t)<24b using the [FDM2](../phase-587-frequency-distortion/FINAL-MEMO.md) bounds and exp(t)≤1/(1−t). Thus inner deviations ≤38b pass and passing implies true deviations below 90b. DPT1 and [OAM1](../phase-584-observed-area-monitor/FINAL-MEMO.md) apply with the OAM3 reading allowance. This retains the two fixed-sample decisions subject to those contracts. The lower bound even allows perfect downstream readout. The sufficient result requires it or a justified inclusion of readout error in the noise law.

For the private-only example the [receipt](experiments/floor.txt) uses 112 billion taps, 6.496 trillion scalar entries per spectral shot. This is an upper bound for a statistical experiment with unpriced analog acquisition, not a feasible protocol. The necessary and sufficient counts differ substantially. Neither is a universal lower bound on quantum measurement. Both assume the specified multiplicative channel. A sensor accessing a common physical reference jointly with the signal could change that channel.

## OPEN

Can a reference exposed to the same pulse-specific fluctuation remove K in a physically specified joint readout? Price its own independent transfer noise and any backaction. Avoid assuming an exact independent copy of the unknown electron coupling.
