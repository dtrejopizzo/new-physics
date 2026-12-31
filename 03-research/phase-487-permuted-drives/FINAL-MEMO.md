# CLOSED · Unknown nonuniform gains and port permutations

## Record check

[486-1](../phase-486-common-gain-frontier/FINAL-MEMO.md) reopens for independent spatial offsets. [Search](bibliography/). Priority OPEN. The randomized time grid and variance bound are post-design. All randomness is internal to the calibration transducer. The theorem requires errors attached to routable lines.

## PDP1 · PROVED · Averaged dynamics including the variance penalty

Use the fixed [CGF4](../phase-486-common-gain-frontier/FINAL-MEMO.md) 80-stage preparation. Let n=80. Each of n classical lines supplies the nominal proportional drive times an arbitrary fixed multiplier g_i in [.99,1.01]. The array order and one-electron preparation stay fixed. In each slot assign the lines to ports by a uniformly random permutation. In normalized action time s the [CAB1](../phase-484-cascade-action/FINAL-MEMO.md) generator M has entries l_i l_j below the diagonal and l_i²/2 on the diagonal, with l_i=√80 g_{π(i)}/1.014. No downstream port errors are included.

Write μ and v for the population mean and variance of the g_i with divisor n. The off-diagonal product expectation before scaling is μ²−v/(n−1) by summing distinct pairs. The diagonal second moment is μ²+v. Hence, writing M₀ for the equal maximum-gain generator,

    E M = t M₀ + D I/2,
    t=(μ²−v/(n−1))/1.014²,    D=80nv/((n−1)1.014²).

The pair average gives (.99/1.014)²≤t≤1 and v≤.0001 by comparison to the center 1. In particular D<.008. Let S₀ be nominal survival at maximum gain. The averaged generator has survival exp(−Ds) S₀(ts). Its emitted density, defined by negative survival derivative, is

    exp(−Ds) [ t |f₀(ts)|² + D S₀(ts) ],

with f₀ the normalized maximum-gain amplitude. The second term matters even with zero mean gain error.

The common-scale release P=1−S₀(t) exceeds .940854t by the CGF4 norm certificate. More explicitly the [CGF4 check](../phase-486-common-gain-frontier/checks/gain.py) gives .9988²/B with B the exact squared norm. The averaged release lies between P and P+D. Relative to w=dF/ds from CGF1, the conditional common-scale density lies between .996 and 1.005 by the amplitude bounds. Since w≥.9999, the averaged conditional density relative to w is between

    .996(1−D)/(1+D/P) > .978,      1.005+D/(.9999 P) < 1.015.

This is a density in s. In physical time the corresponding reference density is the original squared capture waveform.

## PDP2 · PROVED · A finite clock and an interval-probability guarantee

Use a physical grid of spacing 10^−14 in unit-window time with an independent uniform offset modulo one spacing per calibration attempt, and fresh independent uniform permutations per slot. Extend the randomized grid across both endpoints, keeping the drive zero off its support. A unit window intersects at most 10^14+1 slots. The grid law is translation invariant. This keeps the distribution of unshifted latent tags common across unclipped shifted pulses after averaging over hidden routing. Fresh draws are independent, the pulse shift must precede the routing randomness, and the estimator ignores grid and permutation data.

Conditional on the grid, an action interval of length h within one slot acts on the surviving one-particle density matrix by exp(hL_M), where L_M(X)=−MX−XM*. These maps contract the trace norm by multiplication on both sides by contractions since M+M* is positive. The same holds for the averaged generator. Entrywise |M−E M| is at most .04/1.014² times M₀, so its operator norm is below 250 by the Frobenius norm bound ‖M₀‖_F≤6400. Thus ‖L_M−E L_M‖ on trace class is at most 500.

To compare a slot average to exp(h E L_M), expand the difference by integrating the derivative of exp((h−u)E L_M) exp(uL_M) over u. Substitute the same identity once for the right factor. The first-order integral vanishes on averaging. The remaining triangle of area h²/2 has two generator differences and three contractions, hence error ≤2·250²h². Independence across slots gives a product of mean maps. Telescope these errors through any prefix including a partial last slot. Since ds/dtime=|g|²/w≤18 for the reference waveform g, the sum of squared slot lengths is at most 18·10^−14 times the total action-time length one. Therefore every mean survival probability differs by less than 3·10^−8 from PDP1. The density matrix used here is unnormalized, so the trace is precisely the no-emission probability.

Release still exceeds 8/9. Dividing the emitted cumulative distribution by release changes the comparison by at most twice the survival error divided by .89, below 10^−7. Each conditional interval probability and its complement therefore differ from PDP1 by less than 2·10^−7. This controls interval counts without claiming pointwise density convergence. At .90 time-counter efficiency independent of the emission instant, the .8 tag supply condition holds.

## PDP3 · PROVED · Transfer through the selected scan

Apply [CTS3](../phase-482-causal-tag-supply/FINAL-MEMO.md) to the actual conditional tag law with each needed interval mass p in the reference waveform bounded below by .978p−2·10^−7 and above by 1.015p+2·10^−7. Use the lower rule also for exterior mass by complementation of the interval comparison with PDP1. The probability integral transform for the actual retained draws is valid because conditional on routing the emission law has a density. The range test, witness intervals, true-start windows and edge timing strips are exactly the events needed. The independent thermal monitoring branch is unchanged.

The [check](checks/ports.py) and [receipt](experiments/ports.txt) report release and outward millionths for unsafe selection, true-start rejection, timing miss and total failure at balanced efficiencies .90, .91 and .92. At .90 combined risk is below .099660 over the translated BCD3 family with 20400 calibration and 79600 monitoring attempts. This counts abstention. It assumes ideal routing, an empty calibration channel, exact initial preparation and the BCD timing and shape promises. The gain parameters need never be measured.

## OPEN · Resource boundary

The per-attempt summed action stays ≤6400, but discontinuous routing has no finite slew certificate. The sufficient slot count is extremely large and has no demonstrated hardware implementation. Permuting identical nominal signals upstream of fixed erroneous ports changes nothing, since each port still multiplies the same waveform by its own fixed factor. Thus this mechanism specifically requires movable gains. Can a single permutation per trial or a static preparation cover genuine port-fixed errors?
