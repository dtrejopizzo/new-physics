# A guard test obstruction and a pulse-area countermeasure
## Record check
[Screen](bibliography/), [guard clock](../phase-2844-guard-clock/LAW.md), [routing](../phase-2843-guarded-comparison/LAW.md), [bank](../phase-2810-selective-storage/LAW.md), [cubic rule](../phase-2842-polynomial-gain/LAW.md). Reopen 2844-7. Numerical pulse tolerance and adversary angle selected analytically with outward pads. The two tests use different error classes.

## RA2845A · CONDITIONAL · Access
Keep GD2844's nominal receiver and independent fresh preparations. The testing problem uses only the two retained outputs and herald, classical commands including standards and off trials, and at most 100000 attempts. Unknown final passive mixing with a discarded mode occurs before independent loss. The calibrated rule is fixed across trials. There is no independent metrology of discarded modes, injected coherent testing beam, or coherent reuse of the terminal unitary. The constructive problem instead specifies link-wise area errors and a residual norm budget.

## RA2845B · PROVED · A bright discarded direction
In effective capture time take a unit input constant on the final w=.0003 units, zero elsewhere. This is a norm witness for the guard, not a preparation required of the test. GD2844C maps it isometrically to an exterior physical input. For the static bank let D=−iH₀−b₀b₀*/2. Then ||D||<2087 and exp(Ds) is contractive. The omitted mass in PS2810B is at most a·36/(π²·11800) with a=147/16 by the two-sided integral tail, giving ||b₀||>3.49. Integrating ||(exp(Ds)−I)b₀||≤2087s||b₀|| shows that the terminal vector has norm at least

    √w ||b₀|| (1−2087w/2) > .041.

The ideal routing is unitary on the augmented memory. In units after multiplying every output by √.8, the two retained coordinates together have norm ≤5.320 ppm on this input. The discarded projection therefore has norm at least .894·.041−.000005320. Normalize this projection to obtain a fixed discarded direction. The argument uses only the geometry of the field transfer.

## RA2845C · NO-GO · Crossing the guard
Rotate that direction and the first retained coordinate by δ=.0004 radians. Even destructive interference leaves amplitude at least sin(δ)(.894·.041−.000005320)−.000005320. The [check](checks/control.py) gives over 9.509 ppm using sin δ≥δ−δ³/6. Thus the perturbed receiver exceeds the 6.5 ppm combined cap. The ideal receiver satisfies it. No assertion about failure of estimation follows merely from crossing the cap.

## RA2845D · PROVED · Statistical cost
On the fermionic space the added rotation acts as identity in the empty and double sectors and has eigenvalues exp(±iδ) in the single sector, tensored with spectators. Its Hermitian part is at least cos(δ)I. For any fresh input, including an arbitrary purification, the real overlap between the two possible output purifications is at least cos δ. Subsequent common loss and readout cannot improve discrimination. For independent fixed settings the overlap magnitude is at least (cos δ)^N.

This also holds with classical feedback and quantum memory that never reenters the bank. Purify each common instrument and keep an orthogonal history copy. On each branch choose the irrelevant phase of the fresh purification so its overlap is positive real and at least cos δ. More explicitly, attach hypothesis-dependent unobserved unit flags whose inner product reduces that overlap to exactly cos δ on every branch. These flags are used only in the proof and tracing them out preserves all classical histories. Appending each fresh pair thus multiplies the total inner product by cos δ, even if the incoming branch overlaps have different phases. Pad stopping with dummy trials. For pure vectors of overlap c the difference of projectors has nonzero eigenvalues ±√(1−|c|²) by restriction to their span. Hence any record has total variation ≤√(1−cos(δ)^(2N))≤√N δ<.127. The mean error with equal priors is therefore above .4365, since the difference in acceptance probabilities cannot exceed variation. No uniform high-confidence certification from these records alone is possible against this fault class.

## RA2845E · PROVED · Composite rotation
For a desired rotation exp(−iθX), 0≤θ≤π/2, use equatorial Pauli axes Xφ in coordinates with X along the desired hopping. Write Rφ(t)=exp(−itXφ). Use the symmetric BB1-style word

    R0(θ/2) Rφ(π/2) R3φ(π) Rφ(π/2) R0(θ/2),
    cos φ=−θ/(2π).

Each link has an unknown fractional multiplier 1+e shared by its five pulse areas, |e|≤.0005. Axes are exact for this part of the proof. Strip the two ideal outside half rotations. The ideal inner triple is I since the middle ideal factor is −I. Moving the ideal inner rotations to the right leaves error exponentials on axes X, Xφ, X_{−φ}, Xφ, X with respective areas e times θ/2, π/2, π, π/2, θ/2. Indeed conjugating X3φ by −iXφ reflects the angle about φ. Their linear sum vanishes by θ+2π cos φ=0. The error product F is palindromic, so F(−e)F(e)=I and its quadratic coefficient vanishes too. Bounding the remaining power series by the scalar exponential with z=(θ+2π)|e| gives operator error ≤z³/[6(1−z/4)]. This is a direct derivation, not a novelty claim for the pulse sequence.

## RA2845F · NUMERICAL · Composed price
Use GC2843F sine-squared pulses with durations (.07,.07,.14,.07,.07)T. The [output](experiments/control.txt) gives per-link residual below 10116 trillionths, including worst pulse-area sign. Because simultaneous links are disjoint, each layer pays the maximum. Peak and slew stay below 45 and 2020 in normalized units including the multiplier. Routing takes 12.6T, giving 80.6T before reset and readout.

First compare the isolated composite circuit with the ideal circuit by telescoping 30 unitaries. Each residual is below .0102 millionths. Then use GD2844D with the composite Hamiltonian as reference for all other deviations. Keep .15 millionths integrated capture error and allow .0018 millionths additional integrated operator error per routing layer. The combined layer budget is .012 millionths. Keep total port L² error .25 millionths. If spent only during routing a uniform .07 millionths normalized amplitude suffices. The old HS allowance and thus the cubic risk below .001995435 persist for repeatable implementations. Extend the rival clock by the same time with unchanged guard cap. PG2842's attempt split is untouched.

## RA2845G · OPEN · Boundary
The deterministic correction handles a shared area multiplier, not an arbitrary terminal rotation such as C. Neither a 500 ppm tolerance for all device parameters nor independent certification of the guard follows. Phase errors, cross-talk, blank reset and the high capture spectrum still require a physical budget. Next test whether guard leakage can be monitored with a separate matched probe using the available off attempts, distinguishing statistical attestation from structural suppression.
