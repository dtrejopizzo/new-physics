# A local information comparison with all joint outputs retained
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two-plane bound](../phase-2915-plane-ceiling/LAW.md), [bank](../phase-2914-retained-ports/LAW.md), [smoothed spectrum](../phase-2912-shared-witness/LAW.md). Reopen 2915-7. The source supplies the unknown state, not a program for a creation map. Constants selected after deriving the comparison.

## JT2916A · CONDITIONAL · Cost and parameters
Use PC2915A at p=.04. In each independent train the emitter applies a known fair sign to both disk coordinates, with no other tag dependence. This is a relative π phase on the two pair alternatives before emission, not a measurement of the clock origin. Supply the comparator the same capability. The four-output design uses 95000 target attempts and 5000 known reference attempts split equally between two orthogonal unit disk points. Each trial makes one four-mode capture of the same prescribed aperture with no access to u. References permit estimating the two response columns from signed averages, but their precision is not assumed infinite. Compare efficient classical Fisher trace at x=y=0, not finite-sample MSE. Allow smooth unknown common response parameters, with no tag leakage. True capture c=.98, counter probability q=.98 and independent thermal reset λI with 0≤λ≤.001. Bounds evaluate the regular score at these operating conditions, with boundary nuisances restricted to regular paths. For the two-mode upper bound give exact device and background parameters and all 100000 trials as targets.

## JT2916B · PROVED · Exact fourth overlap and counts
Use the four normalized test spectra of SW2912E. Write B for the convolution of the four unnormalized centered box indicators of widths .985,.005,.005,.005. Then J=||F*F||²=B^{*4}(0)/B^{*2}(0)² by evenness and normalization. For k copies of B, integrate the unit positive orthant simplex slice of sum k/2, excluding coordinates exceeding their widths by inclusion-exclusion. The volume density at positive sum z in dimension 4k is z^(4k−1)/(4k−1)! by differentiation of simplex volume. This gives the rational formula in the control.

Use arms (1,2),(4,3). Measure XX or XY fairly, with sign convention selecting x or y respectively in the logical pair basis. Let Z be the product of signed count differences. On ideal test modes its mean is pJ times the tagged coordinate by SP2911B, since only 14 versus 23 coherence contributes. Its second moment is bounded by the product of total arm numbers N_A N_B. The expectation of that product is pJ+p²(1−J): sum the four cross-arm joint occupations, using disconnected value p² and same-cell value p before averaging the fourth weight. This bound holds across the disk. No binary promise is used.

## JT2916C · PROVED · Finite controls
Use wT=32768 and e=2^(−18). SW2912E bounds the polar aperture error by e. Each of four number products forming Z or N_A N_B changes by at most 4e by contraction and telescoping, giving 16e. The mean of Z remains affine in the disk because all four-point functions are affine (different cells contribute only the constant covariance products). A slope differs by at most 16e by opposite endpoints. RP2914B with 1/√(1−c)<8 gives a complex port of peak below 17√w and a.e. derivative below 3300 w^(3/2) at centers w,3w,5w,7w. This includes capture, not preparation or analyzer imperfections.

With η=cq and h=(1−c)λ the mean slope along each measured axis is at least

    m=η²(pJ−16e).

The reset offset cancels by the signed differences. Single-arm mean occupation before detection is c E N_A+2h and similarly for B. Each cross number product picks up the two one-body terms and h² by independent thermal reset. Bounding N_A+N_B≤4 gives

    E Z² ≤ V=q²[c²(pJ+p²(1−J)+16e)+8ch+4h²].

## JT2916D · PROVED · Paid efficient information
Conditional on the chosen axis, multiply Z by the emitter sign. At the center the output law is independent of the sign, so this statistic is centered and orthogonal to every nuisance score that preserves tag independence there. Its derivative of expectation in the chosen direction is at least m. Cauchy–Schwarz against the parameter score projected off the nuisance space gives efficient diagonal information at least m²/V for that setting. Equivalently use two statistics with disjoint axis indicators and derivatives at least m/2 and second moments at most V/2 in the full randomized experiment. For the full budget sum each statistic over targets. The sums remain orthogonal to nuisance scores including the reference data by independence. Thus the efficient trace per budgeted attempt is at least .95 m²/V. The argument makes no claim that estimating a ratio using noisy references is unbiased.

## JT2916E · NUMERICAL · Local verdict
[Exact control](checks/control.py) gives [bounds](experiments/control.txt) above .022391 per budgeted attempt, versus less than .018 from PC2915 even with lossless two-mode access. The ratio exceeds 1.24. A preliminary script used powers 2 and 1 instead of 4 and 2 in the overlap ratio and produced an impossible value above .77. It was rejected, corrected and checked against the continuum ceiling before use.

## JT2916F · CONDITIONAL · Interpretation
The comparison holds even if the two-plane receiver has four physical counters but routes only two train modes and appends independent ancillary systems. It is a mode-access advantage. It does not show a gain against every four-mode protocol, two independent planes jointly observing the same train, or an arbitrary input-dependent tag. A marginal energy or time intensity experiment is blind by PC2915F. The phase belongs to a pair. The source train, stable phase control and high transfer are assumptions.

## JT2916G · OPEN · Finite risk
Fisher trace at one point does not order finite minimax risks. Test a disk with nonzero radius under the same attempt budget against biased, adaptive two-mode estimators before a stronger decision claim.
