# CLOSED · Thermal scale and control speed

## Record check

[473-1](../phase-473-known-intensity/FINAL-MEMO.md) reopens with a peak derivative cap on the real physical coupling of [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN. Ramp fractions and the carrier multiple were tightened after design. The unit aperture, known b=.0001, fresh thermal field, exact intensity information and joint one-mode protocol of KIS2 remain fixed. Let S be the allowed essential supremum of |β′|. All speeds use unit-window time.

## TSO1 · PROVED · A uniform estimator without field data

For any admissible g put D=1−b+bF. Then D′=β²D, g=β√(D/b), and β vanishes at both endpoints. Expanding the derivative and integrating the cross term D(β⁴)′/4 by parts gives the exact identity

    b ‖g′‖²₂ = ∫ D (β′² − β⁶/4) ≤ S².

Zero extension is in H¹. Under the frequency probability density |ĝ|², the mean absolute frequency is at most S/(2π√b) by Plancherel and Cauchy–Schwarz. The positive-axis thermal weight w(x)=1/(1+exp(x/θ)) is decreasing and convex since its second derivative has the sign of exp(x/θ)−1. Reality and Jensen give

    1/[2(1+exp(S/(2πθ√b)))] ≤ J ≤ 1/4.

If S≤1.3πθ√b then J>.17 and the constant .21 achieves absolute error ≤.04 even without observing intensity. This covers θ=5 as well.

## TSO2 · PROVED · Linear speed also suffices to hide cost

Take d=16384, M=16d, any θ≥8M, H=2M ceil(16θ/M), hence 32θ≤H≤33θ. Repeat the cube construction of KIS1 with these H microcells and ramp fraction 1/4 on each side. The trapezoid on a rescaled microcell has mean 3/4 and mean square 2/3. The eight saturated heights per block imply that after normalization and Walsh mixing the peak of g is at most √3 and its derivative at most 4H√3, for either code. Indeed the raw squared block norm is at least 8(2/3)/M and the Walsh coefficient is 1/√d. Thus

    |β′| ≤ √b (4H√3/√(1−b) + b 3√3/(2(1−b)^(3/2))) ≤ 230 θ√b.

The sign changes are continuous through zeros. All thermal null equations are imposed anew with this taper. The intensity and terminal channels remain common.

For a low candidate write g=pu/√(2/3) with p the normalized step function and u the repeated trapezoid. For |x|≤4M the microcell transform of u relative to a flat microcell has modulus at least (3/4)cos(π/64). Indeed after centering, the real part of the numerator is bounded below by the mean times this cosine times the width, and the denominator is at most the width. The same ratio applies to the whole transform by factoring out the translated height sum, including a common zero if that sum vanishes. The KIS1 tail estimate for p and exp(1/2)<5/3 give

    J(g) ≥ (1−2/27)(3/16)(27/32)cos²(π/64) > .146.

For the high partner ag, pairing consecutive microcells gives factors 1−exp(−2πix/H) versus 1+exp(−2πix/H) for g. Thus up to 4θ the modulus ratio is bounded by tan(π/8)<3/7 wherever defined, with common zeros preserved. The positive half of each spectrum has mass 1/2. Consequently

    J(ag) ≤ (3/7)²/4 + exp(−4)/2 < .056.

The separation exceeds .08. The [KIS2 comparison](../phase-473-known-intensity/FINAL-MEMO.md) uses only within-list orthogonality, equal modulus and the terminal null equations. It gives worst failure above .22 at 100000 trials even under the displayed cap. The [rational check](checks/order.py) uses Taylor bounds with geometric remainder for positive exponentials, sin x≤x and cos x≥1−x²/2. See the [receipt](experiments/order.txt).

## TSO3 · PROVED · Order of the transition

Define the critical cap as the infimum of S for which minimax probability of absolute error above .04 exceeds .1 in this experiment. Classes are nested and the same observation rules apply throughout. For θ≥8M this infimum lies between 1.3πθ√b and 230θ√b. Neither constant is claimed sharp. For physical duration T with thermal frequency θ/T and coupling β(t/T)/√T, the derivative scale is θ√b/T^(3/2) by the chain rule.

## OPEN

A slew cap permits high harmonics and differs from a strict spectral cutoff. The lower risk construction starts only at θ=2097152. At θ=5, what risk is attainable beyond the data-free regime using measured intensities and one monitored mode? This calibration result supplies neither an electron reconstruction protocol nor a universal ceiling.
