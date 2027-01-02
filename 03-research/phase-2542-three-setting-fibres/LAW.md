# A stable inverse and a single-axis obstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2541](../phase-2541-relative-quadrature/LAW.md), [2537](../phase-2537-leakage-clock/LAW.md), [1154](../phase-1154-relative-disk-reference/FINAL-MEMO.md). This scalar argument does not require two independent quadratures per visit. Radii chosen by bound evaluation.

## TF2542A · CONDITIONAL · Model
Keep RQ2541 parity records and stationary TV radius ε per reader. Use consecutive first-species positions 0, θ, 2θ with shared unknown θ in [π/3,2π/3]. For either signed class the ideal means are M cos(φ+jθ), j=−1,0,1, where φ includes the middle translation, M=qR>0 and the role shift is twice the target angle modulo 2π. Step repeatability and orientation remain assumptions. No additional monitors. Both readers may share the same nuisance values.

## TF2542B · PROVED · Homogeneous inverse
Let C be the center mean, S the average of outer means and D half the left minus right difference. Then S=C cos θ and D=M sin φ sin θ. Define
    X(C,S)=sign(C) √(C²−min(S²,C²/4)), X(0,S)=0.
The ideal X+iD equals M sin θ exp(iφ), including C=0. Subtract role arguments and halve modulo π. This identifies both angles at zero leakage without knowing gains. If any C is nonzero then S/C also determines θ. If all vanish the inverse still recovers the angles. Two settings fail uniformly by RQ2541E even in a narrower step interval.

## TF2542C · PROVED · Stability and rate
In the unclipped sectors the absolute partial derivatives of X are bounded by 2/√3 and 1/√3. Elsewhere X=√3 C/2. Continuity and subdivision of line segments at the sector boundaries give global Lipschitz constant √3 in maximum norm. Thus errors ≤b in C,S,D move the complex point by at most 2b. For x in (0,π/2) and 2b < M sin θ sin x the angle error is below x by distance to the wedge boundaries. Both roles within x imply target error within x. Leakage alone costs b=2ε.

Use m center visits and m/2 per side per role on one reader. Each of C,S,D averages m independent bounded signs with possible fixed sign reversals, variance per visit ≤q+ε. At t=.866 M sin(x)/2−2ε positive, Bernstein and a union over both roles and three statistics cost at most
    12 exp(−m t²/[2(q+ε)+4t/3])
per class. No independence between classes is required. For fixed positive gains this gives fixed-confidence radius O(ε+m^(−1/2)) as both errors vanish.

## TF2542D · NUMERICAL · Resource account
Use m=24000, hence 96000 swapped bundles including both roles. With CC2536 gains and ε=1/25000 the simultaneous radii (.29,.15) radians have joint failure ≤.003868 including zero estimates. At population level the same estimator gives radii (.0035,.001). These are conservative guarantees for an oriented step up to π/6 away from quadrature.

## TF2542E · NO-GO · Stationary confusion survives every first-axis scan
Write M for the targeted signed amplitude and V for the other, whose hit probability is q'. Choose sin α=ε V/(q'M), α in (0,π/2), for sufficiently small positive ε<q'. In world s=±1 take targeted standard and signal phases sα and −sα, and other phases π/2 and 3π/2, before any translation. These are allowed independent class origins with target −sα modulo π and other coordinate π/2. On each other-class hit independently reroute with probability w=ε/q' to the targeted class multiplying its sign by −s. This stationary classical postprocessing is a valid channel with TV at most ε everywhere by coupling. Hit weights agree between worlds. At arbitrary first-axis translation t the targeted standard signed mean is
    M cos(t+sα) − s w V cos(t+π/2) = M cos α cos t.
The signal gives the same expression because both sine terms reverse. The remaining other signs are attenuated by 1−w identically. Hit weights and signed means determine the entire categorical law. Hence even adaptive first-axis schedules on both readers cannot resolve these worlds. For α<π/4, any radius below α incurs worst failure at least half. Interchanging classes proves separate floors exceeding .000699 and .000194 radians respectively at the stated tolerance.

There is also a sampling floor even for zero leakage. Compare target ±h with standard phases ∓h and signal phases ±h, fixing the other class. For each selected role the two sign laws on a target hit are obtained from ideal binary cosines by the same attenuation. Their affinity (sum of square roots of probability products) is at least cos h by the half-angle identity, absolute values and Cauchy under randomization. Including misses gives affinity ≥1−qh²/2. For L independent reader uses with adaptive choices, conditioning on each common history iteratively bounds transcript affinity below by (1−qh²/2)^L. Cauchy on sums and differences of square roots bounds TV by √(Lq) h. Choose h=1/(2√(Lq)) for large L. Disjoint success sets below h imply worst failure ≥1/4. Together with C this gives matching order for fixed confidence above 3/4, fixed gains, L proportional to m and the specified single-axis records. It does not exclude independent second-axis controls.

## TF2542F · NUMERICAL · Replay
[Script](checks/control.py) uses cubic sine lower bounds, a positive degree-80 exponential partial sum and α≥sin α. [Output](experiments/control.txt) reports risk rounded up and obstruction sizes rounded down. Priority open.
