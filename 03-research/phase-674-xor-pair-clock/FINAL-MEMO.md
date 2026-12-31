# CLOSED · Structured pair synthesis and noise during gates

## Record check

[673-1](../phase-673-compressed-pair/FINAL-MEMO.md) supplied the 92 effects and a dense 13776-pulse upper bound. [Search limits](bibliography/README.md). The parking orientation, smaller rotations and noise law were chosen during analysis. [Exact checks](checks/xor.py), [receipt](experiments/xor.txt). The first attempt parked each wedge at the larger endpoint and needed seven spare cells in the last row. Only four are available.

## XPC1 · PROVED · A 230-pulse dilation in the CPI2 primitive set

Use the same 8 by 12 rail grid with one electron per bank. The first eight columns carry inputs. Write ⊕ for three-bit XOR and w(0)=−1+2i, w(j)=1 otherwise. The desired symmetric amplitude from ordered input (i,j) to (x,z) is

    (−1)^(z·(i⊕j)) conjugate(w(i⊕x) w(j⊕x))/16.

This follows from the square root of the Hoggar weight and the orbital normalization in CPI1. The following operations are all unitaries on the grid.

1. In row i permute column j to d=i⊕j on the active columns. Seven nonidentity involutions each use four transpositions, costing 28 conditional pulses.
2. For each d≠0 pair rows i and j=i⊕d. Orient i to j when j−i modulo eight is 1,2,3 or when it is 4 and i<4. Use one Hadamard per pair in column d placing the normalized sum at i and difference at j. The 28 differences are precisely the wedge outputs up to signs. Move each to a distinct spare column in its row by a swap. The cyclic orientation contributes three incoming edges per vertex plus at most one diameter. Hence 28 splits and 28 swaps suffice. No subsequent operation touches the spare columns.
3. For d=0 apply the eight-row matrix with entries conjugate(w(i⊕x)²)/√32, row x and column i. For d≠0 the four sum inputs must map to columns with entries conjugate(w(i⊕x)w(j⊕x))/4. These eight-component columns are constant on each output pair x,x⊕d. Their Gram matrix is identity: the integer check sums the eight Gaussian products for every d and every pair of representatives, giving diagonal 16 for d≠0 and 32 for d=0 before normalization, zero off diagonal. Thus for nonzero d use a four-row unitary on the representative rows with entries √2 times the desired representative amplitudes, followed by four balanced splits into the vacated partner rows. A dimension l unitary costs at most l(l−1)/2 rotations and l phases by CPI2. This step costs 36+7(10+4) pulses.
4. Apply the three-bit normalized Walsh transform on the active columns of the second bank, identically on every row. Twelve unconditional two-rail Hadamards suffice. Each ordered input with d≠0 has sum amplitude 1/√2 before step 3, giving the required denominator √2·4·√8=16. For d=0 the denominator is √32·√8=16. Thus the 64 outputs implement exactly the required amplitudes, in addition to the 28 parked wedges.

Total 230 elementary pulses including 12 unconditional ones. The counts compare two sufficient compilations, not lower bounds. With the bounded controls of CPI2 a sufficient padded slot is (230+36+1)τ+t_aux under the same transport, reset and processing assumptions. This does not scale down unspecified auxiliary latency.

## XPC2 · CONDITIONAL · Dynamic noise through the compiled sequence

Keep BEX1's ideal flag and greedy matching. Model one slot of extra storage for the older sample by known isotropic depolarization with visibility w_s=exp(−b). Fresh samples have no such loss. For a matched pair impose the master equation on the entire 96-dimensional charge sector during all gates including idle intervals,

    ρ' = −i[H(t)/ℏ,ρ] + γ(t)(Tr(ρ) I/96−ρ),   γ≥0.

The integrated rate is a_p. In the interaction picture the maximally mixed fixed point is unchanged, so the exact channel is ideal evolution with weight exp(−a_p), otherwise complete replacement by I/96. This is collective isotropic mixing, not arbitrary local dephasing. For singleton readout allow analogous replacement on eight rails of integrated rate a_s. Assume no other errors, independent events, fixed known exposures, and common basis randomization as in BEX2. Leave public basis preparation ideal or include its independent per-input isotropic exposure in b as an upper bound on each input's total premeasurement exposure.

Map the four formerly impossible outcomes to a uniformly selected wedge using private randomness. Uniform pair replacement then produces a symmetric ray with probability 64/96 and otherwise a uniform wedge. Both classes have zero conditional mean internal score by the design resolution and wedge symmetry. Store the same integer scores as CPI1, including the correct flags. For a matching pair the internal score squared norm at the origin is 4·16(Tr R²−4/8), with R the summed reduction. This is 224 on an equal-product ray and 96 on a wedge. Ideal mean is 168 since the symmetric sector has weight 36/64. Replacement mean is (2·224+96)/3=544/3. In particular it is ≤224. A singleton has squared norm 56 even after replacement.

## XPC3 · PROVED · Local score estimator under XPC2

Let p be expected matched pairs per arrival in a BEX1 frame and V=56+56p. Use the ideal internal score as a statistic, without pretending it remains the true likelihood score. At the origin each conditional group mean vanishes. Independent groups given flags therefore have additive covariance. Averaging the public frame rotations and flag symmetry as in BEX2 makes both the covariance and the mean derivative scalar on the 126 internal coordinates. The latter follows also because each pair effect has identical reductions on its two sites: each site's derivative contributes half the ideal internal derivative. Thus aging one member multiplies the pair response by (1+w_s)/2 before gate attenuation. An aged singleton has factor w_s and a fresh singleton factor one. The known derivative is obtained by weighting each ideal group covariance by these factors and exp(−a_p) or exp(−a_s), averaging the finite flag histories. Flag derivatives are unchanged and orthogonal to the internal statistic.

If b+max(a_p,a_s)≤a<1, the per-arrival internal derivative trace is at least (1−a)V by exp(−a)≥1−a. The covariance trace is at most V+56pa since pair replacement probability is at most a. Divide the decoded statistic by its actual known derivative matrix to obtain local unbiasedness. Using 42 data frames and one drain frame, the ratio to the ideal separate lower bound of BEX3 is at most

    (43/42) [1/4 + 126²(V+56pa)/((1−a)V)²] / [1/4 + 126²/56].

The exact check rounds this bound upward to .804, .862 and .972 at integrated exposures .02, .05 and .10 respectively. This includes unequal one-slot storage. For instance with constant pair rate γ and no extra pair idle time the pair contribution is at most 230γτ. Storage and singleton costs must still fit the same exposure budget. This is a sufficient condition on rates, not a measured noise tolerance for a particular chip.

## OPEN

Test anisotropic charge dephasing and unknown calibration under actual rail pulse paths. No measured coupling rates, full electronic source model or priority clearance are supplied.
