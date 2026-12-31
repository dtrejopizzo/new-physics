# CLOSED · Fixed-budget substitution for the electronic disk
## Record check
[Screen](bibliography/). DERIVED. Reopen 1550-3,4 at a fixed operational target. The inverse frontier, curvature, simulation and finite margin are post-design. Use [1537](../phase-1537-late-mixer/FINAL-MEMO.md) and [1538](../phase-1538-switch-cap/FINAL-MEMO.md) with fixed finite dimensionless caps H,D, strict slack r*<1, full transverse phase control, free public preset, perfect private F twirl and no waveform side channel. Each protected slot is individually priced. Let a=arccos(−1/4)/2 and b=BT. Work at exactly the vector budget Q=q_v(b,a) of [1546](../phase-1546-band-exponent/FINAL-MEMO.md). The bound is relative to this theoretical optimum, not a calibration of its value in joules.

## DF1551A · PROVED · Pointwise cap substitution for every spectrum
At price ≤Q the largest attainable Bloch displacement with arbitrary axes is exactly 2a. Compactness gives attainment and any larger displacement can be reduced continuously to 2a by scaling down the entire pulse with strict reduction of its positive price. Let m be the maximum nonnegative signed scalar pulse area at price ≤Q, with the same caps. Then m≤a by the same scaling argument. The scalar controller realizes the entire cap of radius 2m by scaling and orienting its maximizing waveform. Let Δ=a−m.

Take any vector minimizer. Its projection along the mean costs at most Q, hence its mean norm M is at most m. By [1547 C](../phase-1547-turning-layer/FINAL-MEMO.md) its integrated norm is a+O(h) and L−M=O(h) for L the integrated norm, h=(log(b/2)/(b/2))^(2/3). These estimates use only the scalar upper price and the area constraint. Thus

    0 ≤ Δ ≤ a−M = O(h).

No regularity of normalized transverse components is needed. For a minimizer of effective angular frequency k as in [1550 A](../phase-1550-fast-motion/FINAL-MEMO.md), also Δ≤a(1+H)D²/[(1−cos a)k³]. A scalar minimizer at the same price implies Δ=0. This compares radii at one price, leaving q_s(b,a)/Q undetermined.

## DF1551B · PROVED · Exact one-sided curvature of the calibrated score frontier
Write C_s for minimum linear score cost at this scalar budget, optimizing the fixed first angle and public preset. The vector optimum is eight. With τ=cos(2m)+1/4≥0, the [1538 C reduction](../phase-1538-switch-cap/FINAL-MEMO.md) gives, as Δ↓0,

    C_s = 8 + (384/37)τ² + O(τ³)
        = 8 + (1440/37)Δ² + O(Δ³).

Indeed the cap height is −1/4+τ. For small positive τ the axial mean μ ranges from zero to 4τ/3. Put x=1/4+X=(1−μ)(μ+1/4−τ), y=1/4+Y and z=1/2+Z=1−μ²−x−y. Thus X=3μ/4−τ+O(τ²). The frontier objective is (√(1/x+1/y)/2+1/√z)². Its Taylor expansion is

    8 + 8[μ²+4(X²+Y²)+(X+Y)²] + O((|μ|+|X|+|Y|)³).

At τ=0 equality requires μ=X=Y=0. Feasible μ=0,Y=0 gives excess O(τ²), so compactness away from singular triples forces convergence to equality, and positive definiteness forces |Y|=O(τ). Substitute the linear part of X. The unrestricted quadratic minimum occurs at μ=36τ/37, X_linear=−10τ/37, Y=2τ/37 by differentiation. The proposed μ,Y satisfy x≤y≤z for sufficiently small τ. This matches the lower expansion with a four-setting feasible design. Finally τ=(√15/2)Δ+O(Δ²).

Consequently the excess optimal score cost at this price is O((log b/b)^(4/3)) for arbitrary mixed spectra. This is a second-moment design objective with calibration, not an assertion of equality of statistical minimax risks.

## DF1551C · PROVED · Uniform simulation of the electronic record
There is also a bound without reoptimizing the estimator. For each original private direction replace it by its radial truncation to the scalar cap, keeping the original labels, setting probabilities, first angle and preset. The Euclidean direction difference is at most 2Δ. By 1537 A the conditional small-word weight after F lies in [1/8,5/8], since the coefficient vector before division by eight has norm ≤2. The replacement changes it by at most Δ/2. Spectator weights and conditional within-sector states are common. For either orientation the Bernoulli relative entropy is bounded by the chi-square divergence, at most 16Δ²/7 since p(1−p)≥7/64.

For product schedules with arbitrary shared classical randomization independent of the disk, grant the private labels and all sector draws. The chain rule bounds the joint divergence by 16NΔ²/7. The actual output for each fixed hidden device is a common processing of these classical draws, including any memory interactions, losses and collective terminal readout. This requires the discarded twirl coins to remain unavailable and the device dynamics to depend on the switch only via the prepared state and unchanged public history. By Pinsker and contraction the trace distance is at most

    min(1,√(8N/7) Δ).

Thus for any loss in [0,1] the difference in expected loss under the same decision rule is bounded by this quantity, uniformly over the disk and the common nuisance class. For projected disk squared error multiply by four. Taking suprema and infima preserves the one-sided simulation inequality, and inclusion gives the reverse ordering for optimized risk. In particular for N=o((b/log b)^(4/3)) the absolute difference vanishes, including any fixed N≤100000. The observation model here is the private twirled product experiment, not arbitrary coherent encodings. The bound need not be informative at moderate b.

## DF1551D · NUMERICAL · A finite radius tolerance
Whenever Δ≤.01 radians the available cap includes height −1/4+.02 by the cosine Lipschitz bound. In the pole and three-point rim construction use this height, μ=.02, y=1/4, x=(1−μ)(μ+.23), z=1−μ²−x−y. Choose equal squared first-angle sine and cosine (1537 notation). The signal and gain score energies are A=(1/x+1/y)/2 and B=2/z with zero cross terms. By [1537 D](../phase-1537-late-mixer/FINAL-MEMO.md) the clipped risk bound is 286(2A+B)/(N g₀²), since the two vector martingale second moments are at most 286A/N and 286(A+B)/N. At N=100000 and predictable average gain floor g₀=.98 this is ≤.035870, including calibration. [Rational checks](experiments/local.txt) also give score cost ≤8.004352. This is a sufficient radius tolerance, not a certified bandwidth at which that tolerance holds.

## Decision
Persistent fractional improvement of exact-angle pulse price remains possible in principle. Its relevance to bounded-loss finite-shot disk decisions is now limited at fixed optimal budget. Next compare the calibrated disk experiment with all matched marginal and signal-subspace receivers under common nuisance and control costs. Hardware, repeated-train interference, priority and all four gates remain OPEN.
