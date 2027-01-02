# Routing and the price of lane disorder
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SC](../phase-2380-sliding-cycle/LAW.md). The allocation follows exploratory arithmetic. No optimality claim.

## BC2381A · CONDITIONAL · Wiring
Keep SC's terminal paths, ideal visibility, 60 concurrent copies and private independent turns. Attach one physical 30-lane bank to each row. At a diagonal tick bank i handles ii, at an off-diagonal tick it handles i,1−i. Each lane adds an arbitrary static phase to its current edge. Assume switching preserves this offset and adds no path-specific phase. For individual disorder assume access to an independent reference port: in lane j of bank i it returns independent signs with means cos β_ij and sin β_ij at two settings, where β_ij is that lane offset plus an arbitrary common bank phase relative to the reference. This ideal unit visibility is a separate resource. For example a balanced one-electron superposition on two empty rails followed by relative lane phase and Pauli X or Y readout gives these means by direct multiplication. The reference need not measure the target phase. Reproducing the actual lane transfer on that port remains a hardware assumption.

## BC2381B · PROVED · Free bank cancellation
If all offsets within each bank agree, fold the unknown constant into the row angle. The slew is unchanged and SC applies verbatim with no pilot cost. More generally, at a fixed square assignment an arbitrary shared phase per bank cancels exactly iff each bank's signed incidence count on the cycle is zero, since its multiplier is the exponential of the phase times that integer. Independent phases tied to logical edges fail this condition.

## BC2381C · PROVED · Reference certificate
Spend 128 repetitions on each axis per lane. Let U_j be the unit complex direction of the two sample means (arbitrary unit fallback), suppressing bank index. For the 120 real component errors scaled by √128, the vector X has moment generating function bounded by exp(‖t‖²/2) at t by independence and Hoeffding's lemma. For any d-coordinate subvector and 0<s<1/2, averaging this bound over t=√(2s) times a standard Gaussian gives
    E exp(s ‖X_sub‖²) ≤ (1−2s)^(−d/2).
Use s=.23 for all components and .45 for each lane pair. Except with probability below .000001 the total unscaled squared error is ≤224/128 and every lane error norm ≤.7. This follows by Markov and a union over 60 pairs.

Let R_i be the bank average of exp(iβ_ij) conjugate(U_j). For error norm t≤.7 the direction differs by an acute angle of sine ≤t (distance to its ray). Thus real loss ≤t²/(1+√(1−t²))≤.6t². On success |R_i|≥.965 for each bank and the two losses sum to ≤.035. Thus the cycle attenuation ρ=|R₀R₁|² lies in [.965²,1]. Any common reference phase rotates an entire bank and drops out.

## BC2381D · PROVED · Forced disk risk
Use 705 pairs of ticks, 30 lanes per edge and SC width four. Rotate each demodulated lane value by conjugate(U_j). Conditional on calibration, the edge mean gains the fixed factor R_i up to a bank phase. Hence the conditional mean cycle product gains exactly ρ. The SC noise covariance is unchanged because every lane multiplier has modulus one and the same shot is reused with the same rotation. All mean magnitudes remain ≤1, so SC's noise and order variance bounds still apply. Divide the grand mean by f=(1+.965²)/2 and project to the disk. With B,V,D,J as in SC evaluated at b=705, good-event conditional bias before division relative to fz is ≤B+1−f. Charge squared diameter four on failure. Thus forced risk is bounded by
    ((B+1−f)²+V+4bD²/J²)/f² + .000004 < .037.
Cost is 15360 reference plus 84600 science preparations, 99960 total. With parallel references this uses 256 calibration ticks and 1410 science ticks, ignoring switching time.

## BC2381E · PROVED · Latency on the same record
For delay testing alone use the first 702 tick pairs in groups of six, threshold .185 for the grand mean of unscaled magnitudes as in SC. Under HC's joint privacy conditional on references, the rotated roots remain independent centered variables with fixed rotations. The expectation bound is 2/√180 and the same bounded differences argument applies. On calibration success project each target edge onto its corrected bank direction at group midpoint. In each pair one occurrence is selected. Mean squared distance from midpoint is at most (5.5²+3.5²+1.5²)/3. Thus the target projection mean is at least
    .965 v (1−D²(5.5²+3.5²+1.5²)/6).
Both gaps exceed .034. The range bound exp(−84240·.034²/8), plus reference failure for the target, gives each error below .00001 against delays ≤.30T. The final three pairs remain in the phase estimate.

## BC2381F · NO-GO · Failure modes
A bank split evenly between opposite phase responses has zero pooled first harmonic without correction. This only defeats uncorrected averaging. More fundamentally, if the switch adds an unmeasured science-only phase on edge 11, shifting it oppositely to the physical phase preserves all science and reference laws. The opposite-phase disk risk floor is one. Neither reassignment nor more bypass shots measures a transfer missing from the reference path.

## BC2381G · NUMERICAL · Controls
[Checks](checks/control.py) certify calibration tails, risk and latency margins. No laboratory calibration or independent priority clearance.
