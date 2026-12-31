# CLOSED · Sharp energy of a Bloch displacement at fixed integrated drive
## Record check
[Screen](bibliography/). DERIVED. Reopen [1542 C,D](../phase-1542-endpoint-gap/FINAL-MEMO.md). The higher branches, metric example and cap checks are post-design. Results concern the ideal drift-free pair, not a claim of priority or a general theory of measurement.

## SG1543A · PROVED · Complete geometric law
On [0,1] let q'=wq, q(0)=1 in unit quaternions, with imaginary quaternion w in real L². Write M=|∫w|, E=∫|w|² and V=E−M². Require a given unit Bloch direction to move by at least 2a, 0<a≤π/2. Simultaneous rotation of the control axes conjugates the final rotation without changing M or E. Thus for minimizing with only the norm M prescribed the exact feasibility condition on the conjugacy class is

    dist(arccos Re q(1), πZ) ≥ a.

Indeed quaternion angle r induces maximum spherical displacement 2 min(r,π−r), attained perpendicular to its axis. The same analysis applies to a pulled-back projector by reversing the rotation. Put d=dist(M,πZ). The minimum variance is

    0                             if d≥a,
    (a−M)(2π+a+M)                 if M<a,
    a²−d²                         if d<a and M≥a.

The minimum energy is M² plus this value. A constant drive attains the first branch. In either other branch every minimizer has the form

    w(s)=c+Ad_{exp(sc)} v,    q(s)=exp(sc) exp(sv),

where |c| is a positive integer multiple of π. The adjoint action is quaternion conjugation. The perpendicular component of v rotates through an integer number of turns. The following proof includes existence and singular cases.

## SG1543B · PROVED · Classification and sharpness
Choose a unit imaginary e and a nonzero signed integer n. Set c=nπe, v=(M−nπ)e+u with u perpendicular to e. Then the displayed path has mean Me, variance |u|² and final quaternion (−1)^n exp(v). For M<a take n=−1 and |v|=π+a. In the last branch take n the nearest positive integer to M/π and |v|=a. These choices give exactly the stated variance, and the axis may be oriented for displacement 2a.

A minimizing sequence has bounded L² controls. Pass to weak convergence and uniform convergence of the quaternions by the uniform half-Hölder bound from integrating the speed. The integral equation passes to the limit by uniform convergence of q and weak convergence of w, with the norm of the mean and terminal condition preserved. Weak lower semicontinuity gives a minimizer.

Work in either positive-variance branch. Fix its exact quaternion endpoint and vary the path by left multiplication with exp(tη(s)) for smooth imaginary η vanishing at both ends. Then δw=η'+[η,w], with bracket twice the cross product. At M>0 constrain half the squared mean, at M=0 constrain all three mean components. These constraint derivatives are onto. Otherwise some nonzero constant vector (parallel to the mean in the first case) annihilates every mean variation. Testing compactly supported η forces w parallel to that vector almost everywhere. Such commuting controls end at exp(∫w), impossible since d<a. This rules out abnormal multipliers.

Stationarity of half the energy therefore gives a constant c, parallel to the mean when M>0, with ∫(w−c)·δw=0. Explicitly, choose finitely many endpoint-fixed variations spanning the constraint derivatives and apply the finite-dimensional implicit function theorem to correct any additional variation. The energy derivative must vanish on the kernel, hence factors through these derivatives. Integration by parts gives w'=[c,w] distributionally. Thus w is smooth and has the form in A (differentiate after conjugating by exp(−sc)). Neither c nor the rotating part can vanish. Its transverse average must vanish, including when M=0, forcing |c| to be a nonzero integer multiple of π by integration of exp(2i|c|s).

Choose e along the mean or along c at zero mean. With signed n as above let R=|M−nπ|. Then |v|²=R²+V. Since R lies within d<a of some jπ, feasibility forces |v|≥jπ+a. When M<a, R≤|n|π+M and j=|n|, so V≥(a−M)(2|n|π+a+M). Otherwise R≤jπ+d gives V≥(a−d)(2jπ+a+d)≥a²−d². This proves the matching lower bounds.

## SG1543C · PROVED · Sharp clock-invariant comparison
For all feasible paths

    E−a² ≥ [π/(π+a)] V.

When M≥a the left side is at least V. When M<a the ratio is minimized at the smallest V from A and equals 2π/(2π+a+M) there. Taking M up to a proves sharpness. Equality for nonzero V is impossible. For M=0 the required minimum energy is a²+2πa, finite although every commuting zero-mean drive fails.

For any normalized positive clock density p on the physical unit interval, let s=∫₀ᵗ p and U(t)=p(t)w(s). The mean is unchanged and E=∫|U|²/p. Use this whenever the latter is finite, with p positive almost everywhere. In the notation of 1542, p=f/a and the sharp inequality reads J−a≥π V_old/(π+a), replacing the earlier 1/3. Extra caps only restrict the path class. In particular for ANY bandwidth where a feasible clipped profile f of area a with positive multiplier λ exists as in 1542 B, it suffices for fixed-axis optimality that

    L_b(U) ≥ −λ π V_old/(π+a)

for all admissible drives. This follows by substitution in 1542 D. This criterion does not assume any kernel sign. Its verification for arbitrary sinc cutoffs remains open.

## SG1543D · PROVED · A metric where noncommuting control strictly wins
Consider the positive quadratic price E−κV for 0≤κ<1. It weights the constant time component by one and the orthogonal complement by 1−κ in the chosen clock. This deliberately tests sharpness independently of the hard Fourier tail. For M≥a cost is at least a². For M<a the minimum at fixed M is

    κM²−2π(1−κ)M+(1−κ)(a²+2πa).

Thus constant-axis cost a² is globally optimal exactly for κ≤π/(π+a). Above it the minimizing M is π(1−κ)/κ and the one-turn control in B strictly wins. A commuting time-dependent control always requires M≥a. This is a change of optimal control for a specified quadratic price, without a change of quantum mechanics.

For a=π/3, κ=4/5 the exact price falls from π²/9 to 19π²/180, a 5 percent reduction. The trajectory can obey finite idle-endpoint caps: take p=2 sin²(πt), interpreting the price with this clock. Then M=π/4, V=31π²/144 and E=5π²/18. The drive norm is ≤2√E<4, and |U'|≤2π√E+8π√V<50 by |w'|=2π√V and π<22/7. Both comparison pulses satisfy these caps. The example uses no claim of hardware implementation.

## SG1543E · NUMERICAL · Checks
[Output](experiments/local.txt) checks 876 forbidden parameter pairs against signed windings up to ten and the metric example using exact fractions in π units. The general proof above does not rely on sampling.

## Decision
For the physical band price, test the rotating equality family after clock shaping against the true scalar optimum, including endpoint ramps. The uniform geometric constant alone cannot decide an anisotropic temporal spectrum. All four audit gates and independent priority remain OPEN.
