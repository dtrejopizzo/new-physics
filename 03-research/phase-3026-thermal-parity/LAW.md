# Local parity recovery and the placement of readout noise

## Record check
[Design](DESIGN.md), [source comparison](bibliography/), [half occupations](../phase-2978-local-parity/LAW.md), [ramps](../phase-2981-operating-box/LAW.md), [disk](../phase-3021-parallel-transit/LAW.md), [thermal scale](../phase-3022-thermal-scale/LAW.md), [prior](../phase-3023-raw-likelihood/LAW.md). Reopen 3025-7 with multiple localized modes. Replace the moving transit by a controlled impulse. The design constants and risk estimates are post-design choices.

## TP3026A · CONDITIONAL · Experiment
Use two independent spinless free thermal rings of length L≥2, fresh on each pair, density .540 to .541 and dimensionless temperature 108000 to 110000. On each unit interval let C be the compressed covariance. Its trace is w, the density, and its norm is at most ν=.006 by 3022B. Retain the two-electron disk input of 3021A, with ideal encoding into rails 00 and 11, equal block probabilities and opposite coherences. Every downstream observer receives the same compulsory channel. Branch 11 applies one local phase kick per ring, branch 00 none. No residual signal motion or other informative signals. No bypass. The first calculation uses sharp regional parity R as kick. Only the spatially smoothed model below is used for the risk comparison.

## TP3026B · PROVED · Exact optimal signed contrast
Measure k orthogonal local modes, independently thinning occupied bits with probability of retention η then flipping each reported bit independently with probability δ≤1/2. Optimize |E[R h(bits)]| over all functions of modulus at most one and all such mode families. Let λ_i be the descending eigenvalues of C, D=C(I−2C)⁻¹ and r=det(I−2C)>0. The optimum equals

    r ∏_{i=1}^k max(1, 1−2δ+2(1−2δ)η λ_i/(1−2λ_i)).

Indeed the local gauge-invariant quasifree density is diagonal in natural occupations with independent Bernoulli weights by Wick expansion. Weighting with R and dividing by r replaces each occupation mean by −λ_i/(1−2λ_i). The signed density has trace norm 1/r. These products converge since Σλ_i is finite, with probability of any omitted occupation bounded by its tail sum. In arbitrary measured modes the signed inclusion moments are principal minors of the compression of −D by multilinearity of Wick contractions. With isometry V from the measured coordinates, the noisy inclusion moments are minors of

    B = δI − (1−2δ)η V* D V,

by expanding products of conditional bit means. Inclusion-exclusion uniquely determines the signed bit law. Diagonalize B and assign independent signed occupations with its eigenvalues b_i as means. Their diagonal operator rotated by the induced exterior powers has the required minors by the same expansion. The absolute sum of its measured diagonal is at most its trace norm ∏(|b_i|+|1−b_i|), by triangle inequality on each spectral term. This bounds all decoders and equality holds in its eigenbasis with the sign decoder. Since b_i≤1/2, each factor equals max(1,1−2b_i). The ordered compression eigenvalues of D are bounded by the corresponding full eigenvalues by the Rayleigh subspace principle. Taking the first k natural modes attains every bound. These ideal local modes need not have finite kinetic energy.

## TP3026C · NO-GO · Independent errors
If δ≥(1−2δ)η ν/(1−2ν), every factor is one. Thus at one percent independent flips even noiseless capture before those flips cannot improve the sharp parity correlation over a constant guess, for any finite k. This concerns absolute signed contrast, not Fisher information. For a smooth kick differing in state-vector norm by ε the optimum changes by at most ε, by measurement contraction. Even with perfect bits the sharp optimum is the tail product ∏_{i>k}(1−2λ_i)≤exp(−2(w−kν)), below .9 through k=81. This is a necessary cost for sharp contrast .9, not a minimum for the smoothed instrument.

