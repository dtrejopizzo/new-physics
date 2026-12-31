# CLOSED · A finite correlation-time budget

## Record check

[Calibrated risk](../phase-191-trajectory-calibration/FINAL-MEMO.md), [aperture](../phase-173-touching-windows/FINAL-MEMO.md), [sources](bibliography/), [arithmetic](checks/). Route 191-1 reopens by pricing the realized contrast restriction. Priority OPEN.

## COS1 · PROVED · Spectral sufficient condition

During storage only, assume a Hamiltonian ℏ Σ_j ξ_j(t) n_j on the four isolated first-packet rails, with bounded number projections n_j and real locally integrable angular detunings in radians per second. Commuting number projections give exactly the integrated phases, up to a common choice of sign. An arbitrary common component cancels because each of the three character rows has two plus and two minus signs. Assume the remaining detunings form an external centered stationary Gaussian vector independent of the experiment. Define each scalar differential process by its DCH1 row applied to ξ. The three need not be independent.

For one row let R be its covariance, with spectral convention R(t)=∫ exp(iωt) S(ω) dω/(2π), S integrable and bounded. Take N=50000 deterministic disjoint storage intervals of length Δ seconds, and let K be the covariance of their integrated row phases. Then

    tr K / N ≤ v = Δ² R(0),    ||K|| ≤ L = Δ ess sup S.

The variance bound follows from |R(t)|≤R(0). For any unit vector of coefficients the corresponding sum of interval indicators has squared L² norm Δ by disjointness. Integrating the covariance representation against this sum and its conjugate and applying Plancherel proves the norm bound. Use common upper bounds v,L across rows. If R is integrable, Δ∫|R| is also a norm bound directly by integrating absolute row sums over disjoint intervals.

If every row phase vector has squared norm ≤0.16 N, then the average of all three cosines over all slots is at least 0.92 since cos x≥1−x²/2. For λ>0 with 2λL<1 the failure probability is at most

    3 exp(−N λ [0.16−v/(1−2λL)]).

Indeed diagonalizing each Gaussian covariance expresses its squared norm as a sum of independent squared standard normals times eigenvalues b. Integrating the one-dimensional Gaussian density gives moment factor (1−2λb)^(−1/2). The log product is at most λ tr K/(1−2λL) by integrating 1/(1−x) from zero. Exponential Markov and a union bound suffice even for singular covariance and dependent rows.

## COS2 · CONDITIONAL · A nonzero colored-noise design region

Take independent rail fluctuations of covariance σ² exp(−|t|/τ), plus any common potential. Here σ is angular frequency RMS and τ>0 is correlation time. The differential covariance is four times the individual covariance, giving v=4(σΔ)² and L≤8σ²τΔ by integration. If

    σΔ ≤ 0.17,     τ ≤ 16Δ,

then v≤0.1156 and L≤4. The [check](checks/colored.py) takes λ=1/64 and bounds exp from below by its positive series through degree 79. The [receipt](experiments/colored.txt) gives failure probability below 1.038 × 10^(−9). By TRC3 the resulting disk risk is below 829 millionths including thermal capture, allocation failures and this tail. The family includes zero fluctuations so the specified classical worst-case lower bound above 869 millionths remains applicable. This compares worst risks over a family, not risks at each fixed spectrum.

For contiguous TWC2 packets, Δ=8192/Ω, where Ω is the carrier angular frequency. Thus the sufficient region includes σ/Ω≤0.17/8192 and τΩ≤131072. These are design conditions, not measured material parameters. The grid uses 100000 packet preparations and trusted switches. Off-diagonal scattering, backaction on the noise, dephasing during the capture pulse and biased static phase shifts are not included.

## COS3 · NO-GO · Variance alone does not give this tail

Allow an external Gaussian offset constant across the run on rail one with integrated phase 0.34 Z for a single standard normal Z. The other rails have zero offset. Every row has the same variance 0.1156 but on 1.5≤Z≤2 the cosine is below 0.92 (use the alternating series at 0.51 and monotonicity up to 0.68). This event has probability at least exp(−2)/(2√(2π))>0.01 by the minimum density on that interval. The covariance eigenvalue is N times the variance. This refutes a variance-only concentration claim, not the possibility of compensating the offset. Next test within-run phase tracking for slow offsets without a second calibration run.
