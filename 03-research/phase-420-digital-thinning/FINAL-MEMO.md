# CLOSED · Digital acceptance before reconstruction

## Record check

[419-1](../phase-419-click-decoder/FINAL-MEMO.md) reopens before thinning. [Search](bibliography/). Priority OPEN. The converse and 32-bit thresholds were added after the initial constructive calculation.

## TIK1 · PROVED · Uniform subcells and exact ideal effects

Use the [SPD1](../phase-418-splitter-design/FINAL-MEMO.md) translated rectangles and triangular scattering on one aperture of length T. At a port with L=5,3,1 output bins, subdivide each into n equal subcells, recording only the time cell and port. Accept into the containing bin with a probability depending on that cell, otherwise return null. Assume matched boundaries, no reassignment and one fixed table. This is a restricted design class.

Write x=2t/T in [−1,1] relative to aperture center. By PBT1 the ideal pre-thinning density relative to dx/2 is q(x)P(x), with q=(1−cos(πx/2))/(πx/2)² extended at zero by 1/2. P is a real linear combination of the first L functions in

    1, cos(πx), sin(πx), cos(2πx), sin(2πx).

This follows by expanding the interference of the consecutive occupied bands at that port. Conversely equality of the retained effect for every input tests every listed function up to that port's degree. Diagonal inputs test the constant and each available band pair with real and imaginary coherences tests its harmonic since both transmissions are nonzero. For each output bin B and subcells I_j solve

    Σ_j w_j ∫_{I_j} q f dx = (2/5) ∫_B f dx

for those L functions. Thus all effects including null agree with ideal continuous thinning. At n=L the exact solution is unique and strictly between zero and one componentwise by TIK2. At every positive n<L even unrestricted real weights fail in the first output bin. Hence the smallest uniform port-specific counts for exact reproduction by this rule are 25, 9 and 1. This optimality concerns exact ideal effects, not risk, nonuniform partitions, joint port processing or general POVMs.

## TIK2 · PROVED · Enclosures independent of conditioning

The [check](checks/ticks.py) forms an integer augmented matrix scaled by R=10^45. Each normalized entry is within 10^−38 of the true integral. Here are details of the error budget. CLD1's arctangent identity with 40 terms gives π error below 2/R. Taylor polynomials through degree 80 for q (coefficients with denominator (i+2)!) and the harmonics have coefficient absolute sums below exp(6.3)<600. The omitted sums are at most 2·6.3^81/81! <10^−50. The frequency perturbation adds at most 600·4/R by differentiating coefficients and rounding adds at most 81/R. Thus product errors in coefficient sum are below 4·10^6/R including 161 rounded coefficients. Integrate exactly at rational endpoints over length at most two then round, including target scaling. These estimates imply the stated entry tolerance.

Every normalized entry has modulus below two. The permutation expansion bounds each determinant error for order d≤5 by d! d 2^(d−1)·10^−38 <10^−33. For the square designs the rounded Cramer numerators and their differences from the denominator have modulus above 10^−30 after scaling back, with signs giving weights strictly in (0,1). The denominator has the same sign as the numerator and at least its magnitude. These signs persist. For n<L the first n+1 rows of the augmented system in bin zero have determinant magnitude above 10^−30 after scaling, proving inconsistency. See the [receipt](experiments/ticks.txt) for scaled minor magnitudes.

## TIK3 · PROVED · Finite digital rule and feedback risk

Use the rational solution of the rounded matrix, then round its weights to multiples of 2^−32. No closeness of weights to the exact solution is required. Before binary rounding the absolute moment residual is ≤6·10^−38 by entry error and bounded weights. Since q≤1/2 and each cell is in a bin of length 2/L, binary rounding adds at most 2^−33/L per moment. The absolute sum of real coefficients of P is ≤1+4√2: each complex harmonic coefficient has modulus ≤1 by Cauchy on shifted diagonals of the transmitted positive matrix of trace ≤1. Thus summing over nine letters and restoring dx/2 costs less than 2·10^−8 in retained ℓ1 error for any density.

Apply [CBR2](../phase-410-causal-band-router/FINAL-MEMO.md) to the same finite rule on both the physical and nominal router before adding that residual. This avoids differentiating a discontinuous timestamp rule. In the DTR2 and CLD3 bounds on actual states replace ε by ε+10^−8 and use S=114. The gain bias remains below .005. The [exact arithmetic](checks/) yields squared orbit risk ≤.123335 with eight predictable jumps and 100000 shots against marginal minimax ≥.125. This is a conservative upper certificate, not measured degradation.

## Interface and scope

Call thin(port,tick) once per shot with zero-based chronological tick on that port, or thin(None,None) for no click. Use independent uniform 32-bit draws. Pass the resulting 100000-letter list to [decode](../phase-419-click-decoder/checks/decode.py). Tests exercise both sides of every threshold. The finest bin width is T/25. This differs from the retained common clock displacement budget T/27000. A single uniform grid aligning all boundaries could use 225 ticks. The proof does not give analog response time, independent edge jitter tolerance, temperature robustness or a real-device verdict.

## OPEN

Price independent timing errors that move clicks across cell and aperture boundaries. Can symmetric timing noise be charged at second order without a hidden bandwidth assumption?
