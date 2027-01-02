# Pooled calibration of a local information comparison
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2539](../phase-2539-aggregate-calibration/LAW.md), [2538](../phase-2538-translation-price/LAW.md), [2537](../phase-2537-leakage-clock/LAW.md). An initial per-reader mean cutoff five cost 2048 dark probes in the tested list for both directions. Pool across readers instead. Choose one budget before observations.

## PI2540A · CONDITIONAL · Separate records
Compare 97660 swapped bundles per design at equal complete cycle times, using both readers and the LC2537 stationary channel class with separate offsets. Each reader visit uses per axis 40 TP2538 sine probes and b AC2539 dark probes sharing the same stable residual u_j. Constant origins are absorbed into the channel. Assume independent matched lossless probes, known quadrature alignment, and independent science records. The target is efficient local Fisher information of science plus sine observations only. Dark counts decide whether to issue the comparison.

## PI2540B · PROVED · One acceptance event
Require zero dark counts across both designs. If their combined mean is at least three, acceptance has probability at most exp(−3)<.05 by multiplying the no-click probabilities and using 1−p≤exp(−p). Otherwise every reader has RMS two-axis chord at most r=√(12/(97660 b)) by AC2539B. A combined mean ≤.05 gives acceptance ≥.95 by the union bound. This is false certification control without conditioning on acceptance.

## PI2540C · PROVED · All nuisance tangents
Each chord vector has length at most √257 r. The shortest angular vector has length ≤17r since each chord is below .1 and the inverse chord derivative is ≤1.01 there. Thus sine probes are regular with unit information. The nominal log denominator changes by ≤140r by TP2538B, costing at most 1/(1−140r) in either direction.

For any category tangent f in the eleven-frequency space D, telescoping each character and applying Cauchy to its Fourier sum bounds the change at node j by the chord length times
    (Σ_D |a|²)^(1/2) ||f||₂ ≤ 8 ||f||₂
with continuous unweighted norm. Taking grid RMS and dividing by the original nominal square-root denominator costs at most 8r√(max p₀/min p₀) times the continuous nominal weighted norm of f. Within a category this is ≤64r. LC2537C bounds the original grid norm below by √(1−E) times the continuous weighted norm with E<.01. Thus use β=65r relative to the original grid norm. This holds before nuisance minimization for every stationary tangent and on both translated role grids. Apply TP2538C unchanged to fit residuals using the separate sine record. In the notation of LC2537D and TP2538C the resulting multipliers on the ideal diagonal forms are
    (1−E)(1−β)²(1−140r)(1−s)²/[(1+ε/m)(1+C/40)],
    (1+E)(1+β)²(1+s)²/[(1−140r)(1−ε/m)].
The upper comparison sets residual velocities to zero. Neither bound uses dark-port Fisher information.

## PI2540D · NUMERICAL · Comparison
With b=40 the parity to Walsh efficient contrast information ratio exceeds 3.4485, treating mean as nuisance. Mean ordering is unresolved. With b=1024 the lower diagonal comparison ratios exceed 1.051 and 7.918 respectively for mean and contrast, hence parity dominates in every direction. Across both designs the auxiliary counts are 62502400 and 831281920 respectively. These are sufficient costs only. No realistic clock, finite-risk dominance, measured acceptance or global optimum follows.

## PI2540E · NO-GO · Dark regularity
At zero residual the square-root dark probability |sin(u/2)| has unequal one-sided derivatives. The score on the sole positive-probability outcome is zero. Assigning unit regular Fisher information by continuity at that point would therefore invalidate the regular projection argument. Separate quadratures avoid this step.

## PI2540F · NUMERICAL · Replay
[Control](checks/control.py) adapts TP2538 rational enclosures with upward RMS rounding. [Results](experiments/control.txt) use millionths for ratios and information. Priority open.
