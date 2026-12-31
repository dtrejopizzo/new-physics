# CLOSED · An energy edge can orient the receiver

## Record check

[1001](../phase-1001-blank-calibrated-coherence/FINAL-MEMO.md) BCC4 left a sign ambiguity. Reopen 1001-2 with an extra stationary reference record and 1001-1 with uncertain contrast ratio. Keep [1000](../phase-1000-coverage-recovery/FINAL-MEMO.md) units, carrier, q=3/4, R=6 and actuator. [Design](DESIGN.md), [sources](bibliography/), [check](checks/reference.py), [receipt](experiments/reference.txt). Reference allocation and tolerances selected during analysis.

## SO1002A · PROVED · Stationary reference criterion

Assume a common unknown h=±1 multiplies the imaginary envelope command for all settings, leaving the carrier fixed. For a complex capture row let f± be squared Fourier moduli for the two physical signs, with unitary Fourier normalization. A stationary excess occupation n on an available empty spectral set E gives excess click difference η∫_E n(f+−f−). Over arbitrary diagonal 0≤n≤1 the largest absolute difference is η times the larger integral of the positive or negative part of f+−f− on E. The upper bound follows pointwise and indicators attain it. Thus orientation is visible to some such reference exactly when the two densities differ on a set of positive measure. This concerns single-row mean counts with matched blanks. For BCC1 both real envelopes are even, so their centered Fourier transforms are real and the densities coincide everywhere. Even unlimited such independent stationary calibration shots cannot distinguish the two signs on those rows in the equal-offset submodel.

## SO1002B · PROVED · Finite control construction

For calibration alone use the row proportional to exp(2it) a(y)(1+ihj 3y), y=t/R, a=(1−y²)³ on |y|≤1, j=±1. Normalize by √(q/(RS)), S=∫ a²(1+9y²)dy=16384/15015. It satisfies the same drive and slew bounds 22 and 212. Indeed 3|y|a is maximized at |y|=1/√7 and is below 1, and its signed polynomial has derivative bounds 21 and 126 by the product rule. The CR1000B estimates therefore still apply.

Set A(z)=∫ a(y)exp(−izy)dy over the unit symmetric interval. The Fourier amplitudes apart from √(qR/(2π)) /√S are A(z)−3hj A'(z) with z=R(ω−2). A is real. Use an injection-off blank and a stationary filled interval [2,3], each with the same outside occupation and blank empty in the interval. For h=1 the difference of the two blank-subtracted probabilities is

    η q/(2πS) ∫₀⁶ −12 A A' dz = 3ηq [A(0)²−A(6)²]/(πS).

The sign reverses for h=−1. Integration by parts gives |A(6)|≤∫|a'|/6=1/3. Thus η≥0.8 gives contrast above 311649/819200 using π<22/7. This is an edge measurement without a coherent input packet. A common occupation deficit between zero and 0.05 anywhere inside the interval reduces each excess by a number in [0,0.05q] by Parseval, so their difference changes by at most 0.05q. This assumes a common stationary supply, with no unmodelled change outside the interval.

## SO1002C · PROVED · Paid calibration and uncertain geometry

Use 200 independent four-trial blocks of reference and blank at both signs. Allow predictable blockwise variation satisfying the bounds above, common efficiency within a block, and extra predictable probability errors up to ε=0.0003 per cell. Bits are conditionally independent given the past before each block. Take the sign of the average difference of the two excesses, breaking ties arbitrarily. Each signed block mean in the true orientation exceeds 0.34 after subtracting 4ε. The sum of squared ranges of the weighted bits is 4/200. Conditional Hoeffding iteration gives error at most exp(−200·0.34²/2)<2^(−11).

Use the remaining N=99200 trials in BCC2 blocks. After sign correction write the ideal science excess as A_i(1+j k_i θ) with nominal BCC1 ratio k₀<0.36, |k_i/k₀−1|≤0.01 and A_i k_i≥0.064. These are explicit performance assumptions, not consequences of the reference measurement. Keep the same cell error and conditional independence bounds. Apply BCC2 with nominal k₀ and threshold τ=0.057. Given a correct calibration, the predictable mean of k₀Z is at least 0.064/1.01−2k₀ε. Hence rejection probability is below 2^(−14) by the linked arithmetic.

For predictable drift put θ* = θ Σ A_i k_i/(k₀ Σ A_i). This random target differs from θ by at most 0.01. To avoid treating a random coefficient as predictable, write D and Z as their ideal predictable averages plus errors and centered noises M_D,M_Z. On acceptance the ratio differs from θ* by at most

    (|M_D−k₀θ M_Z| + 0.01 k₀ |M_Z| + 2ε)/τ.

The error term uses the absolute weights summing to two since k₀|θ*|<1. More directly, the two martingale terms together have expected absolute value at most

    [√(1+k₀²) + 0.01 k₀]/√N < 0.0034

by BCC2 and the variance bound 1/N for M_Z. Clipping cannot increase loss to θ. Rejection costs at most one and a wrong sign costs at most two. Consequently the worst expected absolute loss is below 0.082 over all 100000 trials including calibration. This is a sufficient allocation, not an optimal cost.

## SO1002D · NO-GO · Independent receiver signs

If odd and even envelopes have unrelated signs, keep the odd sign fixed and reverse the even sign and θ. All calibration data agree by SO1002A and the unchanged odd setting. All science data agree in the BCC4 vacuum submodel. The common-law endpoint argument again gives minimax risk one. Thus transfer of orientation between controls is essential here.

## OPEN · Scope

No external phase-coherent source is needed under a common sign, but a known energy edge, carrier and relative control convention are resources. The bound counts trials, not total particles in stationary reservoirs. Edge preparation, thermal broadening, sign transfer, and overlap tolerances have not been validated in a device. Next derive an end-to-end stability condition on the physical transfer function instead of assuming shared sign and ratio accuracy. Priority and independent audit pending.
