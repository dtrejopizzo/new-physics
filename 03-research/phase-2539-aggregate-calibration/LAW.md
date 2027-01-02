# An abstaining phase estimator
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2538](../phase-2538-translation-price/LAW.md), [2537](../phase-2537-leakage-clock/LAW.md), [2536](../phase-2536-clock-crossover/LAW.md). The first parity radii .12,.07 gave an upper bound of 75562 ppm, above target. Radii below were widened before observations.

## AC2539A · CONDITIONAL · Monitor
Use one preselected reader in the CC2536 5/4 schedules with the LC2537 slope 48 and TV radius ε=1/25000. Each role covers each grid node equally. Let the actual programmed translation x_j=(1,48)2πj/257 be displaced by δ+u_j, common to both roles. The unknown constant δ includes monitor origin. At each visit send 40 independent balanced probes per axis through the TP2538 paths with inverse command and destructive output instead of quadrature. The amplitude difference (1−exp(iu))/2 gives dark probability sin²(u/2). Require matched residuals, lossless probes, stable offsets, no disturbance and independent trials. No timing or local Fisher conclusion transfers automatically.

## AC2539B · PROVED · Pooled test
For n bundles the expected total M over both axes equals 40n/4 times the grid average of the sum of squared chords |exp(iu)−1|². Report only at count ≤10. For M≥30 the chance of reporting is at most exp(−20/3). Indeed the negative exponential moment at t≥0 is at most exp(M(−t+t²/2)) by independence and exp(−t)≤1−t+t²/2. Apply Markov with t=2/3. For M≤3 rejection has probability ≤3¹¹/11! <.005 by bounding the expected number of eleven-success subsets. No per-node tolerance follows.

## AC2539C · PROVED · Reconstruction
For M<30 score each class by 2Y exp(−ih·x_j), Y its signed hit or zero. Use species h=(1,1),(1,−1) for parity and (1,1),(2,0) for Walsh. With hit q and visibility R from CC2536, the ideal mean averaged over a role is qR exp(iφ), absorbing h·δ into the phase. The conjugate harmonic sums to zero since twice each grid frequency is nonzero modulo 257. Telescoping the phase product bounds its change by the sum of component chords weighted by |h_i|. Cauchy–Schwarz and TV therefore bound score bias by
    B=2qR ||h||₂ √(120/(40n))+4ε.
Each real projection has summed variance ≤2m(q+ε) for m=n/2 samples since hit probability is ≤q+ε and squared cosines average to half. A wedge of half-angle x around the ideal mean has two supporting lines through zero. Distance to each after bias is at least d=qR sin x−B. For d>0 Bernstein with centered bound 4 gives exit or zero probability ≤2 exp(−m d²/(4(q+ε)+8d/3)). Subtract role arguments and halve modulo π. The two differences before halving target (2μ,2ν) or (2μ,2μ+2ν). Thus parity radii equal the wedge angles and Walsh uses their first and their sum. Union over roles and classes and add the monitor bound. This controls reporting AND error, not error conditional on acceptance.

## AC2539D · NUMERICAL · Budgets
Parity n=78128, 6250240 auxiliary electrons, radii (.14,.09) radians, joint false report ≤6966 ppm. Walsh n=97660, 7812800 auxiliaries, wedges (.23,.32), radii (.23,.55), ≤6333 ppm. These are separate protocols. No optimal ordering or total 100000-electron budget is certified.

## AC2539E · NO-GO · Unmatched control
If the actual command is canceled at every node while probes see zero residual, all monitors pass. Choose zero offsets and exact nominal readout. Opposite signal phases (μ,ν)=(±π/4,0) have identical cosine laws including the unused Walsh class, with identical standards. Their μ balls are disjoint for either design. Always reporting then incurs at least half error on one alternative. The probe transfer assumption is essential here.

## AC2539F · NUMERICAL · Replay
[Script](checks/control.py) rounds roots upward by integer square root, uses sin x≥x−x³/6 and inverts a positive degree-80 exponential partial sum. [Output](experiments/control.txt) rounds risk upward to ppm. Priority open.
