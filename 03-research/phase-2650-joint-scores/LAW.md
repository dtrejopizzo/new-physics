# One two-bit experiment with unknown packet coordinates
## Record check
[Screen](bibliography/), [CS2649](../phase-2649-score-compression/LAW.md), [SC2648](../phase-2648-sector-ceiling/LAW.md). Reopen 2649-1 with the full packet ball and a single common setting. Priority open.

## JS2650A · CONDITIONAL · Model
Keep CS2649's three captured modes, η=4/5, ideal number-preserving sector rotations, independent copies and no added modes. Prepare incident Bloch vector r=(X,Y,Z) on the Paper 02 packet span. The target Y is the population difference in the original Pauli partner basis. X and Z are unknown unless stated otherwise. Use all four reports. The passive comparator may read all three occupations after any passive orbital basis change, including randomized across-shot schedules. Compare local unbiased precision at the center. Stronger nonlinear controls on the two-bit arm remain an explicit resource.

## JS2650B · PROVED · Design and estimator
Construct the two sector trial operators of CS2649B–D for the derivative combination Y+0.0008 X (coefficients on derivatives, no change of estimand). Use the same middle-root grouping with the empty and full sectors. This defines one fixed physical setting. Its probability column is p+Dr where D has four rows and three columns from the same projectors evaluated against all three derivatives. D here denotes the response, not the Paper 02 covariance difference.

Let J=Dᵀ diag(1/p) D. For positive definite J the estimate J⁻¹ Dᵀ diag(1/p)(observed frequencies−p) is unbiased across the packet ball and has covariance J⁻¹/N at zero by multinomial covariance and zero column sums of D. It need not belong to the ball. This proves both injectivity and local attainability. For the scalar Y with X,Z unknown the efficient information is 1/(J⁻¹)yy. To avoid interval cancellation first eliminate Z:

    a=Jxx−Jxz²/Jzz, b=Jxy−Jxz Jyz/Jzz, c=Jyy−Jyz²/Jzz.
    I_eff = c−b²/a.

This follows by completing squares in the Y score residual against both nuisance scores.

## JS2650C · PROVED · Joint comparisons
CS2649 bounds every passive design by 0.177414 in the Y direction even with X,Z known. Unknown coordinates cannot raise this bound. D certifies efficient Y information above 0.178182 with both unknown, a relative increase exceeding 0.43 percent. For ||r||≤0.001 the same strict ordering holds for local precision: an affine probability p_i+D_i r on the whole ball obeys ||D_i||≤p_i by positivity. Thus the full information dominates its center value divided by 1.001 and is bounded above by its center value divided by 0.999. Minimize quadratic forms over nuisance coefficients for the efficient bound. The passive upper bound holds uniformly over choices at each point.

For a genuinely two-coordinate loss take X fixed at zero, Y and Z unknown. At the center, use the Y,Z submatrix of J and weight the Z variance by 1/200 relative to Y. D certifies attainable N times weighted variance below 5.6332. Every passive locally unbiased joint estimate has N times weighted variance at least

    1/0.177414 + (1/200)/0.629 > 5.6332

by separate scalar oracle bounds (SC2648 gives Qzz<0.629). This is a positive but deliberately Y-heavy loss selected after inspecting the response. It is not an equal-weight or all-directions comparison.

## JS2650D · NUMERICAL · Certified intervals
[Check](checks/), [output](experiments/control.txt). Extend CS2649's interval projectors to all derivative matrices. The trial direction search was exploratory; the selected setting is checked directly. At zero:

    0.17818277 < I_eff < 0.17818306
    37221 < (J⁻¹)xx < 37286,    (J⁻¹)zz < 407
    5.63313 < weighted Y,Z coefficient < 5.63316.

The unmodified Y setting gives I_eff below 0.177296 by successive elimination, so its scalar comparison did not suffice. A separate fault model replaces each active record by an independent uniform word with known probability 0.001. Substituting 0.999p+0.001/4 and 0.999D still gives I_eff>0.177845 against ideal passive access. This is readout corruption only.

## JS2650E · PROVED · Reference and trial counts
With signal at b+δ and reference at b, both unknown near zero, use equal allocation and the same linear map on the difference of frequencies. Its covariance at the common center is 4J⁻¹/N and its mean is δ. The passive directional bound per paid copy divides by four by CS2649E. The Y,Z weighted comparison likewise multiplies both variance coefficients by four for common shifts confined to that plane. At N=100000, including 50000 references, the simultaneous three-coordinate linear estimator has Y standard deviation below 0.015. This assumes known response slopes and ideal source offsets. No finite-budget learning of the apparatus is included.

## JS2650F · NO-GO · Conditioning
The same paid experiment has X variance at least 4·37221/100000>1.48 for every locally unbiased joint estimator at the center. Indeed the block Fisher matrix for displacement and common shift has blocks J/2,J/2,J per total trial, so eliminating the shift leaves J/4. Thus even unit root mean squared precision on X fails for locally unbiased estimates with this fixed schedule. A clipped or biased estimator is outside this statement. This rules out interpreting the Y advantage as stable isotropic tomography. Changing settings remains a distinct option.
