# CLOSED · Approximating a thermal functional with one programmable mode

## Record check

[468-1](../phase-468-blind-monitor-bank/FINAL-MEMO.md) reopens for approximate estimation. [Search](bibliography/). Priority OPEN. The weighted centroids, ramps and arithmetic example are post-design refinements.

## RFS1 · PROVED · Fourier sampling without a known pulse

Use the real unit early capture mode g of [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) supported in a known interval of length D centered at zero, with known emitted power b>0, independent fresh thermal inputs and a fixed repeatable device. Let h be the real unit emitted shape. Target the coefficient

    J(g)=∫₀^∞ w(x)|ĝ(x)|² dx,      w(x)=1/(1+exp(x/θ)).

By reality it equals the negative-frequency functional in HTC2. It is not the full finite-carrier disturbance. On the real space it is the quadratic form of the multiplier w(|x|)/2, of norm ≤1/4. Consequently |J(g)−J(h)|≤b/[2(1−b)] by HTC1, without a derivative bound on g. This error matters at fixed b.

Choose a real envelope r equal to one throughout the interval and taper linearly to zero in an unused margin of length l on each side. Assume these margins do not overlap any other writer emission. Let D₀=‖r‖²=D+2l/3. Select a positive frequency with density w/(θ log 2), then choose the real mode r cos(2πxt) or r sin(2πxt) with probability proportional to its squared norm, normalizing the chosen vector m. The two squared norms sum to D₀. Thus with u=⟨m,h⟩,

    E u² = J(h)/τ,       τ=D₀ θ log 2.

Only one setting is read on each use. This is a family of selectable modes, not a fixed finite-dimensional observation algebra.

## RFS2 · PROVED · Finite grid and control

Restrict the frequency law to [0,F], renormalize, and replace each frequency by its w-weighted cell centroid in a partition of maximum width d. Set τ=D₀∫₀^F w for this implementation. Then the absolute deviation of τ E u² from J(g) is at most

    B=b/[2(1−b)] + exp(−F/θ)/2 + θ log(2) D (2πD)² d²/8.

The tail uses real Parseval symmetry. For the centroid term differentiate the double integral for |ĥ|² twice. Its second derivative is bounded by (2πD)²‖h‖₁²≤(2πD)²D. The first-order term vanishes by the centroid choice and the cell variance is at most d²/4 by comparison with its midpoint. All centroids are strictly positive on nonempty cells, so both real modes have positive norm. The finite family has RMS frequency bounded by

    (√(2/l)+2πF√D₀)/(2π min_j ‖r times trigonometric factor j‖₂)

by differentiating the unnormalized modes and using Plancherel. This does not impose hard spectral support or give a circuit to realize the mode filters.

## RFS3 · PROVED · Finite confidence guarantee

For each independent setting draw measure two batches of k=ceil(1/b) fresh [FWI1](../phase-467-field-witness/FINAL-MEMO.md) scores at that same setting. Reverse the sign so their conditional means are √b u. The conditional variance is (1−bu²)/2 by FWI1. Divide each batch mean by √b, giving independent conditional estimates Y,Z of u with variance ≤1/2. Use τYZ per group. Its mean is τ E u². Its second moment is at most τ² E[(u²+1/2)²]≤2τ² E u²+τ²/4 since |u|≤1. In the continuous design E u²≤1/(4τ). For the grid, the quadrature surplus must also be included. Use E u²≤(1/4+B_grid)/τ, with B_grid the last term of B. Thus variance is at most V=2τ(1/4+B_grid)+τ²/4. For G groups the error is at most B+t with probability at least 1−V/(Gt²) by Chebyshev. This gives inverse-power order for fixed target precision as b decreases. Conversely for θ=5,D=1 the HTC3 pair has J separation above .09, so a uniform error ≤.04 at confidence .95 would distinguish it, requiring Ω(1/b) fresh uses by FWI2 in that regime.

The [check](checks/) and [receipt](experiments/random.txt) specialize to b=.0001, θ=5, D=1, l=.05, F=40, 4096 cells and t=.03. The bound on bias is below .01 and the confidence at least .95. The sufficient number of attempts exceeds two billion. This conservative upper bound is not a lower bound or a viable hardware budget. The grid assumes exact mode and probability controls. Only the inequalities and resource arithmetic are certified, not physical sampling.

## OPEN

Reduce the variance using simultaneous monitoring or a precomputed finite frame. Determine whether an unknown pulse can be certified within 100000 diagnostic attempts, without relying on an oracle for the troublesome directions.
