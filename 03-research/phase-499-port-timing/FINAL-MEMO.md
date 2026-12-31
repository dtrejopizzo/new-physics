# CLOSED · Timing response after port selection

## Record check

[498-1](../phase-498-edge-registration/FINAL-MEMO.md) reopens with stochastic timing. [Search](bibliography/). Priority OPEN. Numerical grid, tail model and contamination example are post-design.

## PTR1 · PROVED · Port averaging

Retain EGR1–3, including complete collection, a common physical phase profile of chord variation ≤10, and 50000 independent attempts per delay. Add a time error after detection, sampled independently conditional on the delay setting and physical port. Its law can vary between ports and settings but is stationary within each and independent of true time, phase command, quadrature and preparation. Absorb an arbitrary common offset per setting into its clock. First assume remaining errors lie in [−j,j] ticks, j≤9, one tick equal to a millionth of the normalized window. Use exactly the EGR1 estimator.

At a fixed physical time write the pre-loss port intensities as (S+pF C)/2 for port p=±1, fair flip F=±1 and quadrature contrast C. With efficiency η_p and error law μ_p, averaging over F gives intensity η_p S/2 and signed intensity (score pF) η_p C/2 before applying the error. Thus summing over ports convolves both densities with the same probability kernel Ση_p μ_p/Ση_p after including mean efficiency. This commutes with all remaining linear score operations. The complex first moment therefore averages translated PTB1 densities, and the unsigned density remains bounded by 17. No deconvolution is required. Command-dependent errors would invalidate the cancellation.

## PTR2 · PROVED · Conditional risk with random minima

Use the **reported** minima relative to the two true clock origins, in ticks. Each is at least −j. Let H be their maximum minus j, clipped below at zero. Each reported minimum is at most the corresponding latent minimum plus j, so the EGR1 upper tail applies to H. Condition on reported minima and indices only. Times of finite detections still have densities even for discrete error kernels. The EGR1 survival rescaling therefore applies to the convolved moments.

For H≤x≤200 the physical argument offset from the nominal aligned coordinate in each convolution is the corresponding reported minimum minus an integration error, in [−2j,x+2j]. Across channels the difference is ≤x+4j. Both arguments remain on the required plateaus since the earliest delayed input is at least .0009−.000018 after start and the latest output is at most .059+.000218. For each fixed pair of integration errors apply EGR2 to these two translated signals with x replaced by x+4j. Average the real and imaginary inequalities over both kernels. They are linear in the positive comparison mean P, which averages to the comparison mean for the two convolved weights by independence. The PTB2 variance proof applies directly to the averaged weights with the same ratio and intensity bounds. In particular this does not assign one common random error to all shots.

Use the EGR3 tail sum with shifted risk f(x+4j) but unchanged tail. The [check](checks/ports.py) gives [failure ceilings](experiments/ports.txt) below .099511 for j=6 and .103538 for j=7. The latter is inconclusive. The radius is .18 radians including registration and all missing trials. Six ticks is sufficient, with no necessity claim.

For unbounded response couple to clipping each error at ±6. If each port has tail probability ≤2 exp(−20) outside this interval, the extra failure is ≤200000 exp(−20) by a union bound, keeping total failure below .1. This includes centered sub-Gaussian errors of scale ≤6/√40 ticks by exponential Markov optimization on each side. The check bounds the exponential using a rational Taylor sum.

## PTR3 · NO-GO · Rare early records

A 300-tick RMS specification alone cannot guarantee this estimator's target. Independently on each detection advance its time by 200000 ticks with probability 1/500000 and otherwise leave it unchanged. RMS is below 300 ticks. Centering the law by a constant leaves all within-setting differences unchanged. Each attempt detects with probability above .7 by REG3. By independence the probability of exactly one advanced record among both settings exceeds

    100000 · .7 / 500000 · (1−99999/500000) > .1.

Indeed sum disjoint choices of the advanced record and union bound the remaining advances. In that setting all other detections lie at least .2−.0901 after the selected minimum, beyond .059. Its statistic is zero, a declared failure. This example needs full unclipped timestamps. It rules out this RMS guarantee for the minimum rule only.

## OPEN

Can a robust timing origin retain the budget under rare contamination without a uniform tail promise? Physical window duration and measured detector response are still needed for hardware comparison.
