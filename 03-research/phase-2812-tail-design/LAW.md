# Curvature cancellation and occupation-sensitive transfer
## Record check
[Screen](bibliography/), [clamped tails](../phase-2811-clamped-storage/LAW.md), [feedback](../phase-2810-selective-storage/LAW.md), [temperature and pilots](../phase-2809-plane-deformation/LAW.md). Reopen 2811-7. The carrier, degree, cutoff and transfer bounds were selected after exploration. The previous variation allowance of .000024 failed to certify the 36-column basis design. The 2010 tail cutoff also failed the combined leakage test. Neither failure establishes impossibility.

## TD2812A · CONDITIONAL · Access
Keep CS2811A's static affine experiment, 43000 targets, 47000 standards, 10000 monitors, θ≤.01, input cap 3.5, period 36, connected duration 65 and ideal terminal contraction. Set carrier 11.8 and use N=11800 side frequencies on each side of the central one. Keep the two-row exterior Hilbert–Schmidt cap .0000065 and the .002028031 risk target.

## TD2812B · NUMERICAL · Tail constraint
Use the two short integer lists in the [replay](checks/control.py) in units of 10⁻¹⁰, extending each to 36 coefficients in e_j+e_{j+2}. For each parity the last two coefficients cancel both weighted sums with weight (−1)^floor(j/2)(2j+3) and that weight times (j+1)(j+2). These follow from differentiating the CL2792B basis derivative at one. Reflection gives the other endpoint. Thus value, slope and curvature vanish. The search used the CS2811B graph method on the smaller subspace imposed by these linear constraints, testing lengths 26 through 38 by twos. The replay independently checks all three zeros and the Gram and carrier slack as in CS2811B, with normalized slack above .00005. Only this witness is certified. It has sharp plane information about .036828.

## TD2812C · PROVED · Endpoint interference
In CS2811C notation take W=2040 below 2πN/36−11.8. For derivative order j≥3 write p=2j+2. Each signed half of the omitted frequency sum contains squared norms of differences of two endpoint vectors of norm at most E_j, with relative phase advancing by ±2π/36. The nonoscillatory contribution before period normalization is at most

    2 E_j² · 36/(2π(p−1) W^(p−1)).

The weights are decreasing inverse powers. By summation by parts the oscillatory cross term costs at most 2 E_j² · 12/W^p since geometric partial sums are bounded by 1/sin(π/36)<12. The initial phase includes the carrier and is immaterial. Adding both signs, dividing by 36 and using 3<π<7/2 bounds the squared order norm by

    2 E_j²/(3(p−1) W^(p−1)) · (1+84(p−1)/(36W)).

Sum square roots across orders. The replay uses upward rational roots. Retain CS2811D's factors 1.42 and .9 for the clock and multiplier.

## TD2812D · PROVED · Second feedback primitive
For the omitted periodic kernel in PS2810E take the zero-mean second primitive H with coefficients −μ_n/ν_n². Its first derivative vanishes at zero by pairing. Using μ_n≤2a/(36ν_n²), a<10, and integral comparison gives

    |H(0)| ≤ 20/(9 W³),     ||H||² ≤ 400/(21 W⁷)

on one period. Integrating feedback twice therefore costs at most 7 times (10|H(0)|+1700||H||) in combined row norm. Indeed the local boundary term contains the first derivative at the observation time, with norm below 10. At the other end both rows vanish with their derivatives. For the integral remainder use the PS2810E translated-kernel estimate against the second derivative. Its L¹ norm is bounded by its L² norm on the unit interval. The latter is below 1700 by the CL2792B curvature sum (raw norm below 800), Gram floor one and rotation terms 2ω(10+√2ω)+√2ω². No endpoint delta occurs. Include both image errors as before. The [joint replay](experiments/control.txt) gives full error below .000006430408, which also bounds exterior spill.

## TD2812E · PROVED · Projected sea
Improve PD2809C by compressing the leading odd kernel before bounding its trace norm. Write t centered about the aperture midpoint. In the normalized frame let a₀,a₁ bound the projection lengths of 1,t. They are bounded by the Euclidean lengths of raw coefficient rows zero and one, respectively dividing the latter by six, by shifted Legendre orthogonality and the Gram floor. The thermal kernel is, up to sign, twice i times the integral of sin(2πν(t−s)) against the positive Fermi tail on ν>0. Its linear coefficient has magnitude at most 4π(31/36)θ² by PD2809C. The compressed difference kernel t−s has trace norm at most 2a₀a₁ by its two rank-one terms. The cubic remainder is bounded pointwise by 2(2π)³θ⁴|t−s|³ from the exponential third moment. Passing to Hilbert–Schmidt norm costs a factor 1/√28 and to compressed trace norm a further √2, together below .4. The normalized orbital projector change has trace norm at most 2s₀=r/2 by the outer-product difference and SG2777E's vector distance s₀. After attenuation this gives the replay's 2·cost for single-count probability variation by TR2772C. Retain the previous contrast and rejection allowances.

## TD2812F · PROVED · Low occupation
For an ideal accepted endpoint let M be the output covariance. Its eigenvalues are at most .8. The single probability p=tr M−2det M is below .07 by E and the acceptance floor. Writing t=tr M gives p≥.2t by the eigenvalue cap, hence t<.35. Then p≥t(1−t/2)≥.825t, so t<.09. If T is the ideal row operator and K the full input covariance, ||T√K||_HS=√t<.3. A combined perturbation of size ε therefore changes the covariance in trace norm by at most (.6+ε)ε by expanding the product and applying Hilbert–Schmidt Cauchy–Schwarz. For ε≤.0000065 the bound is below .000004. TR2772C and mixing transfer it to the count law. This uses the actual incident occupation, without assuming independent guards.

## TD2812G · NUMERICAL · Result
Apply PS2810F and PD2809E with the new variation allowance. The [certificate](experiments/control.txt) gives uniform squared risk below .002026550, retaining the same pilot price and the strict comparison to [exact sine pairs](../phase-2808-sine-allocation/LAW.md). The finite bank has 23601 slots, angular peak below 2080 and zero internal slew. At 2 ps this peak bound is below 166 THz. These are sufficient budgets. OPEN — a different storage spectrum or aperture treatment is needed to test whether high-frequency slots can be dispensed with at hardware scales. No claim of necessary bandwidth, macroscopic advantage or experimental validation follows.
