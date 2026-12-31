# CLOSED · A finite aperture bracket for calibrated coherence recovery

## Record check

[999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md) route 999-2 reopens by varying the centered aperture only. Keep its packets and background fixed in original units. [975](../phase-975-concentrated-slew-tomography/FINAL-MEMO.md) supplies the inverse response model. [Design](DESIGN.md), [search](bibliography/), [certificate](checks/coverage.py), [receipt](experiments/coverage.txt). A preliminary degree-63 Taylor scan of integer half-widths 2 through 10 suggested R=6. This is a selected design. Only the exact bounds below enter the result.

## CR1000A · PROVED · Necessary duration

Measure time in original aperture durations. Keep the band [1,3] and the continuous mixture parameter θ in [−1,1] of APC999B. Each trial is a fresh independent copy. Require worst expected absolute error below 0.1 with at most 100000 trials. No field access outside the centered window of length T, including through initial memory. For every T≤2.3 even unrestricted joint aperture effects fail. Indeed the integral of t⁸ in APC999B acquires factor T⁹. The squared endpoint TV bound is ≤(1625/4715172)T⁹ < 0.64. The common-part argument gives risk above 0.2. Known independent pilot states carry no parameter and cannot improve this converse.

## CR1000B · PROVED · One finite-response setting

Let T=12, R=T/2, y=t/R, a=(1−y²)³, b=12y²a on the window, S=∫_{−1}^1(a²+b²)dy. Use one complex occupation row

    w(t)=√(q/(RS)) exp(2it) (a+ib),     q=3/4,

zero elsewhere, completed by independent vacuum and detected with efficiency η≥4/5. This is passive linear mode selection with a phase-controlled coupling. It requires a stable waveform phase across the window. The background may have any fixed occupation law independent of the injected modes, empty in u,v. All three trial types have the same apparatus and background. Assume trusted independently prepared endpoint pilots.

For clarity a unit-rate first-order actuator implements the complex coupling c=w h^(−1/2), h=1−∫_t^R |w|², by drive c+c'. The terminal row is c exp(−∫_t^R |c|²/2)=w since h'=|w|². Here h≥1/4. S>1 by direct integration. The prefactor is below 0.36. Using max y²(1−y²)³=27/256 gives |w|<1. The first and second y derivatives of a,b are bounded respectively by 6,96 and 30,672 by the product rule. Including the carrier gives |w'|≤8 and |w''|≤36. Extension is C². Thus |c|≤2, |c'|≤20 and |c''|≤192 by differentiation using |h'|≤1 and |h''|≤16. Dimensionless drive amplitude 22 and slew 212 suffice with zero endpoint drive. These conservative caps model finite response, without a hard Fourier cutoff.

For raw spectral polynomials u₀,v₀ of APC999B define J(f,l)=∫∫ f(x)l(y)cos(Rxy) dx dy on the unit symmetric square. The two row overlaps with the normalized packets are proportional to J(f,a)−iJ(f,b) with respective factors √(qR/(2πS))/‖f‖. Expanding the ± superposition squares, the click probability is A+sθ with

    s = η q R [J(u₀,a)J(v₀,b)−J(u₀,b)J(v₀,a)] / (2π S ‖u₀‖ ‖v₀‖).

The common background enters only A. The certificate gives s>0.064. It integrates the degree-63 cosine polynomial exactly. Each integral and the absolute integral without cosine are bounded by (1+‖f‖²)(1+‖l‖²) by Cauchy–Schwarz. Multiplying this cap by R⁶⁴/64! bounds the remainder. For a product use the first error times the second exact cap plus the second error times the first approximate cap. The code bounds both signed products from below and uses π<22/7.

## CR1000C · PROVED · Unknown offset and slope

Allocate 25000 trials to each endpoint and 50000 to the unknown input. Write Y± and X for their respective click averages. Use Â=(Y+ + Y−)/2 and ŝ=(Y+ − Y−)/2. Return zero if ŝ<0.05 and otherwise clip (X−Â)/ŝ to [−1,1]. On acceptance the absolute error is at most |X−Â−θŝ|/0.05. The numerator before absolute value is centered with variance ≤1/200000 + 1/100000 since the endpoint weights are nonnegative and sum to one. Its unconditional first absolute moment is below 0.0039. The sum of squared individual ranges for ŝ is 1/50000. The one-sided Hoeffding bound for rejection is ≤exp(−100000·0.014²)<2^(−19). Even allowing loss two there gives risk below 0.079 uniformly. No background or efficiency oracle enters the estimator.

The infimum duration for risk below 0.1 therefore lies in [2.3,12] under these caps. Exact marginal-only sampling still has minimax risk one at every duration by APC999B. This is a comparison to separate ideal densities. The coherent row already probes the signal plane, so this does not establish an advantage over all matched signal-plane receivers or a benefit due to the sea. Trusted state synthesis, phase drift and hardware feasibility need independent tests. Next determine how much of the gain survives without trusted coherent endpoint preparation. Priority remains open.
