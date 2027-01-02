> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2781F. Historical text below. Use the revised assumptions in PC2791B–C.

# Transfer errors in the calibrated ninth-harmonic experiment

## Record check
[Screen](bibliography/), [source](../phase-2777-source-geometry/LAW.md), [estimator](../phase-2778-paid-visibility/LAW.md) and [hybrid benchmark](../phase-2780-local-coincidences/LAW.md). Reopen 2780-7. Error boxes chosen after sensitivity analysis. These are sufficient tolerances, not engineering measurements.

## TB2781A · CONDITIONAL · Common and differential errors
Use PV2778 with θ≤.01 and nominal two-row capture R into empty passive registers. Actual pilot row map is R+E and target map R+E+F, with Hilbert–Schmidt norms ||E||≤e, ||F||≤d. Both are contractions. The same final two-port unitary on all trials has wrong-port probability at most .002 for either basis state. Keep independent attempts and static maps, actual affine preparation, ideal herald and number resolution. The thermal comparator remains the ideal class in LC2780F. A minimax comparator over uncertainties including the ideal experiment inherits that lower bound by restriction. This is not a bound on every possible beneficial change of comparator transfer.

## TB2781B · PROVED · Passive sensitivity
For two passive waveforms with coupling difference ΔB and Hamiltonian difference ΔH in normalized time, the capture operator distance is at most

    1.5 ||ΔB||_L² + ∫||ΔH||.

Indeed inject any unit field y with empty initial storage. The nominal trajectory x has norm ≤1 throughout and output y−B*x has L² norm ≤1 by energy balance. Subtract the equations, propagating with the perturbed generator. The forcing is

    ΔB(y−B*x/2) − (B+ΔB)ΔB*x/2 − iΔH x.

The first term integrates in norm to at most ||ΔB||_L² by averaging input and output and using Cauchy–Schwarz. The second is a field input to the perturbed capture, hence contributes at most half that bound. Contractive propagation handles the last term. Multiply by √2 for the row Hilbert–Schmidt error since storage has dimension two. Apply again from the actual pilot to the actual target.

## TB2781C · PROVED · Sharper noise and slope controls
At each endpoint the nominal two-mode covariance M=RKR* has single-sector probability p≤.07856 by SG2777E. As M≤.8I, p≥.2 tr M so tr M≤.3928. Also p≥tr M−(tr M)²/2 by the determinant bound. Monotonicity there gives tr M<.1. For any row error of size u the covariance trace-norm change is ≤.64u+u² by expanding the product with K^(1/2) and using ||RK^(1/2)||_HS<.32. The probability tr M−2 det M has derivative I−2 adj M of norm ≤1 on positive contractions. Thus the signed record's second moment is bounded by

    V=.07856+.64(e+d)+(e+d)².

The additional target mean error is at most τ=(.64+2e)d+d² by the same expansion from the pilot, testing with a norm-one signed number matrix. These bounds average over the endpoint mixture and include herald zeros.

The nominal captured contrast is diagonal traceless, so the final unitary multiplies its signed response by at least .996. The full endpoint covariance difference has operator norm ≤.112 by SG2777E. Testing half its compressed difference against the signed matrix costs at most .112(1.8e+e²) by operator norm telescoping and ||R||=√.8. The common affine slope is therefore at least

    b=.04835·.996−.112(1.8e+e²).

Static intercept changes are fitted by the same pilots. In particular the common transfer error need not be charged as an additive target bias.

## TB2781D · PROVED · Finite risk
Use the PV2778C estimator with the revised b. In its numerator the additional target bias bounded by τ pairs in expectation only with the scale clipping bias, whose magnitude is ≤√(V/m)/L. Hence the risk is at most

    [V(1/n+(1+R₀/L+(R₀/L)²)/m)+τ²+2τR₀√(V/m)/L]/b²,

with R₀=.35 and L=.8. This does not require independence of intercept and scale estimates. It does require common pilot response at both commands.

## TB2781E · NUMERICAL · Simultaneous tolerances
[Replay](checks/control.py) and [output](experiments/control.txt) give the following strict worst-risk upper bounds, both below the ideal comparator floor .002044, with d=.0001 and wrong-port probability .002 throughout.

| Target | Two pilots together | Off | e | Risk upper |
|---|---|---|---|---|
| 39600 | 50400 | 10000 | .0015 | .002035 |
| 44000 | 56000 | 0 | .007 | .002009 |

The second line spends the monitoring budget. Monitoring is not assumed to establish these transfer errors. The first margin is small.

## TB2781F · PROVED · One finite pole implementation
Use the first allocation. Let the normalized actuator satisfy .02 B_actual' + B_actual = g u with zero initial condition. Use precomputed drive u=B+.02 B' for nominal SG2777D coupling, and zero outside the window. Nominal H=0. This drive has peak ≤3.5+.02·62=4.74. With exact pole time and a scalar gain constant over each pulse the solution is gB, with zero terminal tail. Pilot gain |g−1|≤.00035 and target deviation from pilot gain ≤.000025 suffice: ||B||_L²=√(2 log 5)<1.8 by CP2770B, so B gives e≤.0015 and d≤.0001. Nominal peak ≤√12 and derivative ≤40+3.5³/2 by the Bernstein bounds. Scaling by ≤1.0004 keeps delivered peak below 3.5 and slew below 62. For T=100 ps the assumed pole time is 2 ps. No hard cutoff or drive derivative cap is imposed. Pre-emphasis requires an exactly characterized pole and permits drive steps at switching. This is a sufficient model, not proof of availability of a 25 ppm differential stability specification.

## TB2781G · NO-GO · Unpriced label offsets
If arbitrary target-only additive preparation shifts ±.04 are admitted, choose v=.8, z=0 and targets ±.05 with opposite shifts. The actual target coherence is zero in both worlds, all standards are unchanged, and every downstream protocol has identical laws. The worst risk is at least .0025 by averaging the two errors. This is a preparation countermodel, not a necessary tolerance on coupling gain. Next price uncertain pole time and finite drive transitions including out-of-window response instead of assuming exact inversion.
