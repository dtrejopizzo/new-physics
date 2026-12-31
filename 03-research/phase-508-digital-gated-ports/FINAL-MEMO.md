# CLOSED · In-gate counts and digital time

## Record check

[507-1](../phase-507-dual-port-calibration/FINAL-MEMO.md) reopens without outer flags or exact tags. [Search](bibliography/). Priority OPEN. Post-design choices include cell averaging after a midpoint derivative bound was inconclusive at one timestamp per phase bin, and the resource allocation. This is deterministic time binning, with no random jitter across cell boundaries.

## GTP1 · PROVED · In-gate likelihood and calibration

Keep [DPC1](../phase-507-dual-port-calibration/FINAL-MEMO.md) except for timing and flags. Take P integer and use aligned equal cells of width h=1/J, J a positive integer, covering I=[−P,N+P]. Keep only port, command and cell or a single null symbol combining losses and detections outside I. Assume a fixed unknown mean efficiency η_d≥η₀>0 for each lag common to all inputs at that lag. The coherent phase response is also shared between inputs at each lag. All groups below are independent.

Use c trusted probe attempts per lag including zero. The in-gate click fraction has mean η_d p_d, where p_d=∫_I w_d is known from the probe; at d=0 take w₀=u². This follows by averaging the flip before conditioning. The DPC1 envelope gives p_d≥p*=2(N+2P)/(5H) since both path intensities are ≥2/(5H). Divide by p_d and clip to [η₀,1] to get η̂_d. Then E|η̂_d−η_d|²≤v=1/(4c p*²) by Bernoulli variance and contraction.

For every positive lag use a separate group of a probe attempts. In cell B use the sum of the complex scores divided by a η̂_d ∫_B r_d as phase estimate. For b fresh source attempts per lag average the DPC2 score product with this conjugated estimate using the cell average of K(x−x_i) in place of its timestamp value and divide by η̂_d. At lag zero use the unsigned cell kernel average divided by η̂₀ without any phase estimate. All null outcomes contribute zero and all denominators count attempts. Use the same random grid, Hermitian completion and density projection as DPC2.

## GTP2 · PROVED · A second-order digital error

First analyze the oracle statistic replacing estimated efficiencies by their true values. Write Π for whole-line projection by averaging over the clock cells extended to the line. The oracle probe mean on B is the r_d-weighted average of q_d there. Its modulus is ≤1 and its phase approximation error is bounded by cell oscillation. The oracle source mean before grid sampling is convolution by K of the cell projection of the gated slice times the response correction, where correction means q_d times the conjugate oracle probe mean inside the projection. The diagonal uses correction one. This identity follows by integrating against the cell-averaged kernel.

For an ideal unmasked slice f on the whole line,

    ‖K*(Π−1)f‖₂ ≤ 4h² ‖f‖₂.

Indeed against any unit L² test g move convolution to g and use orthogonality to bound by ‖(1−Π)f‖₂ ‖(1−Π)(K*g)‖₂. Cell mean subtraction costs at most h/π times the derivative norm by expanding in the cell cosine basis (the first nonconstant squared frequency is π²/h², with the derivative sine coefficients obtained by integration by parts). The band of f gives derivative norm ≤2π‖f‖₂. The derivative multiplier of K has modulus ≤2π since |ν|(2−|ν|)≤1 on the taper. This proves the estimate.

Sum over matrix diagonals after averaging the independent shift. The sum over signed integer lags of squared slice norms is ≤1 by DPC2, so digital Frobenius error in root mean square is ≤4h². Clipping after projection costs ≤N/(π²P²) as before because the gate is a union of cells, cell projection contracts L¹ and exterior cells are at least P away from selected centers. For interior phase bias both projection and convolution contract L². Thus DPC3 gives E≤Λh for separate Lipschitz responses or E≤2√h V for the common endpoint model. No derivative of the distorted output is assumed.

## GTP3 · PROVED · Noise and total risk

Write G'=G(1+8h/H). The oracle probe cell covariance is bounded by 4G'/(aη₀h) times identity. Indeed the relevant ratio is ∫_B w_d/(∫_B r_d)². Use w_d≤G r_d² and max r_d/min r_d≤1+8h/H, since r_d≥2/(5H) and |r_d′|≤π/H² by the Fourier integral of sinc. The source kernel vector still has expected squared norm ≤C=8/3 over the random grid by Jensen on the cell. The DPC2 expansion therefore gives oracle fluctuation bound

    W=C[4(2N−1)/(bη₀)+4G'/(aη₀)+32G'(N−1)/(abη₀²h)].

For clarity, the linear probe term uses the integral of the cell-averaged kernel times q_d f_d on each cell. Cauchy–Schwarz contributes h, shift averaging contributes C and summing squared slice norms contributes at most one. For the product use the pointwise phase variance bound times the source score second moment. No separate independence of bins is assumed.

Each actual diagonal multiplies its oracle statistic by g_d=(η_d/η̂_d)^j with j=2 for positive lags and j=1 for zero. By derivative bounds on [η₀,1],

    E g_d² ≤ 1+4√v/η₀⁵,     E(g_d−1)² ≤ 4v/η₀⁶.

After conditioning on the grid the centered oracle fluctuation is independent of gain estimates and orthogonal in expectation to the gain error times the oracle mean. The total squared oracle mean averaged over shifts is ≤1 by the signed slice bound and the contractions of gating, correction, projection and convolution. The expected trace distance is therefore bounded by

    √ε + ε + (√N/2) [ N/(π²P²) + 4h² + E
       + √((1+4√v/η₀⁵)W + 4v/η₀⁶) ].

At fixed response budgets and fixed target above √ε+ε take P proportional to N, J proportional to N, a,b proportional to N² and c proportional to N with sufficiently large constants. This retains cubic sufficient total attempts and linear fixed lag count. It requires O(N²) clock cells in the gate and an external input with known in-gate intensity. Unknown input-dependent loss is outside this conclusion.

## GTP4 · PROVED · Combined accounting

Take the nonempty DLY4 example with N=P=4, ε=.0025, η₀=.8 and Λ=.1. Use 240 cells (h=.05 in Nyquist time units), 48000 phase probe attempts, 8000 efficiency probe attempts and 44000 source attempts. The [rational certificate](checks/gate.py) and [receipt](experiments/gate.txt) give mean trace error below .388466 with 100000 total attempts. This certifies the risk formula for ideal known cell integrals. Finite-precision implementation of the readout weights is separate.

## OPEN

What remains of this guarantee under shot-dependent timing shifts or a differential reference clock? A physical front end must also realize the known probe and stationary response, and the example alone supplies no macroscopic comparison with a signal-subspace receiver.
