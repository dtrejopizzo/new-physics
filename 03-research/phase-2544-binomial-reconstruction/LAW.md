# Direct counts and a consistent refinement
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2543](../phase-2543-two-axis-fibres/LAW.md), [2542](../phase-2542-three-setting-fibres/LAW.md). The finite report and the large-sample procedure have different guarantees.

## BR2544A · CONDITIONAL · Access
Keep TA2543A with both steps anywhere in [π/3,2π/3] for the direct report. Use one preselected reader, swapping roles at each cell. For each role allocate 97 binom(7,j) binom(2,k) visits at (j,k), 0≤j≤7, 0≤k≤2. Thus m=49664 observations per role, 99328 bundles including standards, no separate probe stream. Require the CC2536 gains, independent trials, shared stable steps and origins and LC2537 TV radius ε=1/25000. These are model inputs, not hardware certificates.

## BR2544B · PROVED · Weighted demodulation
For class s=±1 average 2Y times exp(−iπ(j+sk)/2), Y the signed hit or zero. Return half the argument of the signal average times the conjugate standard average modulo π. Count zero as failure. For nominal mean qR cos(φ+jθ+skψ), expansion gives expected score
    qR [exp(iφ) W(θ−π/2,s(ψ−π/2)) + exp(−iφ) W(−θ−π/2,−s(ψ+π/2))],
    W(a,b)=((1+exp(ia))/2)^7 ((1+exp(ib))/2)^2.
The first multiplier has modulus at least cos(π/12)^9 > .965^9 and identical phase across roles. The second has modulus at most sin(π/12)^9 < .259^9 by half angles. Leakage moves the expectation by at most 4ε. The first term alone gives the desired doubled role difference.

## BR2544C · PROVED · Simultaneous risk
For wedge half-angle x use
    d=qR [.965^9 (x−x³/6)−.259^9]−4ε.
This lower bounds mean distance from either bounding line about the desired first term for 0<x<π/2. For any unit projection the squared projection factors of the bare rotations sum to m/2 since j+k has balanced parity. Hence the summed variance is at most 2m(q+ε) and centered summands have modulus at most four. Bernstein and a union over roles and sides give 4 exp(−m d²/[4(q+ε)+8d/3]) for d>0. Subtraction and halving preserve x as target radius. Add both class bounds.

## BR2544D · PROVED · Constructive asymptotic alternative
For fixed separation δ as in TA2543A there is also a finite search with no global channel fit. Increase the common replication factor so m grows. For each permitted pair of candidate steps on a mesh of spacing at most m^(−1/2) including endpoints, form TA2543B's filters with these as first model. Leave the second model's unit phasors a,b symbolic. For each class apply to empirical cell means, obtaining standard U and signal V as Laurent polynomials in a,b. The second-model factors are
    (X−a^(−1))(X−a²)(X−a^(−2)), (Y−b^(−s)).
Thus there are at most 6 times 2 coefficients per polynomial. At each mesh point choose a unit z per class minimizing the sum of squared coefficient errors of V−zU. This is the phase of the sum of V coefficients times conjugate corresponding U coefficients, choosing one at zero. Retain a mesh point of least combined squared residual across classes, breaking ties lexicographically. Output the two half arguments.

For fixed confidence all empirical cell errors are O(m^(−1/2)) by bounded-sign concentration and fixed positive sampling fractions. At the true candidate steps with true z, population residuals vanish identically in a,b by the first-model roots alone. The nearest mesh pair changes each coefficient by O(m^(−1/2)) because each is a fixed finite polynomial in unit phasors and bounded means. Hence the selected residual coefficient norm is also O(m^(−1/2)). Replacing empirical means by population means retains this order uniformly. Evaluating at the true second-model phasors costs at most √12 by Cauchy. Now the second-model roots alone isolate the true line. TA2543B gives standard modulus ≥[2 sin(δ/2)]^9/40, so each selected unit phase differs from the true phase by Oδ(m^(−1/2)). This matches the sampling order with O(m) mesh points. This analytic algorithm has no asserted finite improvement over C and is not the implemented direct routine.

## BR2544E · NO-GO · Fixed weights do not ensure consistency
Even without leakage take θ=ψ=π/3, s=1. Both multipliers in B are nonzero. Choose standard phase φ so the second term relative to the first is positive imaginary, say i r with r>0. Shift the signal by π/2. Its relative term becomes −i r. The doubled estimated difference thus tends to π/2−2 arctan r rather than π/2 by convergence of the bounded sample means. The fixed direct estimator has a bias even inside the separated class. The double resonance obstruction from TA2543E also remains valid on the full square.

## BR2544F · NUMERICAL · Replay
[Code](checks/control.py) accepts integer tables via estimate(records) and returns unnormalized doubled-angle vectors or None. Keys are (role,j,k) with role standard or signal. Columns are positive and negative sum hits, positive and negative contrast hits, then misses. Synthetic quarter-turn and zero cases test orientation and failure handling. [Output](experiments/control.txt) certifies joint failure ≤.007687 for (.15,.08) radians via positive exponential partial sums of degree 80. No device data or priority claim.
