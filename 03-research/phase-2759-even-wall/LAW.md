# A finite-energy obstruction from a single packet constraint
## Record check
[Screen](bibliography/). Resume [2758-7](../phase-2758-dark-node/LAW.md) with the third cosine profile rather than the first. Retain [2757F](../phase-2757-energy-wall/LAW.md) for the receiver translation. Constants were selected after exploratory matrix tests. No physical data were fitted. Priority open.

## EV2759A · CONDITIONAL · Experiment
Keep the real second exterior test, half occupation and fixed x-hole rotation family of EW2757F. Denote by E its dimensionless energy and by ρ twice the squared overlap. The blind testing record below consists solely of one correct/incorrect bit per independent equal-prior trial at a fixed setting. The other control costs are free in this upper bound.

## EV2759B · PROVED · Packet subtraction
Let K be the convolution in EW2757B and φ the unit real exterior profile. Put y=tanh(x/2) and

    w(x)=3 cos(πy) cos(21πy/20) / [π(9/4−y²) cosh(x/2)],    g=Kw.

Indeed the cosine-3 packet envelope is sinc(y+3/2)+sinc(y−3/2) with normalized sinc, giving the negative of the displayed rational cosine factor. Taking the real part after the interior unitary transform gives w up to an irrelevant constant and sign. The fixed phase of the cross transform also cancels in the zero complex inner product. Thus 〈g,φ〉=0. Plancherel of the normalized packet and dx=2dy/(1−y²) give ||w||≤2. Consequently ρ=〈φ,Mφ〉 for M=K²−gg*/2, ||M||≤3. The convolution kernel of K² is T(x)=x/[2π² sinh(x/2)], by substituting exp(t) in the product integral, continued at zero.

## EV2759C · PROVED · Continuous enclosure
For W=a+b(cosh x−1) certify M≤W. Restrict first to [−50,50]. Interpolate the kernel linearly in each variable on steps h=1/4. The L² interpolation error for a function is at most h²/π² times the second derivative norm by two applications of the interval Dirichlet estimate (or integration by parts on the zero-endpoint error). For T, each one-variable error operator has norm at most h²/π⁴ by the Fourier multiplier k² sech²(πk)≤1/π². The product of the two error operators acting on the kernel in separate variables has pointwise error at most (h²/8)² sup |T''''| by the scalar linear interpolation remainder applied twice. The last supremum is below .02 by integrating 4|k|⁴ exp(−2π|k|)/(2π). Multiply by 100 for operator norm. For g, ||g''||≤4/π² by cosh t≥t²/2, hence its interpolant has error e≤4h²/π⁴ and the rank term costs ≤e(4+e)/2. The total is below .007.

On the exterior W>10⁶ for all tested pairs. The mixed term of M costs at most .001 times interior norm squared plus 9000 times exterior norm squared by Young's inequality. The exterior diagonal costs at most three. Therefore the interior interpolant need only be dominated by W−.008.

## EV2759D · NUMERICAL · Matrix verification
For grid hats H_i let c_i=∫ H_i φ. Weighted Cauchy and partition of unity lower bound the interior cost by Σ |c_i|² [a−.008+b(cosh(max(0,|i|−1)h)−1)]/h since hat mass is at most h. Subtract the nodal kernel matrix. Reflection splits it into odd and even tests. In the even test divide the full form by two and set the central coefficient to twice its reduced variable. This explains the doubled central cost and the entries −T(x−y)−T(x+y)+g(x)g(y). Odd indices start at one and have no rank term.

[Control](checks/control.py) computes g by trapezoidal convolution with step 1/16 through ±100. In the closed strip |Im x|≤1/2 the integrand is analytic with boundary L¹ norms below 10000: |Im tanh(x/2)|≤tan(1/4), the compact-band integral is bounded by 2 exp(7 tan(1/4)), and the two reciprocal coshes are bounded by their real-axis envelopes times sec(1/4). Shifting the Fourier transform contour and summing nonzero Fourier coefficients of the periodized integrand bounds aliasing by 20000/(exp(16π)−1). The discarded real tails are below 10⁻¹⁸ using |w|≤4 exp(−|x|/2) and |K(x)|≤1/(2π) for the kernel.

For reproducibility the decimal evaluation uses 65 significant digits, round to nearest. The Machin check with alternating remainders below 10⁻⁵⁵ bounds the π error by 2·10⁻⁴⁸. Exponentials have relative rounding below 10⁻⁶⁴. For |x|≤100 the logistic formula gives y with absolute error below 10⁻⁶¹, and 9/4−y²≥1.25. The cosine series through degree 80 has remainder ≤5⁸²/82! below 10⁻⁶², and absolute term sum below 150 so recurrence and summation rounding cost below 10⁻⁵⁷. The smallest nonzero exponential difference in T exceeds .24. These bounds give nodal errors below 10⁻¹³ even after summation and forming the products (|g|≤2 by convolution Cauchy). The separate large diagonal cosh evaluations are below 10²³ with absolute rounding below 10⁻³⁹. Truncating the matrix to integer units 10⁻²⁰ and all entry errors are covered by a diagonal debit of 10⁻⁸ by row sums. At each positive pivot the integer Schur update floors the quotient and subtracts the full matrix size on the remaining diagonal, giving a lower matrix by diagonal dominance. All [pivots](experiments/control.txt) pass for six wall pairs.

## EV2759E · PROVED · Energy floors
By EW2757B, ρ≤a+π²bE. The pairs (.845,3·10⁻⁸) and (.948,4·10⁻¹⁴) imply respectively E>70678 for β≥.658 and E>10638297872 for β≥.690. In particular .67380 success requires the former by EW2757F. The second bound concerns the specific sufficient overlap of 2755. Neither is claimed attainable.

## EV2759F · NUMERICAL · Shot obstruction
For E≤1,10,100,1000 respectively, the four remaining [walls](checks/control.py) and EW2757F give success below .672625, .673078, .673359, .673526. Use the enlarged interval from .668734 to .673530 to upper bound distinguishability for any improvement over the passive optimum. Indeed any closer ordered pair inside the interval is realized by independently randomizing a Bernoulli output via the affine map carrying the endpoints to that pair (the intercept and value at one lie in [0,1]). The count is sufficient since conditional on the count all strings are equiprobable. Outward adjacent-ratio binomial sums at 100000 shots give [overlap](experiments/control.txt) above .10649. Every randomized test has sum of errors at least that overlap by pointwise minimization. Thus even before calibration both errors cannot be ≤.05 with at most 100000 scored bits at E≤1000.

## EV2759G · OPEN · Record boundary
The result does not exclude using both detector bits and labels for a calibrated model comparison. It does not bound other detector planes, general paired sources or general continuous inference. Next determine whether the four-word record can escape this particular statistical obstruction with the same controls.
