# Exact paid identification on the delayed square
## Record check
[Screen](bibliography/), [sector compression](../phase-2724-sector-calibration/LAW.md), [circuit](../phase-2726-passive-pairs/LAW.md), [blind risk](../phase-2728-blind-counts/LAW.md). Reopen 2728-6. Keep every record, add four known inputs.

## PC2729A · CONDITIONAL · Contract
Keep BC2728 with independent repetitions, static common source-to-detector nuisance, and four reproducible incident standards at the corners of the square. Pair identical inputs within each cell. Allocate floor(N/10) pairs per cell including target. Every accepted addition counts. No success frequencies. Standard labels are known incident matrices, not known outgoing states.

## PC2729B · PROVED · Readout
For each four-bit record take the two signed count differences in C and D, even for totals excluded by BC2728. The mean vector is

    y(θ) = ηg [tr σ_j (C₀ + AρA*/d)]_{j=X,Y},

where C₀=P*FP, A=P*LU and d=tr(U*LUρ) as in SC2724, η=1−p. Independent number invariant inputs kill cross-copy one-body terms. The balanced splitter therefore preserves each input one-body covariance on either output port. Dephasing scales transverse components by g and uniform thinning multiplies means by η. The formula holds irrespective of output correlations.

## PC2729C · PROVED · Uniform projectivity
Let h=(1,θ₁,θ₂). Then (d,dy)=Mh with a real three by three matrix. Uniformly on the square, M differs from diag(l,ηg l²,ηg l²) applied to h by less than 50e in Euclidean norm, e=10⁻⁷. Indeed |d−l|≤4e, the transverse background norm ≤12e by Pauli duality, and ||AρA*−l²ρ||₁≤10e+25e² by SC2724B–C. Evaluate this error at zero and ±0.15 times each coordinate to bound the matrix error by 50e√(1+2/0.15²)<0.001 in Frobenius norm. Thus least singular value exceeds 0.15 and d>0.39. The response is an invertible projective map, even with nondiagonal blocking.

## PC2729D · PROVED · Fibres and upper rate
Order the four corners cyclically. The first three homogeneous columns form a basis and the fourth has no zero coordinate in it, since no three corners are collinear. The same holds for their normalized images. If H and Y are the first three input and output columns, and u,v the fourth columns, the response matrix is proportional to

    Y diag((Y⁻¹v)_i/(H⁻¹u)_i) H⁻¹.

Hence identical labelled laws force identical θ, even across different nuisance values. The inverse is uniformly Lipschitz on the feasible five-mean set: take closure of the bounded matrices in C, retaining the singular and denominator floors. The rational frame formula and target dehomogenization are smooth on a neighborhood of the compact image. Bounded derivatives cover short segments there, bounded outputs handle longer distances. Fit the five sample means by nearest point in that compact image (a fixed countable dense net within 1/N of the infimum also suffices). The fitted mean error is at most twice sampling error plus 1/N. Each of ten bounded components has variance at most 1/floor(N/10), giving uniform O(1/N) squared risk.

## PC2729E · PROVED · Lower rate
Fix F=0.6 on the band, perfect counts and no dephasing. The physical experiment on one accepted target is a channel from the qubit by EE2722B with scalar blocking. On θ=(±t,0) it can be simulated by drawing an X eigenstate label with probabilities (1±t)/2 and passing the state through the channel. Even N target labels have affinity (1−t²)^(N/2), so total variation is at most √(1−(1−t²)^N) by Cauchy–Schwarz. Standards are identical. For t=1/(2√N) and N≥12 this is ≤1/2 by Bernoulli's inequality. Wrong nearest-point decisions cost at least t², giving worst risk ≥1/(16N). Thus the calibrated rate matches even against unrestricted collective processing.

## PC2729F · PROVED · Information and scope
For each cell with positive pattern probabilities use rows √(allocation/probability) times the probability derivatives. On regular constant-support charts the efficient classical matrix is Gᵀ(I−Π_B)G for target and nuisance columns G,B by orthogonal projection of the score (different patterns are weighted by their probabilities). A target direction in the nuisance span would produce a joint derivative with all law changes zero, contradicting the differentiable inverse in D. This proves nonsingularity there. No sharp collective constant for this nuisance family follows. Neither the blind finite risk advantage nor a sea-specific effect follows from first moments alone.

## PC2729G · NUMERICAL · Control
[Exact arithmetic](checks/) tests projective recovery and margins. B–F DERIVED. Priority open.
