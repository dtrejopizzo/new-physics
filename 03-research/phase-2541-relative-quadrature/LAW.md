# Two settings with unknown origin
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2540](../phase-2540-pooled-information/LAW.md), [2537](../phase-2537-leakage-clock/LAW.md), [2536](../phase-2536-clock-crossover/LAW.md). Target reconstruction only. The clock comparison uses a different experiment.

## RQ2541A · CONDITIONAL · Access
Use the two parity signed hits of CC2536 with the LC2537 total variation tolerance ε=1/25000, including misses. Assume nominal gains as specified there. Keep one physical reader's records in 97660 swapped bundles. Each role and setting gets m=24415 independent trials. Pay for standards as before. The baseline is arbitrary and stationary across roles. Change only the first species by π/2+e with |e|≤a=.02 radians, fixed and shared. Both harmonics (1,1),(1,−1) acquire that same step. This differential control specification requires independent physical justification. No node scan, auxiliary monitor or data-dependent acceptance is used.

## RQ2541B · PROVED · Elimination
For signed hit Y (zero elsewhere) take Z=mean(Y baseline)−i mean(Y stepped) separately by role and class. At zero leakage and exact step its expectation is qR exp(iφ) by cosine addition. Relative to the standard the signal phases differ by 2μ and 2ν. Subtract arguments and halve modulo π, declaring a zero score a failure. Each mean has leakage bias at most 2ε by total variation. Only the imaginary component incurs step bias at most qRa. The vector bias is therefore below qRa+3ε. Absolute node accuracy is irrelevant under the shared-offset assumption.

## RQ2541C · PROVED · Uniform coverage
For wedge half-angle x in (0,π/2), each supporting line has mean distance at least d=qR(sin x−a)−3ε. In the unnormalized projection of mZ the centered increments are bounded by two and the variance sum by m(q+ε) since the two projection weights have squared sum one and each hit probability is at most q+ε. Bernstein and a union over two sides and two roles cost at most
    4 exp(−m d²/[2(q+ε)+4d/3])
per class when d>0. Each pair of successful wedges bounds the corresponding half-difference error by x. Summing over classes needs no independence between signs.

## RQ2541D · NUMERICAL · Joint guarantee
For x=.14 and .09 respectively, the probability of either circular error exceeding its tolerance or an undefined report is at most .001346. This is a uniform model bound. The auxiliary saving relative to AC2539 changes the control assumptions. It gives no Fisher ranking, hardware validation or total electron count from the bundle count.

## RQ2541E · NO-GO · Exact nuisance floor
Set leakage to zero. In both classes on both readers let the standard baseline be −π/2. In world s=±1 take the signal baseline s a and step π/2−s a. Then μ=ν=π/4+s a/2. Standard cosines are 0 and cos a, signal cosines cos a and 0, independent of s. Class weights and miss probabilities coincide. All joint records thus agree even with adaptive choice among these settings and roles for arbitrarily many trials. For either coordinate the two target points are distance a apart modulo π. At any radius strictly below a/2=.01, the success sets are disjoint so worst-case failure is at least half, counting abstention as failure. Triangle inequality gives minimax expected circular loss at least a/2 per coordinate. This applies to these coarse records only. Without orientation even exact step magnitude admits reflection of all phases and the step, preserving every cosine.

## RQ2541F · NUMERICAL · Replay
[Script](checks/control.py) uses CC2536 gains, the cubic sine lower bound and the reciprocal of a positive degree-80 exponential partial sum. [Output](experiments/control.txt) rounds joint risk up. Priority open.
