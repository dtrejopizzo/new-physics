# What control during the wait can preserve

## Record check

[Design](DESIGN.md), [HR–HU](INTERNAL-PHASE.md), [HC](DUAL-FLAGS.md), [HF–HI](SWITCHED-COUNTS.md), [HL](LATENCY.md), [193](../phase-193-smooth-rail-echo/FINAL-MEMO.md), [1306](../phase-1306-randomized-swap-echo/FINAL-MEMO.md), [1506](../phase-1506-reference-echo/FINAL-MEMO.md), [screen](bibliography/). We adapt the existing smooth echo and private sign ideas to the three partners. The static measurement bound, control tolerances and timing witness were developed after design. Priority OPEN.

## AP1827HV · PROVED · Sharp trace before the flag bits are available

Use HC with two balanced local flags, three retained partner modes, η=.8 and the disk center. Fix the partner projection and apply any partner POVM independently of the flag outcomes, retaining its full record and then revealing both flags. The classical Fisher trace per pair is at most **44/45**. For the equal shared weights of HF the sharp bound is **14/15**. In particular passive storage in any fixed basis followed by complete occupation pinching cannot preserve HF's trace of 30002/28125. The conclusion concerns operations confined to the partners before the bits become available.

### Proof

Use HC's coordinates s,c,r, shared weight a at site one and 1−a at site two. Refine the measurement by total charge and rank-one effects, possible since the state is charge diagonal. Use units of 1/25 for both masses and slopes until the final step. Suppress the flag multipliers, whose mean is zero and second moment 2/3. At zero the null law is independent of the flags, so mixed-site terms cancel after flag averaging. For each site bound its two squared components by the squared norm in all three Bloch directions.

In each three-dimensional sector label coordinates by the single occupied orbital or the missing orbital of a pair. Let p_i denote diagonal masses and X_i the vector of longitudinal slopes for both sites. In singles,

    p = (6, 2+4a, 6−4a),
    X_s=(4+2a,6−2a), X_c=(−p_c,4a), X_r=(4(1−a),−p_r).

In pairs,

    p = (4, 4a, 4(1−a)),
    X_s=(−4,−4), X_c=(4a,−4a), X_r=(−4(1−a),4(1−a)).

The only transverse couplings are s,c for site one and s,r for site two, of moduli H√a and H√(1−a) with H=6 for singles and 4 for pairs. These follow by contracting the exterior columns of HC. Each real and imaginary slope pair reads the two quadratures of one matrix element.

For a unit measurement vector with squared entries w_i, the scaled squared slope numerator is bounded by

    ||Σ w_i X_i||² + 4H² w_s (a w_c+(1−a) w_r).

Divide by Σ w_i p_i. The result is at most Σ w_i ||X_i||²/p_i. Indeed multiplication by the denominator gives the weighted variance identity with edge coefficients p_i p_j ||X_i/p_i−X_j/p_j||². The c,r term is nonnegative. On s,c subtract 4H²a. In pairs the difference is zero. In singles the difference multiplied by p_s p_c is

    (1−a)² (544+1024a+128a²) ≥ 0.

Exchange the sites for s,r. At zero mass delete the coordinate, which has zero slope row. Sum the effects using completeness. This proves occupation counting is optimal when the disk on each site includes the longitudinal direction. The vacuum term is unchanged.

Thus with L from HC in physical units the trace is at most (2/3)[L(a)+L(1−a)]. L is strictly convex by its squared affine terms and the convexity of quadratic over positive affine. The endpoint maximum is 44/45, and the midpoint gives 14/15. Both use ordinary occupation counting, which is insensitive to dephasing in that basis. [Exact check](checks/storage_echo.py).

## AP1827HW · PROVED · Irreversible pinching during blind control

Suppose complete occupation pinchings of the three partners arrive at independent Poisson times of rate γ during a fixed wait Δ. Allow any passive time-dependent control there, with no access to the flag bits during the wait and no extra quantum storage. Grant arbitrary pair-local decoding afterward. Conditional on at least one event, reveal its first time and the full occupation string then. Up to that event the readout is of HV type. All later statistics, even conditioned on flags, can be simulated from the string and the flags. On a no-event trajectory HC bounds the trace by 1802/1125. Event times are independent of the disk. Therefore

    trace ≤ 44/45 + exp(−γΔ)(1802/1125−44/45).

Any uniform additional vacuum attenuation may be moved to the end since it commutes with passive rotations and phase twirling. Matching the HF zero-delay count trace requires no-event probability at least 139/975. This is necessary only. At equal shared weights the constant 44/45 can itself be reduced to 14/15. The result is a center comparison, not a risk converse over the full disk.

## AP1827HX · CONDITIONAL · A bounded-control echo with full-disk risk

