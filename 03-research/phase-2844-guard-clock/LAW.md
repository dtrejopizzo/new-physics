# Smooth isolation with a coherent error budget
## Record check
[Screen](bibliography/), [guarded competitors and terminal circuit](../phase-2843-guarded-comparison/LAW.md), [cubic rule](../phase-2842-polynomial-gain/LAW.md), [physical rows](../phase-2831-loss-planes/LAW.md), [trace transfer](../phase-2812-tail-design/LAW.md), [passive bank](../phase-2810-selective-storage/LAW.md). Reopen 2843-7 by explicitly paying for variable drift and port during exterior times. Numerical error allocation is a sufficient design choice.

## GD2844A · CONDITIONAL · Modified resources
Time is in T units. Keep the central [0,1] source, 23601 slots, two vacuum auxiliaries, independent .8 transmission, empty initial memory, static thermal and preparation model and 100000 trials. Add global control of the diagonal drift including carrier and of the port amplitude in the guards. This extends the static-only access class. Use GC2843F's parallel complex hopping after capture. Assume a fixed reproducible passive implementation, not arbitrary trial-dependent bias. We price nominal slew and bound response errors separately. If peak and slew are hard caps they must also hold for the implemented waveform.

## GD2844B · PROVED · Clock
Write the single-line passive system as

    x' = (−iH−bb*/2)x + b u,     y = u−b*x.

Let d=2.4. On each 33.5-unit guard set f=sin²(πs/(2d)) for distance s≤d from the outside end, and f=1 farther in. Also use f=1 centrally. Set H=f²H₀ and b=f b₀ for the static bank. The effective time φ with φ(0)=0 and φ'=f² traverses 33.5−d+3d/8=32 per guard. The capture clock is [−33.5,34.5]. Both controls and first derivatives vanish at its outer ends. Since max sin³(v)cos(v)=3√3/16 on the first quadrant, peak drift is below 2080 and drift slew below 1771. Port norm is at most 3.5 and slew below 2.3. Append the 30 routing layers of peak below 45 and slew below 2020. The resulting duration is 70.1 before measurement and reset. Physical Hamiltonian angular rates scale as 1/T and their slew as 1/T², port amplitude as 1/√T and its slew as 1/T^(3/2).

## GD2844C · PROVED · Guard norm invariance
For a physical input u set v(φ(t))=u(t)/f(t) almost everywhere. This map is unitary between the two capture L² spaces by substitution, including surjectivity by the inverse formula. The ramped solution is the old solution at φ(t) driven by v, by the chain rule first on bounded v and then by continuity. Thus each old response profile w pulls back to f(t)w(φ(t)). Centrally it is unchanged. The ideal zero-extended aperture pair is fixed under the pullback. Extending both by zero during nominal routing, the complete Hilbert–Schmidt error from that pair stays below 5.320 ppm by LP2831E. No transformation of the sea state or time-stationarity of its correlations is invoked.

## GD2844D · PROVED · Perturbation of a passive port
On the full clock let tildes denote actual controls. Put a=∫||ΔH||op dt, r=(∫||Δb||²dt)^(1/2). For any unit L² input the nominal energy identity (||x||²)'=|u|²−|y|² gives sup ||x||≤1 and ||y||₂≤1. Propagate a unit final vector backwards by the adjoint of the perturbed evolution to obtain p. Then (||p||²)'=|b̃*p|², so sup ||p||≤1 and ||b̃*p||₂≤1. Pairing the difference equation with p gives the integral of

    p* [−iΔH x + Δb (u+y)/2 − b̃ Δb* x/2].

This follows from b̃b̃*−bb*=Δb b*+b̃ Δb*. Cauchy gives final operator error at most a+3r/2, uniformly in memory dimension and clock length. Projection to two outputs and transmission give Hilbert–Schmidt error at most √1.6 times this number. This includes fresh field input during routing.

## GD2844E · NUMERICAL · Coherent allocation
Allow integrated operator error 0.15 millionths over capture and 0.012 millionths per layer, plus port L² error 0.25 millionths over the complete clock. Disjoint simultaneous link errors cost their maximum operator norm at each time. Additional cross-talk must enter the full operator bound. No phase cancellation is used. If all port error falls in routing, a uniform residual amplitude of 0.17 millionths there suffices. This is an absolute amplitude in normalized units. The [replay](experiments/control.txt) gives a+3r/2≤0.885 millionths, total two-row error below 6.440 millionths and hence the required 6.5 millionths exterior cap.

## GD2844F · CONDITIONAL · Statistical transfer
At each accepted endpoint the ideal aperture occupation trace is below .09 by TD2812F and LP2831E. For combined error ε from C–E the covariance trace-norm error is ≤(.6+ε)ε, below .000004 by replay. Thus the same endpoint count variation allowance used in PG2842 applies directly to the ideal pair, without adding the old transfer error a second time. Failure scores stay zero. A fixed perturbation keeps the command dependence affine. All interval inputs to the cubic rule remain valid, giving worst risk below .001995435. Give GC2843A the extended exterior including routing. Its proof uses only the norm cap and central restriction, so its risk remains above .002065215. This comparison is conditional on the same declared interfaces.

## GD2844G · OPEN · Feasibility
The bound is sufficient, not a necessary precision threshold. It demands coordinated tuning over a wide spectrum and very small integrated errors. For example a full-strength π/2 rotation with proportional angle error consuming an isolated layer allowance would require relative accuracy about 7.6 parts per billion under this allocation. No device specification establishes it. The construction prices neither blank reset nor detector drift across attempts. Next test which coherent errors are removable by calibrating the actual terminal rows and which unavoidably enter the exterior norm. Preserve independent loss and the paid calibration count.
