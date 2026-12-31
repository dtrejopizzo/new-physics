# CLOSED · Calibrating the observable multiplier
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1512-4. Thresholds, correlated extension and alias are post-design. Keep [1512](../phase-1512-poisson-access/FINAL-MEMO.md) charge, uniform frames, private mixed disk, collection, synchronized passive controls and ideal terminal readout. Each independent trial draws a fresh field history from the same unknown law, independent of input and bath. Conditional on history the signal receives a unit multiplier W and the pilot receives complete pinchings at the recorded times, with independent internal pinching randomness. Allow correlations among collision times and marks. There is no access to history.

## SC1513A · PROVED · What the pilot calibrates
Use 1512 D with δ=.0002. Set R equal to the terminal pilot X sign and q to its conditional mean. In the rotating frame the pinching axes traverse the first quadrant of the X,Z plane, following the same arc backwards on return. For a given history q is the product of scalar products between successive axes with X appended at both ends, by rank-one projection of the Bloch vector. With no events q=1. Thus 0≤q≤1. Define b=E q and c=E[q W]. The same pilot sign measures b, while its product with the two signed quadratures of [1471](../phase-1471-joint-disk/FINAL-MEMO.md) measures c z after scaling. The calibration here estimates b, not the entire field.

Take as the nuisance class all such laws with b≥.19 and |c−b|≤.04 b. These are restrictions on the device, not inferred from the unknown disk. The following sufficient conditions avoid using c as an oracle. Write E for a hit on a Z plateau and K for the number of ramp hits. Let B=Pr(no E,K=0). Demand B≥.19 and

    E[|1−W| ; no E,K=0] + 2 Pr(no E,K≥1) + 2 Pr(K≥2) ≤ .04 B.

Indeed q=1 on the clean branch. If E occurs and K≤1 then q=0: reaching and leaving a Z axis from X without an orthogonal consecutive pair requires at least two intermediate axes. Triangle inequality proves both restrictions. These conditions also admit timing jitter that preserves the bounds relative to the actual control path.

## SC1513B · PROVED · Infinite-dimensional subfamily
For independent Poisson increments allow any integrable rate with total Z plateau intensity u≤1.64 and total ramp intensity h≤.01. Allow arbitrary independent marks on Z plateaus and ramps. Require integrated expected |1−mark| on X plateaus ≤.018. Then B=exp(−u−h)>.19. The first term of A is ≤.018 B by telescoping products and independence, the second equals 2B(exp(h)−1), and the last is ≤h² by the second factorial moment. Their sum meets A. In particular the full smooth lower-bound profile of 1512 C with δ=.0002 belongs: u≤1.6, h=.0096, and every X plateau mark is +1. No pointwise intensity estimate or smoothness is used. The comparator may know this particular profile, so its worst squared risk over the class still exceeds .051664 at N=100000 by 1512 B–D. This comparator uses one freely placed contiguous interval per trial, classical adaptive timings and arbitrary terminal quantum processing.

## SC1513C · PROVED · Shared-record ratio risk
Let Y be the signed disk count (zero outside the selected outcomes), H=1/25. In N/2 trials per coordinate estimate the complex vector U from the two means of RY/(2H). Let V be the mean of all N signs R. Return zero if V<.17 and otherwise project U/V to the closed unit disk. No b or c is supplied to the estimator.

We have E U=c z, E V=b and total variance of U at most 112/N from the second moments ≤112/625. For the real dot product with z,

    E[(U−c z) · z(V−b)] = (Re E W − b Re c) |z|² / N.

Indeed only same-shot terms remain, R²=1 and the unweighted signed means recover (E W)z. Thus the centered variance of U−zV is ≤(112+1+4)/N since |c|≤1. This includes calibration correlation. Its squared bias is ≤.04² b². With probability at least 1−exp(−N .015²/2), V≥b−.015≥.175 by the one-sided bounded mean inequality for signs. On this event projection cannot increase error. Elsewhere loss is at most four. Consequently risk is bounded by

    (117/N + .04² b²)/(b−.015)² + 4 exp(−N .015²/2).

Both terms in the fraction decrease with b. At N=100000 the total is below .04015. Hence even pricing simultaneous calibration the minimax gap exceeds .0115. This uses 300000 electrons including pilots, no extra shots. Speed and acceleration bounds remain π²/(8δT) and π³/(8δ²T²). The residual bias term does not imply consistent recovery at fixed tolerance.

## SC1513D · PROVED · A hidden drift cannot be self-calibrated by this setting
Drop the X plateau mark restriction. Use collisions only on an X plateau with total Poisson intensity π/2 and marks either always i or always −i. The plus pilot is invariant in both cases. The average signal factors are ±i exp(−π/2), by 1512 A. Incoming z=1 and z=−1 respectively give identical full output states. Even arbitrary readout after this prescribed pilot path has worst disk risk at least one by averaging the two losses. This is a limitation of that path. With full exposure in a constant perpendicular basis the no-hit multiplier instead permits the ratio of 1511 A. The example does not preclude designs combining settings.

## Decision
A bounded residual phase error suffices for a finite-risk gap. Next test multi-setting consistency without a trusted protected-plateau mark bound, while keeping the finite budget and an independent calibration check. Priority, device realization and all gates remain open.
