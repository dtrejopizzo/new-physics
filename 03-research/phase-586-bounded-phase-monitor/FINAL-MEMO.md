# CLOSED · Two bounded differential monitors

## Record check

[585-1](../phase-585-differential-pointer/FINAL-MEMO.md) reopens for finite generators. [Search limits](bibliography/README.md). The Fourier taper is inherited from [RDA1](../phase-562-random-delay-audit/FINAL-MEMO.md). Resource choices and random-frequency comparison follow design. Priority remains open.

## BPM1 · PROVED · Finite register with an explicit range

Set b=10⁻⁹. Retain DPT1 notation and the same classical tap with pairwise gain locking. Use nonnegative waveforms ≤1 with total slot time ≤10¹² as in DSR3. Thus 0≤X_k≤10¹², |Y_k|≤2·10¹² and |c|<5. The fine target z=g_k Y_k+e has |e|≤4b and g_k in [0.99,1.01]. Hence |z|<2^42. The coarse target z=c+e₀ has |e₀|≤b. Use the following period P and dimension N.

| Target | P | N | accept circular distance to zero through |
|---|---:|---:|---:|
| fine | 2^43 | 2^74 | 64b |
| coarse | 16 | 2^37 | 89b |

Prepare the normalized coefficient vector of (1+…+x^(N/8−1))^8 padded to N. Act by exp(−izG) with diagonal G_j=2πj/P, 0≤j<N, then apply the positive-sign Fourier transform and report P times the index divided by N modulo P. All generators are bounded self-adjoint matrices on the whole register. For the fine register use opposite signs and weights −1,2 on the two slot integrals as in DPT2. The coarse register senses X_1/A_1 with known offset −1. The ideal fine generator norm is below 1.35·10¹⁰ before gain and leg weights. Binary decomposition uses commuting weighted bit projectors. This requires accurate relative weights on both legs. Generic bit-dependent errors need not reduce to e.

For circular bin error y>0 the normalized single-box geometric sum is bounded by 4/y using |sin(πy/N)|≥2y/N. Its sixteenth power bounds the probability since the eightfold probability coefficients have squared norm at least 1/N. Two outcomes per unit shell and integration give probability at most τ=2(4/40)^16(1+40/15) for y≥40. Otherwise circular distance to zero differs from |z| by at most 40P/N, below 20b fine and 9b coarse. Thus the DPT2 inner and outer thresholds hold except with probability ≤58τ for all comparisons together. Only the first slot needs an absolute reference.

## BPM2 · PROVED · Random frequencies with a moment tolerance

Keep the coarse register. For each fine comparison use 4000 independent qubits prepared in equal positive superposition. Imprint relative phase ωz via the same two legs with generator ω|1⟩⟨1| and measure Pauli X. Assume the monitor does not influence the executed path. Conditional on that path and fixed z require independent trials with mean within 0.02 of sinc(Ωz), Ω=32000000, sinc(x)=sin(x)/x with value one at zero. This is an explicit sensor requirement. A fresh uniform ω in [0,Ω] gives the mean exactly by integration. Total variation error ≤0.01 from uniform also suffices since the measured cosine lies in [−1,1]. Alternatively choose uniformly among 2^72 equal-cell midpoints. The Lipschitz integration error is ≤Ω·2^42/2^73<0.02. This finite option costs 72 random bits per probe and assumes exact implementation of the selected frequency. The two tolerances are alternatives.

Accept mean ≥0.53. In the inner region |Y_k|≤38b the expected mean exceeds 0.66 by averaging cos(t)≥1−t²/2. For |Y_k|≥90b it is below 0.40 by |sinc(x)|≤1/|x|. Each wrong decision therefore costs ≤exp(−4000·0.13²/2): for each ±1 observation the centered log moment generating function has second derivative equal to a tilted variance ≤1 and zero value and slope at zero. Sum the quadratic bounds and apply exponential Markov at 0.13 with the appropriate sign. The union bound with the coarse tail is below 2·10⁻¹². This guarantee averages over sensor randomness drawn independently of the control history. It does not certify any one frozen frequency list against an adversary who sees it first.

## BPM3 · CONDITIONAL · Resources and statistical contract

The [exact check](checks/bounded.py) verifies the bounds with rational arithmetic and a positive exponential partial sum. By [OAM1–3](../phase-584-observed-area-monitor/FINAL-MEMO.md) and DPT1, either design preserves the two fixed-sample decisions under the DPT2 inner yield and missing-data allowance, the inherited spatial and loss assumptions and independent noninvasive control sensing. Charge wrong decisions on executed paths only. Missing records remain alarms. DPT4 still applies to transfer mismatch.

The [receipt](experiments/bounded.txt) counts 4255 or 228037 qubit preparations per spectral attempt, respectively. Sequential reuse after each comparison permits two live fine banks plus the coarse bank if readout and reset fit between slots. Preparation, storage, readout and drift must actually fit the schedule. Neither the 100000 electron budget nor this count pays for a physical realization of precise phase weights.

## BPM4 · NO-GO · Finite fixed spectra cannot reject every remote alias

For any finite list of fixed eigenfrequencies, even incommensurate ones, simultaneous phase recurrence defeats uniform rejection over an unbounded scalar displacement. Partition the unit cube of dimension d (number of frequencies) into M^d equal boxes. Among M^d+1 consecutive integer multiples of the frequency vector divided by 2π modulo one, two share a box. Their positive difference gives a displacement with every phase within 2π/M of unity in chord distance. Either these displacements have an unbounded subsequence as M grows or a repeated finite one is an exact period with unbounded multiples. Thus the encoding approaches identity in norm arbitrarily far out. Finite products with fixed interleaved gates obey the same conclusion by telescoping. Every bounded decision effect then approaches its zero-displacement probability. This excludes a uniform gap for that architecture. BPM1 uses a finite range and BPM2 with continuous fresh frequencies uses a different quantifier.

## OPEN

Do independently misweighted frequency bits recreate remote aliases inside the physical range? Seek a bound on fresh analog sensor distributions after distortion, including mismatch between legs, without assuming exact digital weights.