Instead suppose the waiting noise is a classical diagonal angular detuning D(t) on the three partners, trace-centered with operator norm at most A and Lipschitz constant B. Allow independent trajectories per trial, independent of random controls and inputs. Uniform vacuum loss including all storage and the switch gives additional survival in [.989,.991]. Use η in [.7999,.8001]. Assume no irreversible pinching in this comparison. During the final switch the same norm bound A applies. We assume programmable phase signs of the real rotation generators, all-to-all partner coupling, trusted flag detection and synchronized pulses. The pulses below require no information about the detuning trajectory.

### Waiting evolution

Use R positive integer cycles of length ℓ=Δ/R. Write P for cyclic permutation of the three rails. Its real skew logarithm G has norm 2π/3 (rotation about the equal-amplitude axis). In each cycle use three successive pulses with generator G times 2 sin²(πt/w)/w on each local interval of length w=ℓ/6. Follow by their negative time reverse. The ideal transformation returns to identity. Generator speed and slew are at most 4π/(3w) and 4π²/(3w²). The last pulse joins the switch at zero control.

Freeze the detuning at each cycle midpoint. The three partial forward trajectories at matching times differ by powers of P, commuting with the partial pulse. Summing the toggled frozen diagonal over those powers gives zero by trace centering. Time reversal gives zero ordered second Dyson integral, since the reverse order integral equals it and their sum is the square of the zero first integral. Iterating the unitary integral equation bounds the remainder by (Aℓ)³/6. Duhamel comparison to the true trajectory costs at most Bℓ²/4. Telescoping gives waiting propagator V with

    ||V−I|| ≤ e = (AΔ)³/(6R²)+BΔ²/(4R).

This is the three-rail version of SRE1. To improve observable errors, privately conjugate the entire waiting control by a random diagonal matrix Z of independent fair signs. This requires changing coupling signs only. Since D commutes with Z, the actual evolution becomes ZVZ and the mean waiting error is diagonal. Its real part has norm ≤e²/2 by 2I−V−V*=(V−I)*(V−I). The signs are not used by the estimator.

### Switching and risk

Use HL's real rotations after the flags arrive, in a slot of length d. Relative to the ideal switch its error W satisfies ||W−I||≤Ad. The first interaction term is purely imaginary since the ideal trajectory is real and D is real. The real part of W−I thus has norm at most (Ad)²/2 by the second integral remainder. These statements also hold on pairs: after scalar removal every one-body trajectory has determinant one and the two-particle exterior representation is its complex conjugate in the real signed hole basis. Vacuum is unchanged. Conditional on the trajectory and flags, W does not depend on Z.

Put δ=e+Ad. In the ideal output frame the total error unitary has distance ≤δ from identity and its sign-averaged error has entrywise real part of operator norm at most δ²/2, by multiplying the two corrections and bounding the cross term by eAd. Real orthogonal changes of frame preserve this bound. For each real input sector and real measurement effects, the linear change in outcome probabilities has sum of absolute values ≤δ² by the trace norm inequality. The quadratic term is positive with trace ≤δ². Thus the classical probability vectors differ in one-norm by at most 2δ², without assuming a spectral floor. The HF real convention is essential here.

Use the nominal HN score table at S=.99 and L=1. The [certificate](checks/storage_echo.py) bounds the ideal scaled risk by 3.81, bias norm by .0015, and report norm by 4. For n=50000 pairs assume δ≤.009. Each report mean changes by at most b=8δ² and its second moment by at most 32δ². Bounding the variance change by 32δ²+2(1+.0015)b and the scaled squared bias increase by n(.003b+b²) gives

    n risk < 3.95 < 10125/2546.

Projection onto the disk can only help. The estimate applies to independent nonidentical bounded trajectories by summing variances and averaging the biases. It preserves the HI separation against the specified independent pair-local class. It does not grant immunity to Markov dephasing or arbitrary drift in the receiver optics.

### Feasibility conditions, not device parameters

As a dimensionless witness take AΔ=1, BΔ²≤1/20, R=6, d=Δ/500, peak speed ΩΔ=1200 and slew budget S_control Δ²=2000000. Then δ≤1/216+1/480+1/500<.009. The waiting pulses fit both budgets. The switch trapezoid area exceeds π/2, sufficient for both HL settings after scaling. The attenuation condition additionally requires the occupation lifetime to support the full schedule. The [replay](experiments/storage_echo.txt) uses 22/7 for π bounds. No experimental rate or continuum pulse fidelity is inferred.

OPEN. Quantify the mixed case where irreversible phase events occur on top of the unknown coherent detuning. Determine whether changing the order of flag access lowers the required control bandwidth without adding unpriced memory.
