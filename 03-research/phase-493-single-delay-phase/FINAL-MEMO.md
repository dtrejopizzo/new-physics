# CLOSED · One delay for phase and reference

## Record check

[492-1](../phase-492-conjugate-phase-readout/FINAL-MEMO.md) reopens with time-resolved rather than integrated output at one intermediate delay. [Search](bibliography/). Priority OPEN. Gates, margins, confidence radii and allocation were selected after design. This replaces the phase witness setting as well as the zero-delay setting.

## SDR1 · PROVED · Two contrasts in the same time record

Keep [CPR1](../phase-492-conjugate-phase-readout/FINAL-MEMO.md) including its two known conjugate preparations, unknown continuous relative phase φ, shape promise, unknown common gain t and normalized emission f. Start with 20400 direct attempts as in CTS3, locating the reference start to 230 ticks or declaring failure in the risk accounting. A tick is 10⁻⁶ of the aperture. No selection on subsequent interference data is used.

Use a single fixed delay d in [16950,17050] ticks and a common unknown phase offset δ modulo 2π. For these subsequent trials require the true time x corresponding to a recorded output time relative to the estimated start to differ from that coordinate by at most 300 ticks, including the 230-tick location error. Assume a common rigid registration shift, so the gates below translate without stretching. This leaves 70 ticks for repeatability and clock error. Detector efficiencies are constant across gates and settings with mean η≥.8. Keep signed quadrature cycling, no dark counts and independently repeated preparations. The record includes the output port and time, or no click.

Writing all endpoints in ticks, use a reference gate R and a crossing gate C:

    R = [17700,29300] ∪ [47700,59300]
    C = [30700,46300].

In R the two paths at x and x−d sample the same block. In C they sample block two and block one respectively. Even at extreme timing errors both endpoints are in nominal flat plateaus, since the minimum endpoint margin is 700−300−50=350 ticks and ramps occupy 300 ticks. The path between endpoints crosses at most 600 ramp ticks. Thus with L=.96·.9999/.0592, M=1/(.0592·.9999) and r=(.986/1.014)², the intrinsic phase step satisfies

    3.74 < 15r L(.01695−.00060) ≤ 15t Δs ≤ 15M·.01705 < 4.34.

Use the same orientation as CPR1. For preparation σ=± measure the real and imaginary quadratures with commanded phases σ·4.04 plus 0 or π/2, each with an independent fair extra π flip and corresponding score reversal. One attempt gives two signed scores, one per gate, zero outside that gate. Let Z_{G,σ} be the complex population mean combining the two quadratures in gate G. The two preparation responses before the known block and instrument phases are conjugate because f₋=conj(f₊). Hence

    (Z_{R,+}+Z_{R,−})/2 = p exp(−iδ),
    (Z_{C,+}+Z_{C,−})/2 = q exp(i(φ−δ)).

Indeed each derotated product has real part at least 1−.30²/2−.002 since the [STW1](../phase-491-shared-tag-witness/FINAL-MEMO.md) complex approximation perturbs a unit product by ≤2e+e²<.002 for e=.00086. Multiplication by gate length, η, t/B and the envelope product lower bound L gives p>.255587, q>.171860. B is the STW1 full squared norm between 1 and 1.061 by its exact receipt. The angle of the crossing average times the conjugated reference average is therefore φ. No absolute phase offset or comparison of different delays is required.

## SDR2 · PROVED · Joint confidence with bounded count variance

Take 19900 trials for each preparation and quadrature. The four groups use 79600 attempts. The scores of the two gates need not be independent. Conditional on the independent alignment data, for a target trial the second moment per gate is at most 17 times gate length in aperture units. Indeed the sum of port intensities before loss equals half the sum of the undelayed and delayed intensities, each bounded by M(1+e)²<17 since t≤1 and B>1. This argument counts empty records as zero.

Average both preparations for each quadrature. For independent scores in [−1,1] with variance ≤V the two-sided deviation probability at x is ≤2 exp(−N x²/(2(V+2x/3))). To see this, center each score, bound its absolute moments of order k≥2 by V·2^(k−2), and use k!≥2·3^(k−2) in the exponential series. The log moment generating function is bounded by Vh²/(2(1−2h/3)) for 0<h<1.5. Apply Markov with h=x/(V+2x/3) to both signs.

Use N=39800 per averaged coordinate. Errors of at most .010 for each crossing coordinate and .012 for each reference coordinate give angular errors below .09 and .07 by the tangent disk argument of CPR2. Thus the circular radius is .16 radians, with zero phasors counted as failures. This also meets the .18 requirement of CPR3 for the negative-frequency thermal estimate to .04. Its sample-order converse still holds because all fresh records are measurements on the same one-electron encoding with settings chosen classically.

## SDR3 · PROVED · A phase witness from the same counts

Before averaging, restore the commanded rotations on the two reference estimates by multiplying each by exp(iσ·4.04). Reject the real null exactly when the two closed radius-.04 disks around these estimates admit no common line through zero. This criterion can be evaluated by intersecting angular intervals modulo π, treating a disk containing zero as imposing no restriction.

For any real mixtures in the calibrated basis, even distinct ones for the two preparations, the two population reference values after this restoration lie on the same line exp(−iδ) times the reals. This uses matched input laws across the two quadratures of each preparation. For the target, the positive-setting angle relative to that line is between 3.738 and 4.342 radians before reduction. Each product's angular perturbation is below .002 since 2e+e²<sin(.002), and positive integration preserves the resulting sector of width below π. The opposite preparation gives the negative angle. Their separation modulo π exceeds .68 radians by comparing the doubled interval to 2π and 3π.

By the RDW3 bounded-score tail, with failure at most 8 exp(−19900·.028²/2), all four unaveraged reference coordinates have error ≤.028. Thus each complex error is below .04. Each target population modulus exceeds .255587. A line meeting a measured disk must be within .08 of the corresponding population point. Its angular distance is at most arcsin(.08/.255587)<.34, excluding a common line. Equivalently the estimated direction and disk angular radius together must be bounded using the distance to the population point. The same event prevents rejection of any real null. This tests emitted coherence, not the origin of the unknown drive phase.

The [check](checks/same.py) and [receipt](experiments/same.txt) give lower mean bounds, an upper witness error below .003276 per hypothesis and total target failure below .015177 using the unrounded inequalities. This includes CTS3 shortage, unsafe selection, abstention, timing miss, phase, thermal and witness failures in 100000 attempts. Under the real null, abstention means no declaration. No inference about statistical independence of the gate scores is needed.

## SDR4 · NO-GO · Differential gate phase

If the crossing gate alone has an unrestricted additional offset ξ, its coherence depends on φ−ξ. Changing both angles equally leaves the two gated port records, no-count probabilities and direct calibration unchanged. This applies to the coarsened experiment that discards records outside the gates, not every possible analysis of the complete output field. Thus the new resource is phase stability across times at one fixed delay. Can an affine time-dependent offset be estimated internally from the two separate reference intervals?
