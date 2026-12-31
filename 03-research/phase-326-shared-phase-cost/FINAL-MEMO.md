# CLOSED · One settling phase per block

## Record check

[325-1](../phase-325-aperture-mixing/FINAL-MEMO.md) reopens with a phase held across many captures. [Search](bibliography/). Priority OPEN. Directly charging the full instantaneous phase error was too loose at equal ten-period response. The variation estimate and joint maximization of the discordance ceiling were added after that test. Grid schedules optimize the certificate only.

## SPC1 · NO-GO · Independent averaging fails

Take two fresh copies of ATM1's extension with identical small angular error λh and target zero. Apply one ideal random input sign to both. Conditional on the sign the two first occupations are independent with common mean m±. Their unconditional covariance is (m+−m−)²/4, with ratio to λ² tending to γ²/3 by ATM1's derivative and ATM2's bounded second derivative. Independent readout flips multiply this by the two gains. Thus multiplying separately phase-averaged laws misses a positive term. This example tests the averaging rule, not a particular exponential trajectory.

## SPC2 · PROVED · Phase variation and the product error

Use the ATM1 continuum packet and switch. The input phase acts pointwise on rail two before mixing. Let aⱼ bound the mixer angle error on aperture j. The input phase differs from its target by a real function of sup norm bⱼ and oscillation wⱼ (essential maximum minus minimum). Relative to perfect input phase, the total variation of the two counts is at most

    wⱼ + 2 aⱼ bⱼ.

First replace the phase error by the midpoint of its range. Along interpolation the derivative of either pulled-back unit mode has norm at most wⱼ/2. The derivative of its number projection has norm equal to the perpendicular derivative norm by ATM2, since the parallel imaginary part cancels. Hence each event derivative is bounded by wⱼ using the same product and parity formulas. Next remove the constant midpoint. For that interpolation compensate the phase on the dominant ideal input rail of each pulled-back output mode by an irrelevant scalar. Only the other rail then moves, of norm at most sup |sin δ|≤aⱼ since either target is a permutation up to phases. Each mode speed is at most aⱼbⱼ. Integrating proves the bound, preserved by readout. A constant phase error alone cannot change occupations at perfect routing.

Assume parallel first-order responses with time constants tΔ and uΔ for mixer and phase, in their respective target intervals [0,π/2] and [0,π]. Each block chooses independent fair targets, constant through guard and captures. Both responses start within their intervals, without resets. Phase residual decays monotonically within a block, so over disjoint apertures its oscillations sum to at most π exp(−d/u), even for skipped controls. Put

    A(p,t)=(π/2)^p exp(−pd/t)/(1−exp(−p/t)),
    F=π exp(−d/u)+2π A(1,tu/(t+u)),
    E=6 A(2,t)+F.

Then Σ aⱼ^p≤A(p,t), and the sum of phase perturbation bounds is at most F by geometric summation. These bounds hold for any preceding target history. They do not depend on a time derivative of the input state.

## SPC3 · CONDITIONAL · Correlated finite risk

Keep SWB1's baseline, one-bit estimator, bypass controls, known mode constants and fresh independent packet extensions fixed before random targets. Assume no cross-talk between control drives. Condition on control positions and all settings. For each sign-corrected difference separate the independent measurement noise from its conditional mean. Compare that mean first to the ideal phase with the actual mixer, then expand the latter into its phase-even and phase-odd parts.

* The ideal mixer mean is the desired gain times slope plus the random assignment offset of PRS1. The offset sum has variance at most nL R² by independent block signs and at most L signals per block. It is uncorrelated with the calibration error since controls bypass both elements.
* With all assignment signs fixed, the ideal-phase odd terms sum to independent signed block coefficients. Each is bounded by 4 A(1,t) because ATM2 bounds each conditional law by 2aⱼ in total variation and differences range over [−1,1]. The block sum variance is thus at most B[4 A(1,t)]². These terms are orthogonal to assignment and calibration errors. This argument applies before introducing the phase perturbation.
* The remaining even error and phase perturbation together have total absolute mean shift at most 2BE by ATM2 and SPC2. They need not be independent.
* The sum of conditional measurement variances in expectation is at most nD+BE. Indeed X² is an event and the ideal-phase average changes its probability by at most 6aⱼ², with the additional SPC2 cost for actual phase. Here D=.1958+.78²·1.1S. For ideal discordance q≤1.1S<1/2, the reported probability is [1−g₁g₂(1−2q)]/2, maximized with both gains .78.

As in SWB1 bound the denominator below by 2cG after expressing the error as a single numerator, then clip. Conditional measurement noise is orthogonal to all other numerator terms including controls. With v from PRS1 and A=A(1,t) this gives

    risk ≤ (nD+BE)/(4n²G²c²)
         + [ √(LR²/(4nG²c²)+.64v/G²+B(4A)²/(4n²G²c²)) + BE/(ncG) ]².

The [check](checks/shared.py) uses ATM3's exponential and square-root enclosures. The [receipt](experiments/shared.txt) lists t,u,d,L,B and upward risk millionths. For both time constants at most 10Δ use B=303, d=60, L=270. This pays 18180 guard slots, 2000 controls, 79810 signals, one carry flush and nine idle slots. Risk is below .002541 against the PRS2 floor above .002562. The narrow margin is a sufficient theoretical separation. The row at (14,7) fails to certify separation, without excluding other designs.

For time constants exactly 10Δ, peak angular speeds are at most π/(20Δ) and π/(10Δ). Integrating squared speeds of the two exponential responses through each block gives a combined upper bound B[(π/2)²+π²]/(20Δ), using the infinite tail as an upper bound. This is a control cost in squared radians per time, not electrical energy. Faster responses change these speed costs.

## SPC4 · CONDITIONAL · Removing the phase drive

Post-analysis refinement. In the real bright covariance family of JSL1 omit phase control entirely. Replace the actual mixer error on each aperture by the midpoint of its range. As in SPC2 the mode speed in this interpolation is at most half the oscillation of the angle, so the event error is at most the oscillation. At the constant midpoint the captured plane is invariant, irrespective of hidden correlations. SWB2 bounds the remaining variation distance by .024 aⱼ². Thus SPC3 applies with no odd term and

    E=(π/2) exp(−d/t)+.024 A(2,t).

The first term telescopes over the block by monotonicity. This argument does not assume quadratic response to within-aperture leakage. It charges linear variation once across the entire block.

The [single-drive check](checks/single.py) and [output](experiments/single.txt) use zero in the second column for absence of a phase drive. With the very same 303 blocks as SPC3, t≤12 gives risk below .002557. At t≤10 the schedule B=331, d=52, L=250 gives below .002479. Thus a second drive is unnecessary for this separation under monotone response and real bright compression. These bounds do not order optimal risks.

## OPEN

Price mode transfer and imperfect real coherence. Test oscillatory response via total variation rather than a monotone settling assumption. No hardware or novelty claim follows.
