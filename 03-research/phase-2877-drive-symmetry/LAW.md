# When a terminal basis change costs no extra drive
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2876-7](../phase-2876-coincidence/LAW.md), [drive](../phase-2815-drive-table/LAW.md), [pole](../phase-2816-actuator-frontier/LAW.md), [clock](../phase-2823-command-clock/LAW.md), [weak capture](../phase-2875-short-sea/LAW.md).

## DS2877A · CONDITIONAL · Scope
Use DT2815A with any prescribed scalar port envelope B=b(t)e₃, two vacuum dark slots, fixed terminal analyzer R in U(2), uniform loss and four real programmable quadratures. Use the AF2816A common scalar pole and Euclidean budgets or the CK2823A shared clock with arbitrary vector levels. Optimize over commands, without fixing a particular waveform table. Compare sharp sea and empty local mixture information as in SS2875A at known plant parameters. Impose the same unit aperture or SS2875E exterior bound. No thermal, unknown calibration or fixed reference decoder claim.

## DS2877B · PROVED · Covariance
For any desired output rotation V set U=R*VR and W=diag(U,1). Then W B=B and W J(d) W*=J(Ud). By uniqueness the forward propagator for Ud equals W times the old propagator times W*. Thus the terminal field kernel R [I₂,0] Φ(final,t) B(t) becomes V times itself, including guard contributions. Vacuum initial registers are invariant. The transformation preserves KK* bounds, exterior norm and captured mean. This implements V before the unchanged analyzer through an alternative command, with no extra terminal time.

## DS2877C · PROVED · Prices
Apply U to the complex two-component command. The common pole commutes with U, with zero or correspondingly rotated free initial data. Realification is orthogonal so vector peak, derivative norm, integrated power, whole-vector Fourier energy in every band and simultaneous zero intervals are preserved. A shared hold sequence has exactly the same vector jump times by injectivity. Euclidean tracking error against the correspondingly rotated target is identical. Thus even simultaneous caps on these resources preserve the orbit. Separate component rails do not have this command symmetry. A real pair (1,1) at unit rails maps to (√2,0) by a Hadamard rotation. This alone does not exclude another command producing the desired rows.

## DS2877D · NO-GO · Optimized counts
For each sea command, its fixed count Fisher score is bounded by its SLD score, then by the empty SLD score for those rows by SS2875F. FC2876F gives a rotation realizing the latter by counts. B–C implement it at unchanged cost. Taking suprema excludes a positive optimized midpoint advantage for every budget in C. The rotation can depend on the known plant. This pointwise comparison cannot interchange a worst-case nuisance infimum with command selection.

## DS2877E · PROVED · Approximate closure
Suppose instead that every feasible sea command admits a feasible empty approximation to its rotated rows with operator error ≤ε on span(f±). Put m=√.2. For either endpoint both output vectors have norm ≤m by 2s≤.2. Empty count probabilities are squared component moduli plus the unused mass at vacuum. Their l¹ distance is at most 4mε by Cauchy on the componentwise difference of squares and doubling for vacuum.

For two endpoint laws p,q the midpoint Fisher score equals the maximum over cell scores |l|≤1 of

    Σ p(l−l²/2) + q(−l−l²/2).

Optimize separately at (p−q)/(p+q), choosing zero on null cells. Each coefficient has range length two, hence subtracting its midrange bounds the change by the sum of both l¹ distances. The optimized sea advantage is therefore at most 8mε, also valid at singular cells.

## DS2877F · PROVED · Digital budget
For shared holds on [0,1] with vector peak and no command slew constraint, use equal Cartesian step Δ and rails covering the peak. Truncate each rotated real coordinate toward zero. Peak cannot increase, jumps cannot proliferate and vector error is ≤2Δ. At unit gain the zero-initial common pole integrates this error in L¹ to at most 2Δ including its whole tail by the unit mass impulse response. Assume the aperture is enforced by the port and the weak capture cap holds for every feasible command.

For any normalized input f the driven state z starting at zero satisfies

    (‖z‖²)' = |f|² − |f−B*z|²

by the skew internal generator. Thus ‖z‖≤1. The difference equation is forced by the generator difference times z whose norm is at most the drive error since J(v)*J(v)=diag(vv*,v*v). The homogeneous propagation contracts by the same energy identity. Integration and terminal attenuation give ε≤2√.8 Δ. Consequently even a lattice breaking exact symmetry permits at most 6.4Δ absolute optimized midpoint gain. This does not assert a positive sign.

## DS2877G · OPEN · Plant uncertainty
Does a common rotation suffice for a calibrated family with uncertain pole or anisotropic response? Bound the cost of selecting the empty basis from finite pilots, keeping both experiments on the same shot budget.
