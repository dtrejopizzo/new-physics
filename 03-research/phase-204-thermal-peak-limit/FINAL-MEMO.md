# CLOSED · A necessary peak rate for the prescribed rows

## Record check

[Scale comparison](../phase-203-thermal-device-audit/FINAL-MEMO.md), [compact modes](../phase-202-finite-slew-test/FINAL-MEMO.md), [thermal spread](../phase-115-thermal-rate-floor/FINAL-MEMO.md), [action](../phase-085-capture-action/FINAL-MEMO.md), [score](../phase-199-sea-correlation-test/FINAL-MEMO.md), [sources](bibliography/). Route 203-1 reopens with a necessary condition. Priority OPEN.

## TPL1 · PROVED · Best population score at a fixed pair

Consider a fresh pure single on A and the two FST1 modes loaded on B with intensity η=0.99, an independent half-filled quasifree register, and independent equal analyzer transmission e=0.99. Use a fixed per-trial unitary preserving the separate side charges before random settings, without extra purification, cross-trial processing or heralding. The incoming line is in thermal equilibrium at positive temperature. Time correlations across identical disjoint windows are allowed for the population mean.

The two-mode thermal covariance has trace one: f is real and g purely imaginary so both have even Fourier power and Fermi occupations at opposite frequencies sum to one. Write its eigenvalues (1±s)/2. The loaded eigenvalues are p=(1+ηs)/2 and 1−p. The state on B is gauge-invariant quasifree, so its unnormalized singles block has eigenvalues p² and (1−p)² by independent natural occupations. With pure A, the joint singles eigenvalues are these two and two zeros. The maximum SCTEST1 mean is exactly

    e² p²/√2.

Indeed the observable has just one positive and one negative eigenvalue on joint singles and vanishes elsewhere. Overlap with its positive eigenvector cannot exceed p². Assign the other positive population to a zero eigenvector and leave the negative eigenvector empty to attain the bound. This upper bound permits even nonlocal preparation unitaries before settings. It does not cover arbitrary extraction from additional incident modes.

## TPL2 · PROVED · Thermal width requirement

Let B=ℏ/(k_B Θ W) and let b² be the average squared angular frequency in units of 1/W on the two-dimensional plane. By Plancherel in scaled coordinates,

    b²=(||f'||²+||g'||²)/2 < 4.2².

Indeed ||f'||²=4π²/3 and ||g'||≤(||f'||+π/8)/(1−2/36) by differentiating the taper. Average the two covariance eigenmodes' spectral probability measures. The occupation difference s is bounded by the average of |2F−1| by subtracting one half on each mode. Concavity of tanh on nonnegative arguments and Cauchy–Schwarz therefore give s≤tanh(B b/2), as in TRF1. If B≤1/2 then s≤tanh(1.05). The [check](checks/peak.py) uses a positive exponential series and geometric tail to put the score below 0.546. Thus even a population mean of 0.55 requires B>1/2. At Θ=0.300 K this implies W<50.948 ps. This is much weaker than FST2's sufficient B≥3000. Neither bound is an estimate of the optimum temperature.

## TPL3 · PROVED · Peak requirement independent of internal rotations

Prescribe the two exact CACT1 terminal rows with equal attenuation √η on u,v up to a fixed unitary change of basis. One normalized final linear combination therefore has kernel √η f. Denote its terminal direction by a, the terminal propagator by U(t) and the coupling by b(t), now in physical units. The survival identity integrated from t to the end gives

    ||U(t)*a||² = 1−η + η ∫_{−∞}^{t/W} |f(x)|² dx,

taking the core packet start as time zero. Thus |a*U(t)b(t)|²=η |f(t/W)|²/W forces a rate by Cauchy–Schwarz. At t/W=1/4 the squared envelope is 2/3 and the integral is 1/4−2/(3π) by expanding sin⁴. Since the bound is continuous it applies to the essential supremum even for almost-everywhere rows. Hence

    ess sup ||b(t)||² ≥ (2η/3) / [W (1−η+η(1/4−2/(3π)))].

Combining with TPL2 at 300 mK gives a required peak above 272 per ns by the [receipt](experiments/peak.txt). Thus the 36 per ns detuned design cannot simply be retuned internally to realize these original kernels at the same peak and required population mean. The result concerns a one-port passive loader. A tunneling rate is not a generator sampling rate. Neither hardware failure nor a universal impossibility follows. Next test sensitivity of the alternative detuned holds to pole and amplitude mismatches.
