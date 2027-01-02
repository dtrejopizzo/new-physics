# A finite decision separation, including biased estimators
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two-plane reduction](../phase-2915-plane-ceiling/LAW.md), [joint receiver](../phase-2916-joint-trace/LAW.md). Reopen 2916-7. The disk radius and device tolerances were selected by exploring analytic bounds. This is a separate test of the fixed receiver, not a conversion of Fisher trace into risk.

## FO2917A · CONDITIONAL · Budgets and calibration
Use independent trains as in JT2916 with target θ in the closed disk of radius R=.4. Loss is squared Euclidean error. The emitted disk is tagged by a fair recorded sign times a common unknown polarity σ=±1. This is a fixed convention ambiguity, not an arbitrary unknown rotation. The first 5000 trials are references, half per positive unit coordinate before tagging, measuring the corresponding axis. The other 95000 use targets. The same emitter polarity acts on references and targets. Permit arbitrary deterministic schedules fixed in advance with p∈[.0395,.0405], c,q∈[.979,.981] and λ∈[0,.001]. The response scales the same polar frame, e=2⁻¹⁸. The coupler bounds of JT2916C still hold since (1−.981)^(−1/2)<8. The schedule is not supplied to the estimator, but the device envelopes are assumed certified separately. These trials do not establish those tolerances.

The comparator gets up to 100000 independent trains, one arbitrary passive two-plane compression per trial, unknown independent origins, and arbitrary adaptive classical feedback. Give it the entire schedule, polarity and lossless readout. It can spend all trials on targets. It may append independent auxiliaries after restriction. No coherent multi-train storage, second plane from the same train or observation of the origin. Tags do not alter the plane envelope. Granting this oracle only strengthens a lower bound.

## FO2917B · PROVED · Plane envelope away from zero
Restrict to the fixed allowed submodel p=.04 and σ=1. Write s=.77, u=s/4, r=||θ||, b=||gradient of the double probability||/p and v=double probability at θ divided by p. By PC2915B–C,

    0≤b≤u,   b(1−r)≤v≤s/2+p/4−b(1−r).

The trace divided by p is bounded by b² times 1/v + 2/(.5−v) + p/(1−p). This follows from the four diagonal masses, with zero slope interpreted as zero information. At fixed b the sum is convex in v, so either endpoint suffices. At both endpoint substitutions each term increases in b: terms have the form b²/(A+B b) with A≥0 and positive denominator. Use b=u. Write g(v)=u²[1/v+2/(.5−v)+p/(1−p)] and B(r)=max{g(u(1−r)),g(s/2+p/4−u(1−r))}. The maximum is convex in r and bounded above by its endpoint chord on [0,R]. This is pointwise uniform over all past-dependent actions. Conditional score orthogonality sums the bounds; arbitrary final classical postprocessing cannot improve them.

## FO2917C · PROVED · Integrated risk
Take prior density 3(1−r²/R²)²/(πR²) on the disk. Integrating in polar coordinates gives mean r/R=16/35 and prior score squared norm mean 24/R², from gradient −4θ/(R²−r²). Against the joint prior-data law the inner product of estimation error with the joint score has expectation two by integration by parts in each parameter; the boundary density vanishes. Estimators can first be projected to the disk. It suffices to give the full four-cell records since all allowed outcomes are parameter-independent randomizations conditional on the chosen action. The finite-horizon affine likelihood products justify differentiation and the uniform score bound gives integrability. Prior and conditional scores are orthogonal. By Cauchy, even a biased estimator has worst-case risk at least

    4 / [100000 p (19 B(0)+16 B(R))/35 + 24/R²].

## FO2917D · PROVED · Polarity identification
Let Z be the signed spin product of JT2916, multiplied by the recorded fair sign. Define G₊=.981⁴·.0405 J, G₋=.979⁴·.0395 J, h=.021·.001 and

    V=.981⁴[.0405 J+.0405²(1−J)+16e]+8h+4h².

This bounds every second moment by JT2916C. On reference shots E[σ Z]≥d=G₋−16e>0 by the affine slope bound. Estimate σ by the sign of the pooled sum. Independent centered terms have absolute size ≤2 and variance ≤V. Their one-sided log moment is bounded by Vt²/[2(1−2t/3)] for 0<t<3/2 by the exponential series using k!≥2·3^(k−2) for k≥2. Taking t=d/(V+2d/3) bounds the error by exp(−5000d²/[2(V+2d/3)]).

## FO2917E · PROVED · Four-mode risk
Choose target axes fairly. Average 2Z times the selected coordinate vector, multiply by the estimated polarity, divide by m=(G₊+G₋)/2 and project onto the disk. Conditional on correct calibration the targets retain their original independent laws. The emission sign cancels all constant offsets. Each response matrix differs from a scalar in [G₋,G₊] times identity by operator norm ≤32e since each entry error is ≤16e. The squared bias before projection is ≤R²[(G₊−G₋)/2+32e]²/m². The trace variance is ≤4V/(95000m²). Add 4R² times the calibration error for the wrong-sign case. No ratio of noisy small denominators occurs. The unknown schedule must not react to the observed tags or records.

## FO2917F · NUMERICAL · Strict separation
[Integer and rational check](checks/control.py) recomputes J by the box formula, integrates the chord bound and uses a positive exponential partial sum. [Results](experiments/control.txt) give a two-plane minimax lower bound above .001964009 and a four-mode worst-case upper bound below .001883576, with polarity error below 10⁻¹². These are unconditional squared risks on the radius-.4 disk in the model. The inequalities do not estimate the actual optimum or assert a 24 percent finite risk improvement.

## FO2917G · OPEN · Resource verdict
The four-mode receiver pays for two simultaneous arm measurements on each train. The lower bound is valid for four physical slots if only two receive train modes, but not for arbitrary use of all four. The source supplies correlated cells and a controllable sign. This is neither a demonstration on single uncorrelated electrons nor a calibrated hardware advantage over all strategies under equal mode access. Next test the efficiency and preparation tolerances against a device model and challenge the comparator with more than one plane or temporal access on a single train. No Pillar IV closure.
