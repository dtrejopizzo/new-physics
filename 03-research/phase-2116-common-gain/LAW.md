# Common pulse gain in a finite collective measurement
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SB2112](../phase-2112-short-batches/LAW.md), [PD2115](../phase-2115-paired-drift/LAW.md). The interval and gain intercepts were chosen after coefficient inspection. The original intercepts 7.90 and 7.06 gave inconclusive upper bounds at ±.003, and 7.054 at unit capture was also inconclusive. This is a model certificate with no priority assertion.

## CG2116A · CONDITIONAL · Contract
Keep the SB2112 and LR2114 short batches and PD2115 storage assumptions. Let one fixed unknown multiplier c apply to the signed unwrapped conditional score translations in all data sites and to the earlier random-angle score conjugations in every pilot. The reported pilot eigenvalue still uses the nominal label. Keep all score eigenbases, charge controls, Fourier preparation, final readout and Gaussian width unchanged. For c in [.997,1.003] worst projected RMS is below .01440944 at capture .9 and .01363983 at capture 1, against .014410 and .013640 for the full adaptive one-copy class. Both strict gaps are small. The guarantee does not cover drift of c within a run, independent link gains or all electronics sharing an unknown clock error.

## CG2116B · PROVED · Physical interpretation
Using CS2113D with the same multiplier on all the linear weights, including singleton scalar phases, implements the shifted generator cH. Angles must be scaled before any modular reduction: multiplying a reduced representative by c can introduce a word-dependent phase. A pilot uses commanded Gaussian angles and physical conjugations with the same multiplier, then a nominal spectral measurement. This requires a shared analog response on the designated score evolutions. Compiling a net pilot rotation into an independently calibrated orbital unitary need not realize that response. The result assumes the effective channels and the PD2115 residual budget. No unchanged elementary gate time or synthesis count is inferred for this implementation.

## CG2116C · PROVED · Response law
Use A=7.892, C=−12 or A=7.057, C=−10 respectively in G=A+C mean(U) on p=4000 pilots. Let t(c), w(c), Z₀(c), Z₁(c) be the quantities of ER2110D with SB2112B's batch correction, replacing earlier angles by c times their original values but keeping the measured local score nominal. There are n=96000 signals. For squared radius x the real-line data second moment upper bound and associated squared risk are

    K = 3B(V+1/4)/n² + c² [3w(c)/n + Z₀(c) + x Z₁(c)/3],
    R = x − 2x c t(c)(A+C t(c)) + K[(A+C t(c))² + C²(w(c)−t(c)²)/p].

At full allowed diffusion this is equality before approximation and projection. Indeed the measured part of each total is multiplied by c while additive pointer noise is unchanged. Earlier angles in the marginal conjugations also see c. The pilot estimates t(c), not c t(c). In particular the calibration does not automatically divide out the common amplitude. The nominal site eigenvalue and hence the pilot norm bound do not change.

## CG2116D · PROVED · Simultaneous enclosure
In the [integer replay](checks/control.py) the total degree j in earlier angles carries c^j. The order-34 commutator coefficients of SB2112 are retained separately. The Gram product groups terms at the sum of their degrees before averaging the same-angle product, retaining cross terms. Different batches contribute the product of the separate mean polynomials. The degrees of t,w are at most 34, of Z at most 68, of K at most 70 and of risk at most 138. Zero padding is checked above this degree. In particular the gain search does not interpolate sampled risks.

With D=10^110 the pilot moment denominator is d=18D. The Z numerator is n times the accumulated shared product minus 6B times the local product on denominator 36BnD². The replay uses X=floor(Dx), K denominator k=108Bn²D³ and risk denominator k d² p. Ordered corner products give the 25 Bernstein coefficients in the two bath variables exactly as in ER2110D. For each coefficient polynomial ∑a_i c^i form b_j=∑_{i≥j} binom(i,j)a_i. For |c−1|≤r its upper bound is b₀+∑_{j>0}|b_j|r^j. Take the largest over coefficients and both radial endpoints. For a lower test at the upper bath corner use the actual last coefficient at the specified c, without the absolute-value relaxation.

## CG2116E · PROVED · Error transport
For the larger check domain |c−1|≤.005 use L=1.005·1.000001. SB2112C's Taylor RMS inequality still holds as checked. Fixed-point errors in the unscaled coefficients acquire at most 1.005^34<2 on evaluation. The original scalar error bound 2·10^(−15) still holds since the fixed-point part remains below 10^(−70). The extra c² factor is below 1.011, so the 10^(−8) risk allowance remains valid by the same product counts. Conditional intercept cancellation survives because scaling does not alter parity. The tail exponent in SB2112D can use 97 instead of 99. Since exp(97)>10^42 the same tile sum, normalization and frequency bounds apply. The replay retains 10^(−10) wrapping error.

The pilot t enclosure lies inside [.141,.239] with enough slack to use [.14,.24] after approximation. Thus √E[G²]≤6.3 by the PD2115 variance calculation. The raw RMS remains below .015 before the storage adjustment. Apply PD2115C with δ=7·10^(−6), the original residual variation .00002 and the finite offset cost of LR2114E, using the tighter radius upper bound .056235. The paired drift proof is unchanged because the scaled controlled gates still commute with bit phases. Both the raw quadratic loss and its approximation are evaluated before projection. The final residual variation is charged after projection.

## CG2116F · NUMERICAL · Results
[Output](experiments/control.txt) lists center then outer sphere for each efficiency. Each first line gives efficiency, nominal maximum coefficient and the two first nonconstant Taylor coefficients at the lower bath corner in billionths, truncated toward zero. The cap lines give upper raw polynomial in billionths, total upper squared loss in ten-billionths, RMS ceiling in hundred-millionths and one-copy threshold in millionths. The final upper bounds include all the costs in E. The two RMS gaps guaranteed by this rounding are only 0.00000056 and 0.00000017. Independent numerical and mathematical review remains open.

## CG2116G · NO-GO · Larger positive error
At c=1.005, g=1, b=9/40 and the outer radius with maximal Gaussian diffusion, the real-line raw squared loss exceeds .000207965 and .000187262 respectively, rounding downward after the error deduction. Both exceed the corresponding squared one-copy thresholds. Thus this unprojected proof fails there even without additional storage kicks. This is neither a lower bound for the projected estimator nor a claim of an optimal tolerance.

## CG2116H · OPEN · Next control challenge
The common response assumption is strongest where data use controlled occupations while pilots may use ordinary orbital rotations. Next separate their gains and test whether independently drifting pilot and data electronics retain any certified rectangle. The wider physical transfer and macroscopic verdict remain open.
