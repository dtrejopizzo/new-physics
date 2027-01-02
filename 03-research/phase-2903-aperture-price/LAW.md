# Pricing a sufficient aperture and separating two noise mechanisms
## Record check
[Design](DESIGN.md), [GS comparison](bibliography/), [crossover](../phase-2902-loss-crossover/LAW.md). Reopen 2902-7 by pricing the sufficient mismatch condition. This is a mode construction, not a proven device transfer law.

## AP2903A · CITED · Priority boundary
Oh et al. [preprint](bibliography/) lines 126–155, 172–174 and 236–242 already relate loss of separation information under optical noise to rank and outcome support. Do not claim the broad intuition as novel. Their small parameter is separation. In LC2902 the estimand is a disk coordinate, and vacancy a changes the family of channels. The rank discussion alone cannot imply the paid minimax bounds.

## AP2903B · PROVED · Diagnostic
On the exact LC2902E family with the bath fixed, vary the first disk coordinate through zero. The only two changing eigenvalues at the center have common value η^k w/2^k and opposite slopes of magnitude η^k a/2^k, w=a+(1−a)(1−η). The common basis measurement gives Fisher information η^k a²/(2^(k−1)w) by summing the two squared slopes divided by mass. No measurement improves it since all others randomize the basis label and conditional expectation contracts squared scores. Thus fixed positive loss keeps these eigenvalues positive at a=0. At perfect transmission the mass instead vanishes linearly. This one-coordinate diagnostic does not assert joint Fisher attainability.

## AP2903C · CONDITIONAL · Cost contract
Time aperture [0,T], unitary Fourier convention with kernel exp(−2πift), ordinary frequency width B in Hz, electron energy width hB. P has four orthonormal columns supported in the aperture, U four orthonormal columns with smooth spectra compactly supported inside (0,B). Price ||P−U||≤a/96. The columns may be designed jointly. There is no assertion that an arbitrary fixed source has this concentration. Gate envelopes have finite slew, not compact Fourier support.

## AP2903D · PROVED · Construction
Put m=ceil(log₂(384/a)), b=m+1, C=2^m/√binom(2m,m). For j=0,1,2,3 take on the aperture

    P_j(t)= C T^(−1/2) sin(πt/T)^m exp(2πi(2j+1)b t/T),

zero outside. Squared sine power has Fourier harmonics through m and mean 1/C² by binomial expansion. The carrier gaps exceed m/T, giving orthonormality. The edge derivatives through order m−1 vanish. The peak is C/√T and the derivative modulus is bounded by 2π C(7b+m/2)/T^(3/2) by the product rule.

For the demodulated envelope the mth weak derivative has norm ≤(mπ/T)^m: boundary terms vanish and the exponential terms of the sine power are orthogonal on the interval, with angular frequencies at most mπ/T. Plancherel bounds the norm outside |f|≤m/T by 2^(−m). Around each carrier multiply the spectrum by a real smooth cutoff between zero and one, one up to that radius and compactly supported inside radius b/T. Normalize. The discarded norm and normalization change are each at most 2^(−m). The resulting U columns have disjoint spectral supports within B=8b/T. The operator error is bounded by the Frobenius error ≤4·2^(−m)≤a/96. This constructs positive-band inputs rather than equating a time gate with a bandlimited function.

## AP2903E · PROVED · Necessary order for this matching task
Rescale T to one and demodulate one input column to centered width W=BT. Let δ≤a/96 be its norm outside [0,1]. The normalized function f satisfies sup |f^(n)|≤√W(πW)^n by Fourier Cauchy–Schwarz. Some interior or endpoint value has modulus ≥√(1−δ²). Rotate its phase and interpolate the real part there. Put n=ceil(64(1+W)). In each first half of the n equal cells of [1,2] choose a node with modulus ≤√(2n)δ by integration. Ordered node separation is at least index difference divided by 2n. The sum of absolute Lagrange weights is bounded by (8n)^(n−1)/(n−1)! ≤48^n, using n!≥(n/3)^n (integrate log). The remainder is at most √W(2πW)^n/n! ≤√W·3^(−n)<1/4. Consequently

    1/2 ≤ √(2n) δ 48^n.

Thus BT must grow at least logarithmically in 1/a as a tends to zero. D matches the order. This lower bound concerns operator matching only, not the smallest aperture for accurate estimation.

## AP2903F · NUMERICAL · Reproduction
[Exact checks](checks/control.py) and [table](experiments/control.txt) give sufficient BT=128 at a=1/64 and 152 at 1/640. The derivative multiplier in the table multiplies 2π C/T^(3/2). These are dimensionless design budgets, not measured bandwidths or necessary constants.

## AP2903G · OPEN · Obstruction
The operator norm proof in LC2902 treats an order-e error as if it could affect a rare sector at full amplitude. Test whether sector compression instead gives order e√a+e², permitting shorter apertures. Physical conversion to coupler slew, capture losses and temperature still needs its own model.
