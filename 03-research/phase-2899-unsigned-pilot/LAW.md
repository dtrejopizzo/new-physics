# Calibration by unsigned pilot events
## Record check
[Design](DESIGN.md), [screen](bibliography/), [private port projection](../phase-2898-port-randomization/LAW.md), [nulls](../phase-2767-weighted-nulls/LAW.md), [interacting source](../phase-2633-repulsive-witness/LAW.md). Reopen 2898-7 with an absolute product instead of signed gain calibration. No priority assertion.

## UP2899A · CONDITIONAL · Matched interface
Use PR2898A and its randomized two-slot block. In each block choose the signal slot by a fresh fair coin after fixing both potential detector kernels and their shared hidden variables. A pilot loads one known electron in the first output rail at each station before exchanges. For both slot types use independent private exchanges. Require the same conditional readout law given physical occupation bits irrespective of role and no within-block carryover. The pre-readout signal may vary arbitrarily across slots under either WN2767 null, conditional setting floor .24 on signals. No constant signal mean is required. Pilots need no analyzer settings. Score every attempt.

## UP2899B · NO-GO · Signed pilot averaging
A fair shared sign can reverse one station's readout and the ideal deterministic local strategy simultaneously. With uniform settings and lossless readout the signed pilot mean is zero and signal score remains .5. Conditional on that sign the kernel is fixed, so matching alone cannot justify multiplying the local ceiling by the absolute pooled signed gain.

## UP2899C · PROVED · Absolute domination
For each potential slot let A be its expected absolute pilot product. With e=(1,0), port exchange S and returned product Z,

    A = Σ_{i,j} E[|Z| given S^i e,S^j e]/4 ≥ |γ|.

This is the triangle inequality for PR2898B. Hence the conditional mean signal score is at most BA with B=.52 under either null. This remains true when the sign correlates with source quality. The coefficient cannot be decreased uniformly: use the least-probable-pair local strategy at minimum setting mass .24 with lossless readout. Independent thinning also attains the same ratio when both efficiencies are positive.

## UP2899D · PROVED · Randomized contrast
Write W=H_signal−B|Z_pilot|. Averaging over slot order gives conditional expectation at most zero because each slot contributes half its potential signal mean minus half B times its potential absolute pilot mean. The interval is [−1−B,1]. For n blocks the upper tail at t>0 is bounded by exp(−2nt²/(2+B)²), by the tilted variance argument in PR2898E rescaled to this interval. The same lower-tail formula uses gap m−t when conditional means are at least m>t. Reject the union of nulls with one threshold. There is no division by a random count or removal of null events.

## UP2899E · CONDITIONAL · Interacting alternative
Use the π interaction of RW2633, fair settings, known aligned phases without dither, perfect upstream delivery and independent .8 final thinning on both roles. Count that loss only once. The pre-loss score is λ/√2 from the two graph stabilizers and the unpolarized component, λ=p²+(1−p)². The pilot magnitude and signed gain both equal .64. Thus m=.64(λ/√2−.52). At λ=1 this gives positive contrast even though the uncorrected score is below .5. Unknown alignment, extra loss before the pilot port and imperfect pilot preparation need separate bounds.

## UP2899F · NUMERICAL · Finite test
For n=10000 blocks and t=.06, [integer and fraction checks](checks/control.py) use a lower square-root approximation and positive exponential partial sums. False alarm under either null and miss at λ=1 are each below 1/50000. At p=.01 the miss bound is below 1/3000. [Replay](experiments/control.txt) also enumerates all 81 deterministic ternary tables on the four pilot inputs. The 20000 attempts include 10000 pilots. These are conditional operating predictions, not observed frequencies.

## UP2899G · OPEN · Boundaries
If the detector knows the role independently of the ports, it can return zero on pilots and operate normally on signals. Even a local strategy then exceeds threshold in expectation. This tests trusted readout structure, not unrestricted nonlocality. Next include probabilistic upstream preparation, rejected attempts and unknown standard acceptance in continuous reconstruction.
