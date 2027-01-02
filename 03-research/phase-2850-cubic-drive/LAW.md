# Explicit drive for the three-slot cubic receiver
## Record check
[Screen](bibliography/), [inverse envelope](../phase-2849-driven-compression/LAW.md), [target and price](../phase-2848-coupled-slopes/LAW.md), [raw columns](../phase-2831-loss-planes/LAW.md), [residual method](../phase-2815-drive-table/LAW.md). Reopen 2849-7 with a rounded direct drive rather than a grid of averages. At degree 16 the initial 128-cell power-sum test missed the budget (integrated bound about .00216). Trials at 160, 192, 256 and 320 cells informed the choice. Final rounding is coarser than in that scan. A cleanup run failed on an unused sea expression after removal of its π constant. Removing the unused computation restored the replay.

## CD2850A · CONDITIONAL · Controls
Keep DC2849A with one fixed-direction port B=3.5 e₃ on the aperture and adjacent guards. Use forward generator −BB*/2−J where the skew J has top-right column d, bottom-left −d* and zero diagonal blocks. The first two outputs are analyzed in the same circular basis as LP2831 with independent .8 intensity transmission. Assume the indicated couplers, blank memory and exact polynomial evaluation apart from the explicit tolerances below. The cubic in the phase name is the statistical estimator CS2848D.

## CD2850B · PROVED · Reference
The [replay](checks/control.py) computes the LP2831 padded metric from its two rational columns. For matrix entries a,b on the diagonal and c off diagonal, subtract c/a times the first raw column from the second, then divide by √a and √(b−c²/a), respectively. This differs from symmetric metric normalization by a real orthogonal matrix with positive determinant. A planar rotation gives only phases on the circular readout rows. Compare after this phase convention throughout.

Use trial backward transfer V=[X,q]. In the conjugated Legendre basis i^j P_j(2t−1) the trial q uses the normalized columns scaled by √(16/245)=√.8/3.5. Each real coefficient is truncated toward zero at scale H=2⁹⁰ by integer square roots. Since |P_j|≤1 on the interval, combined pointwise and L² errors are bounded by r=68/H. The unrounded endpoint values vanish by LP2831. The q column is a row-transfer variable, unrelated to the statistical control coefficient.

## CD2850C · PROVED · Residual test
On each aperture cell evaluate the Frobenius norm of

    [X'+qd*, q'−Xd−(49/8)q].

For any unit input, the instantaneous input-to-memory operator is contractive by energy balance. Integrating the derivative of the trial transfer times the actual memory shows that the two-row HS error is at most the integrated Frobenius residual plus (2+3.5)r. Indeed multiplication on the right by that contractive operator cannot increase the Frobenius norm. Extend q by zero on both guards and X constantly, so there are two endpoint jumps bounded by r and no guard residual. At t=1 the dark block is I. The 3.5r term prices kernel rounding. Subsequent independent attenuation only decreases the error. The proof allows arbitrary correlated guard fields since it bounds the entire response map.

## CD2850D · NUMERICAL · Construction
The [actual table](experiments/control.txt) uses M=160 intervals with x=M(1−t)−h. See the [format](experiments/). Expand the degree-33 reference by the shifted Legendre binomial identity. With scale S=H M³³ the trial q coefficients are exact Gaussian integers divided by S. Starting at X(1)=I in forward time, solve Xd=−M q_x−(49/8)q one power at a time using the constant X coefficient. Obtain the next X term from M X_x=q d*. Use floor divisions to propose the trial X of degree 17. Carry its endpoint exactly into the next interval. Round d to denominator 2²⁴, force the initial value and derivative to zero and add (3r₀−s₀)x²+(s₀−2r₀)x³ for the right-end value and local derivative discrepancies against the next segment or the exterior zero.

All claims about the result use the rounded coefficients. Check X continuity, drive value and derivative joins, terminal conditions and divisibility for the exact 49/8 term. Reconstruct both residual polynomials by convolution through degree 49. The sum of upward integer Frobenius coefficient norms bounds each cell since |x|≤1. Average the 160 bounds to integrate. The trial inverse need not be trusted.

## CD2850E · NUMERICAL · Price
The first [output](experiments/control.txt) line gives M, degree, loose power-basis peak and slew ceilings and worst cell residual in trillionths. The second gives the Legendre length and integrated residual in billionths. Including reference and jump costs the error is below 47 ppm. Conversion to Bernstein vertices gives peak below 20 and slew below 3031, since the skew block norm equals the Euclidean column norm. Integrating the Bernstein convex hull bound on the derivative gives total variation below 137.531. Each coefficient fits a signed 32-bit word. Thus the payload is 160·17·4·32=348160 bits (43520 bytes), versus 4032000 bits in DC2849. This ignores metadata and assumes exact evaluation.

## CD2850F · PROVED · Timing and paid transfer
For a common clock displacement bounded pointwise by δ=.0000005 in T units, the integrated drive difference is at most 2δ times total variation: bound each displacement by integrating the derivative norm over its enclosing radius-δ interval and exchange integrals. The drive is extended by zero. This is a timing error of the whole waveform relative to the field, not independent link errors. Charge a further 30 millionths integrated generator error and 50 millionths port L² error. GD2844D gives combined post-loss HS error below .000353425 including C, within .000365. Require repeatable distortions and separately enforce physical slew limits on the implemented waveform. CS2848's full paid risk below .002021337 and over 5.88 percent saving therefore persist under that contract.

## CD2850G · OPEN · Boundary
The 100-fold reduction in segments is not a 100-fold reduction in bandwidth. At T=2 ps the segment length is 12.5 fs while δT is only one attosecond. The uniform timing requirement is sufficient and unmeasured. Neither the exact polynomial evaluator nor arbitrary filtering is certified by the coefficient file. Next price a physical response kernel against the actual table and distinguish a constant timing offset from waveform distortion.
