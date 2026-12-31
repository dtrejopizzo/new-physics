# CLOSED · Equal register channels can hide unequal thermal costs

## Record check

[465-1](../phase-465-mismatch-scale/FINAL-MEMO.md) reopens at fixed transfer and action with full terminal register access. [Search](bibliography/). Priority OPEN. The quantitative scalar example and multiple calibration temperatures were added after the kernel construction.

## HTC1 · PROVED · Identical terminal channels

Fix any finite matched late cascade of MIS3 with smooth compact controls, r writer and r reader modes, transfer Λ, and an earlier open time interval. Fix positive temperature θ and a fresh gauge-invariant quasifree thermal field with occupation f_θ. Use the carrier parameter ν and early emitted power b=α²/ν² with fixed α>0, small enough that b<1−s_v, where v indexes one active writer coordinate. No controller log or field output is given to the observer. Both terminal registers including their joint quantum state are accessible.

On an early unit interval use any real normalized Lipschitz g vanishing at the endpoints. For a different interval length apply the same construction with its own normalized functions. In physical coordinates use scalar capture coupling

    β(t)=√b g(t)/√(1−b+bF(t)),     F(t)=∫_start^t g².

Its integral of squared amplitude is −log(1−b). Direct integration of the local memory equation gives terminal early writer row √(1−b) times its initial coordinate plus √b times the incident g mode. The emitted column is −√b h with

    h(t)=√(1−b) g(t)/(1−b+bF(t)).

Indeed the propagator from the start is √((1−b)/(1−b+bF(t))). The emitted fraction through t is bF(t)/(1−b+bF(t)). Thus h is normalized and h−g is O(b) in L². In the rotating frame this is MIS3 with early column −√b M_{−ν}h. The first slew is uniformly bounded on any fixed finite-dimensional Lipschitz family because ν√b=α. As in MIS3 choose the late writer coupling to emit exactly E₀ from the original initial coordinates, and leave the reader unchanged. The early survival matrix is diagonal with v entry √(1−b), independent of g. Thus the entire late evolution, full register-to-register matrix, transfer amplitude and action are identical across these g choices.

Write the full terminal register vector as a linear CAR transform of the original registers plus a field part. The latter is a fixed vector times the early g coordinate plus at most 2r fixed late field functionals with representing vectors l_j. The coefficients and the l_j can depend on ν but not on g. This follows by composing the early terminal row with the late evolution, since early emitted output has passed the reader before it switches on. The early coordinate is orthogonal to all l_j by support. Impose also

    ⟨g, f_θ l_j⟩=0    for each j

where f_θ denotes the Fourier multiplier. These are at most 4r real homogeneous linear constraints on real g. By reality and f_θ(x)+f_θ(−x)=1 the occupation of g is exactly 1/2. Therefore the full finite list of incoming field functionals has the same CAR Gram matrix and covariance for every normalized solution. The inputs are gauge-invariant quasifree, so all balanced moments are determinants of those covariances and unbalanced moments vanish. Normal ordering with the common Gram matrix gives all remaining moments. Expanding each terminal polynomial proves equality of the complete register channels for every independent register input, including non-Gaussian preparations and retained ancillary systems. The same proof works with a fixed finite list of calibration temperatures by imposing all their cross conditions. The fields must be fresh in repeated experiments.

## HTC2 · PROVED · A separated continuum field statistic

Define

    J_θ(g)=∫_{x<0} (1−f_θ(x)) |ĝ(x)|² dx.

For a writer with v occupied, MIS3 gives the change in ν² times signed depletion relative to the matched baseline as −α² J_θ(g)+o(1). The minus sign in the early emitted column does not change this squared contribution. This estimate is uniform on the finite-dimensional unit spheres used here. Indeed h−g=O(b), the early kernel norms in MIS3 use only normalization and bounded inverse, and the late restricted column tail is independent of g. The register cross term is bounded by that fixed derivative tail times the bounded early norm. Thus the constraints may be solved anew at each ν.

On any fixed real space of dimension 4r+1 of smooth compact pulses, J_θ has a strictly positive minimum on the unit sphere by compactness and reality. There is another real space of that dimension on whose unit sphere J_θ is uniformly smaller than half this minimum. For example multiply an orthonormal smooth real basis by √2 cos(2πLt). Its Gram matrix tends to identity by integration by parts. On every fixed frequency interval the translated Fourier tails tend to zero, and outside a large negative cutoff the weight is exponentially small. Finite dimension makes these estimates uniform after normalization. Each space contains a normalized solution to the HTC1 constraints by dimension. Increase the dimension correspondingly for multiple calibration temperatures.

It follows that for every sufficiently high finite ν there are two admissible continuum devices with exactly equal terminal channels and a field deficit difference bounded below by a positive constant times ν⁻². Both converge in envelope sup norm to the same late design. No estimator using only these channels can consistently distinguish the devices by repeating fresh experiments, even adaptively. For estimation of the signed deficit the two-point squared risk is at least one quarter of the squared difference by completing the square. This does not apply if the pulse identity is known externally.

## HTC3 · PROVED · An explicit scale

Take r=1, θ=5 and a unit early interval. For the low space use √2 sin(jπt), 1≤j≤5, extended by zero. Each unit combination has Fourier second moment at most 25/4 by derivative orthogonality. At least 3/4 of its mass is within |x|≤5. Half of that is negative and the weight there is ≥1/(1+exp(1))>1/4, so J_θ≥3/32.

Use √2 sin(2πnt), 1000≤n≤1004, for the high space. Integrating exponentials bounds each Fourier amplitude on |x|≤30 by √2 n/[π(n²−x²)]≤.001. Thus a unit combination contributes at most 30·5·10⁻⁶ on the negative central interval and less than exp(−6) outside. The [check](checks/) and [receipt](experiments/twins.txt) give a J separation ≥.0911. Hence for sufficiently large ν the absolute deficit difference exceeds .09 α²/ν². No onset frequency has been certified. These packets have very different spectral content and are not constrained to a common hard band.

## OPEN

Can a low-cost independent field statistic or a witnessed bound on the actual pulse spectrum break this ambiguity? The example concerns unmonitored implementation variation. It is not evidence of electron compositeness, failure of quantum mechanics or an optimal passive detector.