## TP3026D · PROVED · Finite spatial resolution
Take the first 1500 normalized Dirichlet sines on the interval, zero outside. These lie in the kinetic form domain H¹ with individual energy (nπ)² in bath units. For a restricted unit-amplitude plane wave of momentum q with |q|≤πk/2 and n>k, integration gives coefficient modulus at most 2√2 nπ/((nπ)²−q²), hence squared modulus below 2/n². The missing trace from these momenta is at most 2w/k. Above this cutoff use the bound ν exp(−q²/T)/(1−ν) on the occupation. Half the exponent exceeds 23 in magnitude. The remaining Gaussian sum divided by L is at most 1/L+√(2T)/(2√π) by monotonicity on each half-axis. Thus total omitted occupation is below .00073.

For the sharp kick, take parity of all detected occupations after independent loss with η=.997. Because the included and omitted number operators commute, a wrong parity requires at least one omitted or lost particle. Its probability is at most .00073+.003w by expectation. Now use the smooth 2981 ramp f with both edge widths .001 and phase π, so the actual kick U multiplies each coordinate by exp(iπf). Its one-body derivative has modulus ≤2000π and it preserves H¹ in each finite sector. The added kinetic expectation for a stationary symmetric gas is wπ²∫|f'|²≤4000wπ² by the zero mean current and total variation two. On the subspace with no edge particles U agrees with R. Thus the squared norm of their difference on a purification is at most 4·.002w. The amplitude error is below .066 by Cauchy for every contractive decoder. For the untagged expectation the error is at most 2·.002w by commutation with edge number. Consequently

    |E U| ≤ exp(−2w)+.004w < .343,
    |E[M U]| ≥ .98[1−2(.00073+.003w)−.066] > .91,

where M is detected parity with a single independent one percent flip after aggregation. This explicitly requires aggregation before that noise. Software multiplication after independent detector flips is a different experiment.

## TP3026E · PROVED · Continuous reconstruction
Use the random rail axes and labels of 3021C with full spatial collection, rail efficiency .997 and independent one percent rail flips. Multiply both signed rail outcomes by the two bath signs. The score (H,σH) has mean Gz by the off-diagonal product, with |G|≥.91²·.997²·.98²/√2>.55. The unknown common complex gain is calibrated with 22500 pairs at z=1 alongside 27500 target pairs. As in 3019E, divide target mean by reference mean above threshold 3g/4, g=.55, project to the disk and otherwise return zero. The accepted squared error in expectation is bounded by (2/27500+2/22500)/(3g/4)² by independence and bounded second moments. Rejection requires one reference component error ≥g/(4√2), with probability at most 4 exp(−22500g²/64) by bounded independent tails.

Grant the signal oracle all 50000 pairs as targets with known channel. Each block is a logical qubit with rotated or reflected disk coordinates scaled by s≤.343² from tracing both rings. For Bloch vector b and derivative a the symmetric logarithmic derivative is (a+c b)·σ−cI with c=b·a/(1−|b|²), by anticommutation. Its second moment is |a|²+(b·a)²/(1−|b|²)≤s²/(1−s²) for either coordinate. The block probabilities are fixed. On independent copies the centered scores add and effect Cauchy bounds the classical information even for collective measurements as in 3021D. With the radial disk prior of 3023E the minimax risk is at least 4/(24+100000s²/(1−s²)). The integrated score argument covers biased estimators. Both experiments spend 100000 incident electrons, excluding reservoir resets.

## TP3026F · NUMERICAL · Conditional advantage
The [rational replay](checks/control.py) uses positive Taylor sums for exponential denominators. [Output](experiments/control.txt) gives signal risk above .002801 and joint risk below .000950, a ratio exceeding 2.94. This compares against the entire downstream signal class for this compulsory impulse only. The different noise placement and dynamics prevent a direct performance ranking against 3025.

## TP3026G · OPEN · Hardware boundary
There are 3000 bath modes per pair, with highest form energy (1500π)² per normalized mode. Finite spatial energy leaves instantaneous switching, ideal encoding, aggregate parity extraction and reservoir renewal unpriced. No device or universal law follows. Next bound finite-duration kick and parity acquisition under free kinetic motion, including the cost of aggregation before independent readout noise.
