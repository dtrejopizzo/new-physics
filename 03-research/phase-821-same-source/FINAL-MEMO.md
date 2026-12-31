# CLOSED · Calibrating with the unknown field

## Record check

[820 CTF1–2](../phase-820-calibration-transfer/FINAL-MEMO.md) prices two preparation routes. [819 BFC2](../phase-819-blind-field-calibration/FINAL-MEMO.md) tests held-out averages. [818 SFR1–2](../phase-818-staggered-field/FINAL-MEMO.md) gives the timing and field estimator. [089 PC4](../phase-089-phase-cycled-risk/FINAL-MEMO.md) motivates the orientation control. [Sources](bibliography/README.md), [checks](checks/source.py), [receipt](experiments/source.txt). The power calculation and shift tolerance were added during analysis. Priority OPEN.

## SSC1 · PROVED · Same source in every pair

Keep the 6250 independent pairs of SFR2, including the outer discards, zero pilots and 100000 incident electrons. Use the same unknown antipodal field query and zero pilot in every pair. Sample t independently on the 4096 midpoint grid and put θ=f(t)−f(t+1/2) for the unit Lipschitz lift. Instead of a separate standard source, apply a private target phase φ.

Conditional on the predetermined apparatus and clock, the joint reading P in {−1,0,1} has moments

    A_i+B_i cos(θ+φ)+b_i sin(θ+φ),
    v_i+C_i cos(θ+φ)+d_i sin(θ+φ).

This follows for an arbitrary fixed measurement on the two inner inputs after any channel independent of t and the phase key, since only one target copy carries the angle and its density is affine in the two quadratures. The pilot can be fixed. The outer copies must be isolated. No ideal common twirl is required. Randomized axes independent of the key can be integrated into the response. All coefficients may vary by pair. The planar amplitudes are at most one and one half respectively by the ranges of the moments.

Privately choose calibration with probability 1/3 per pair. For field labels use φ=0 or π fairly and multiply P by +1 or −1 respectively. For calibration use φ=π/2 or −π/2 fairly with the same signs. Denote the signed result by X. Each implemented shift can differ by up to 0.001 radians from its nominal value, fixed per key and pair independently of t. Without errors the signed means are B_i cos θ+b_i sin θ and b_i cos θ−B_i sin θ respectively. Both second moments equal v_i. Errors change the planar coefficient vector by at most 0.001 and each second moment by at most 0.0005 by rotation.

Shifting t by half a turn negates both θ and the spatial first harmonic basis. Hence the field projection retains only its actual sine coefficient b'_i. The potential calibration mean averaged over t is μ_i=C b''_i with |b'_i−b''_i|≤0.002, where C is the grid average of cos θ. The two grid-averaged second moments differ by at most 0.001. Since ∫θ²≤4∫f²≤4/(2π)² for the centered lift and cos θ is 2-Lipschitz,

    1 ≥ C ≥ 1−2(5/31)²−2/(4·4096) > 0.947.

The same spatial sampling law must be used for both labels.

## SSC2 · PROVED · Two-sided held-out certificate

Let n count field labels and P₊,P₋ count nonzero signed calibration results by sign. Require n≥4000 and all three tests

    0.0929 P₊ − 0.1083 P₋ − 0.00310 n ≥ 4.1,
    0.0929 P₋ − 0.1083 P₊ + 0.00795 n ≥ 4.1,
    −0.1084 (P₊+P₋) + 0.0165 n ≥ 4.1.

The probability of passage while the potential calibration means on the field subset average outside [0.062,0.159] or its average potential calibration second moment exceeds 0.33 is at most 3 exp(−4.1)<0.05. Use BFC2's products with a=0.05 for X, −X and X². In each gain test the calibration exponential is bounded by 1±2aX−0.00255 X². Its unobserved field factor exp(∓a μ_i) is at most 1∓a μ_i+(exp(a)−1−a)E X² using the potential calibration distribution. The variance product uses exp(−0.1084 X²) on standards and exp(a E X²) on field labels. Each label-averaged factor has expectation ≤1 by the receipt inequalities. On the corresponding false passage the product is at least exp(4.1). Apply Markov and sum.

Use the SFR2 coefficient estimator with multiplier G=21/5 on X. With ε=0.002 the effective gain r is between 2G(0.062−ε) and 2G(0.159+ε)/0.947 on the certified event. Average field second moment is at most 0.33+ε. By CTF2, with r ranging over these two endpoints and r_max the larger,

    risk ≤ [(5/31) max(1/2,max_r(max(|1−r|,1/3)+r/24))
            + r_max 9/(8·4096)]² + 2G²(0.33+ε)/4000 < 0.01.

This is expected integrated squared chord loss modulo rotation conditional on allocation and calibration data. Coverage holds for each admissible field. Field outcomes must not be used to select the run. This is an unconditional false issuance bound, not a conditional error probability given a rare pass.

## SSC3 · NUMERICAL · Example power uniform over the field class

Take perfect shifts, stable b_i=0.113 and constant second moment 0.25. Aligned SFR2 quadrature products at ideal gain 1/8 with independent sign reversal probability 0.048 realize these moments. This example is not laboratory data. Every allowed field gives the same per-pair calibration mean μ in [0.107,0.113] across the run. Issuance probability exceeds 0.53.

Indeed j=P₊+P₋ is binomial(6250,1/12). Given j, n is binomial(6250−j,8/11), independently of P₊ which is binomial(j,p) with p between 357/500 and 363/500. Restrict j to 420 through 600 and n to disjoint bins of length 20 from 4000 through 4359. Enforce the first test at the upper endpoint and the other two at the lower endpoint to obtain a sufficient interval for P₊. Its probability is minimized at one of the two p endpoints. Differentiating the sum gives j times the difference of the boundary masses at lower−1 and upper for j−1 trials. Their ratio decreases with p, so any interior extremum is a maximum. The program sums exact integer weights and discards all other cases. Exponential tests use degree-13 Taylor upper bounds with remainder 3|x|^14/14! on [−1,1].

## SSC4 · NO-GO · Orientation still requires trust

If the sign of the applied rotation is unknown, replace f by −f, every shift by its negative and the unknown detector law at x by its law at −x. Conjugating effects in the equatorial basis realizes the reflected response with a real fixed pilot. Every conditional record has the same law, including calibration. For the SFR1 triangle lift and its negative the absolute field overlap is sin(1/2)/(1/2). The sum of absolute overlaps with any unit estimate is bounded by the norm of the optimally phase-aligned sum of the two fields. Hence their average quotient loss is at least

    2−2√((1+sin(1/2)/(1/2))/2) > 0.01

by the alternating sine series. The bound also holds conditional on any common passing observation. Removing the separate calibration source leaves an oriented phase actuator as a necessary assumption for this design.

## OPEN

Price the signed phase control and test key leakage independently. Arbitrary t-dependent nuisance responses and inter-pair quantum memory remain outside the guarantee.
