# CLOSED · Geometry of blind coincidence experiments
## Record check
[Screen](bibliography/). [1581 C](../phase-1581-orbital-visibility/FINAL-MEMO.md) supplies the real representation and passive coincidence. The convex reduction, sharp diameter and numerical box are post-design. Priority OPEN.

## OW1582A · PROVED · Double cone of response coefficients
Assume a known J-real detector plane P, an unknown fixed q in [l,h] within (0,1], unknown fixed offset and one binary output per trial. Take the first two real axes in the 12,34 block of 1581 so its density is I/8 plus

    I/8 + (x Z + y X)/4

and the other four axes carry I/8 only. Here Z=diag(1,−1), X exchanges axes, z=(x,y) lies in the unit disk, and the sign of the second real basis vector fixes the y convention. For any source rotation, restrict the pulled-back plane projector to this two-dimensional block to get A. Every 0≤A≤I is possible: diagonalize it and combine each eigenvector with its own orthogonal outside axis with amplitudes √λ,√(1−λ), completing the ordered frame in SO(6). By 1581 A these are passive SU(4) controls.

The ideal probability has the form

    p=c + q s/16 + (q z)·v/8,
    s=tr A−1,   v=(A₁₁−A₂₂,2A₁₂),   |s|+||v||≤1.

Indeed the variable projector coefficient is q/2 by 1581 C, and the constraint is the eigenvalue condition on A. Allow all c yielding valid probabilities for the given state. Each queried probability can additionally change by at most ε within [0,1], conditionally on history. This is an operational error class. It includes setting leakage and control errors only if their total effect meets that budget.

Thus at zero error every orbital query can be simulated by a random choice among poles s=±1 and equatorial unit directions v, discarding the random label. The weights are |s| at its signed pole, ||v|| at its direction and the rest equally between poles. Equality of Bernoulli laws suffices even inside an adaptive procedure. Equatorial controls require just a real line in the block at half the desired azimuth and one fixed outside axis.

## OW1582B · PROVED · Sharp blind modulus
Compare two models with differences a=Δq, b=Δ(qz). The largest absolute probability difference is

    |Δc| + max(|a|/16, ||b||/8).

This follows by central symmetry and A. A common contaminated record exists exactly when this expression is at most 2ε: choose pointwise midpoints, or query a separating extreme. For m≥2 evenly spaced unoriented equatorial axes, both signs and both poles, replace ||b|| by max_j |v_j·b|. Over all directions the smallest ratio of this maximum to ||b|| is κ=cos(π/(2m)), attained midway in a gap. No other m axes improve κ since some gap on the circle modulo π has length at least π/m. Use κ=1 for all controls.

Set B=16ε/κ and D=min(h−l,32ε). The largest hidden disk distance over admissible models is exactly

    (B+D)/(l+D)    if B≤l,
    min(2,B/l)     otherwise.

Indeed order gains u≤u+d. Then ||uz−(u+d)z'||≤B, so ||z−z'||≤(B+d)/(u+d) by adding d z. Maximizing over u≥l and 0≤d≤D gives the formula. Attain it with u=l, d=D in the first case and zero in the second, z a unit worst-gap direction and z'=(l−min(B,2l))z/(l+d). Choose common c=1/4. These centered laws are realized by the effects (c−3q/16)I+qP/2 since the constant contribution of the projector is 3q/16. These are positive contractions throughout the box. This sharpness concerns the response class, not the narrower set of pure passive dilations. Midpoint contamination makes all adaptive records identical, so worst squared risk is at least one quarter the squared diameter for any trial count.

## OW1582C · PROVED · Six settings at finite budget
Use l=.8, h=1, ε=.001. Measure each pole 25000 times and each signed horizontal and vertical equatorial direction 12500 times, counting all zeros. Estimate q by eight times the pole frequency difference and each component of qz by four times the corresponding signed frequency difference. Clip the gain to [l,h], divide and project onto the unit disk. Using conditional means, the scalar drift error is bounded by 16ε and the vector drift norm by 8√2 ε. Centered Bernoulli increments are orthogonal martingale differences of variance at most 1/4, so scalar and vector errors each have centered second moment at most .00128. This holds even with adaptive errors on the fixed schedule. Projection and the L² triangle inequality give

    risk ≤ [(2√.00128+(16+8√2)ε)/l]² < .0154.

With perfectly private controls the same bound at ε=0 is .008. At ε=.001 the all-control hidden distance is .048/.832, versus (.032+.016√2)/.832 for six settings. Thus a positive floor persists even when finite noise disappears.

The filled-window example of 1581 C has known plane if the two rails are aligned. With common independent detection efficiency η≥.95 the coincidence factor is at least .95⁴>.8 including taper and thinning. The offset is constant because source one-body density is unchanged. The six frames may be preset in six blocks under the fixed-channel premise. To bound setup, any SU(4) lift has a traceless Hermitian logarithm of norm ≤5π by adjusting one principal phase by at most 4π. Drive each relative change over duration T with generator (1−cos(2πt/T))H/T, choosing H so the target is exp(−iH). Peak and slew are ≤10π/T and 10π²/T² in angular units. Six preparations including initial setup cost at most 6T on a stored source before emission. This assumes coherent storage and a mode sorter. It does not establish their fidelity, realistic ε, or a gain against matched signal-plane controls.

## OW1582D · NUMERICAL · Arithmetic controls
[Checks](checks/local.py) enclose the two diameters and risk by rational arithmetic and verify the frame geometry on a rational grid. [Output](experiments/local.txt). Next resolve whether unknown detector orientation can be calibrated at comparable cost or creates a different obstruction. All gates OPEN.
