# A sequential charge probe with finite slew

## Record check
[Design](DESIGN.md), [Ramsey precedent](bibliography/), [thermal model](../phase-3026-thermal-parity/LAW.md), [kinetic residual](../phase-2982-kinetic-pulse/LAW.md), [ramp norms](../phase-2983-overlap-speed/LAW.md). Reopen 3026-7 by changing the detector and using two timed conditional fields. Pulse width, duration and parallel count were selected after deriving the estimates.

## FP3027A · CONDITIONAL · Compulsory channel and resources
Take K=2 or 6 independent fresh rings of 3026A. Instead of its encoded pair use one signal electron carrying the same disk in two flagged blocks with opposite Bloch vectors ±(Re z,Im z,0), equally probable. One additional probe electron begins in the equal positive rail superposition. Rail energies are matched, rail labels stationary during interaction, and flags preserved. No mobile launch dynamics is claimed. In units of 3022B, let τ=3·10⁻⁷. In the first interval of duration τ the signal rail one activates on every ring

    (2θ/τ) sin²(πt/τ) dΓ(f),

where f is the 2981A profile of unit support with edge width h=.015. In the immediately following equal interval the probe rail one activates the same profile. Time resets at the pulse start. Each angle differs from π by at most .001, possibly different between pulses and rings, fixed across trials. Free ring kinetic energy runs throughout. This assumes a common control from each rail to K distinct reservoirs. Spectators, gates and measurement apparatus cannot leak additional rail information. The first interaction is mandatory before access. Count 50000 pairs including calibration. Grant the signal oracle even 100000 targets without probes and known nuisance. Reservoir electrons and reset work are separate resources.

## FP3027B · PROVED · Thermal kinetic residual
Each fixed number sector has periodic kinetic operator on H² plus a smooth bounded real potential, self-adjoint on that domain. The interaction picture construction of 2982A applies sectorwise to both pulses. Use the direct sum propagator, purifying the thermal mixture with a copy of the initial momentum occupation labels. For density w, dimensionless temperature T and momentum q=2πj/L let M be the expected kinetic energy per length. Occupations are bounded by .0061 exp(−q²/T) by 3026A. Summing q² times this Gaussian gives

    M ≤ .0061 [T^(3/2)/(4√π)+T] < 34000.

Indeed on each positive or negative half-line the sum differs upwards from the integral in grid units by at most one peak by unimodality, giving correction ≤2T/L≤T.

Compare evolution for each initial determinant with free evolution multiplied by exp(−iα dΓ(f)), α the accumulated conditional angle. At |α|≤a·3.144 put

    J=4(a·3.144)²/h,
    C(a)=wJ+√{w[128(a·3.144)²+16(a·3.144)⁴]/h³+4MJ}.

The residual after removing the multiplier is dΓ(D) with D as in 2982B, phase αf. Its thermal mean is wα²∫(f')², since the mean current is zero. Its variance is Tr(C D (1−C) D)≤Tr(C D²) with C here the full thermal covariance. Indeed the diagonal occupation variance and the single substitutions sum to Σ_ij n_i(1−n_j)|D_ji|² for mean occupations n_i. The squared column norms integrate the second derivative and fourth power terms bounded in 2983B, plus the gradient term weighted by 4M. The odd momentum cross term cancels by symmetry. Gaussian decay makes these sums finite, justifying the sector estimates by summing squared residuals in the purification. Duhamel therefore costs at most A=τC(1) on the first interval and B=τC(2) on the second, even for a free second interval after the first field. These are vector errors per ring. No commutation of the field with kinetic energy is assumed.

## FP3027C · PROVED · Four paths
Let ψ_ij denote the normalized final purified ring vector for signal rail i and probe rail j. The free path 00 is exact. Errors on 01,10,11 relative to the corresponding cumulative phase trials are at most A,2A,A+B. The signal-only coherence before probing has modulus per ring at most

    d=exp(−1.08)+4hw+.001w+A.

Indeed sharp parity has mean ≤exp(−2w) by 3026B. Either edge is occupied with probability at most 2hw. On the plateau the phase mismatch is bounded by .001 times particle number. The cumulative phase trial on the free determinant gives the same expectation at every time by stationarity.

For the joint readout, inserting probe X between the two signal branches gives the complex amplitude

    Z=(∏⟨ψ_00,ψ_11⟩ + ∏⟨ψ_01,ψ_10⟩)/2.

The first overlap differs from one by at most 4hw+.002w+A+B since 2π per plateau particle is invisible. The second differs by at most .002w+3A because the two profiles coincide and only their angles differ. Thus telescoping products of contractions gives

    |Z| ≥ 1−K(4hw+.004w+4A+B)/2.

The replay conservatively uses .002w+5A+B instead of .004w+4A+B, valid since the chosen upper A exceeds .002w. No separate mode readout is needed. A single probe controls all rings, hence the average of products.

## FP3027D · PROVED · Information and calibration
Use the flagged signal axes and probe X with random eigenvalue labels, efficiency .997 and independent .01 bit flips as in 3021C. The product H of signed rail outcomes has score (H,σH) of mean Gz up to the known complex convention, |G|=.997²·.98² |Z|/√2. For any lower bound g on |G|, the calibrated disk risk is at most

    (2/27500+2/22500)/(3g/4)² + 4 exp(−22500g²/64)

by the 3026E ratio estimator, with 22500 known references sharing all nuisance parameters. The downstream signal coherence modulus s≤d^K gives the oracle lower risk 4/(24+200000s²/(1−s²)) by 3026E. An additional bound is (1−s²)^100000≥1−100000s². Indeed opposite unit endpoints commute blockwise, so every collective measurement is a randomization of the common eigenbasis data. For endpoint laws p,q the equal-prior squared-error Bayes risk is Σ 2pq/(p+q)≥(Σ√pq)² by Cauchy. Single-copy affinity is √(1−s²) and products multiply. The estimation target remains the entire disk.

## FP3027E · NUMERICAL · Explicit prices
[Exact replay](checks/control.py) and [output](experiments/control.txt) include positive Taylor lower sums for exponential denominators. For two rings the oracle risk exceeds .000918 and joint risk is below .000786. For six they are respectively above .523683 and below .001331. Ratios exceed 1.16 and 393. The larger ratio reflects loss of direct coherence under a different channel. The six-ring upper risk is actually looser.

For E₀=2.38·10⁻¹¹ eV, 30 mK is within the thermal range and each pulse lasts between 8 and 9 ps. The per-particle peak 2θE₀/τ is below .5 meV and maximum time derivative below .2 meV/ps by multiplying the peak by π divided by pulse duration. These are finite slew prices, not a hard Fourier cutoff or total drive work. The stationary rail model does not inherit a carrier speed from 3021.

## FP3027F · NO-GO · Optional channel
If the signal observer can intercept the input before the compulsory interaction, it can simulate this parameter-independent channel and probe measurement for known nuisance by appending the same baths and probe. Equivalently pull back the POVM. It can use the same targets and simulate the known reference law. Hence the downstream ratio cannot be a universal advantage over input access.

## FP3027G · OPEN · Device boundary
The local field is prescribed, not derived from screened electrostatics. Its spatial extent, synchronized coupling to independent rings, backaction on the rail wave functions, switching electronics, finite coherence, reset and analyser implementation need joint validation. Test spatial scale and a realizable interaction kernel first. No inference of experimental feasibility follows from pulse duration alone.
