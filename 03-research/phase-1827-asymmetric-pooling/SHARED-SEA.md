# Full-window risk on a shared thermal train

## Record check

[Design](DESIGN.md), routes 237–238, [IB–IC](THERMAL-LOADER.md), [HZ](MIXED-STORAGE.md), [folding in 1446](../phase-1446-calibrated-train/FINAL-MEMO.md), [thermal kernels in 172](../phase-172-thermal-output/FINAL-MEMO.md), [search](bibliography/). Reopen IB by dropping field resets. The period and taper were selected after analysis. Period 10 failed the sufficient .001 transfer test. Priority OPEN.

## AP1827ID · PROVED · Correlations across entire apertures

Use half norm distance of states. For gauge-invariant quasifree states of contractions A,B it is bounded by ||A−B||₁. Here is a direct proof. In finite dimension differentiate along the segment on each effect, expanding the direction in rank-one eigenprojections. For a unit vector v the derivative in direction vv* is the difference of expectations with v occupied and empty, in product with the current compressed state on its orthogonal complement. Indeed on normal ordered monomials in an adapted basis only a determinant containing both the v row and column contributes, and differentiation takes exactly their cofactor. Unbalanced words vanish. This polynomial identity needs no physical extrapolation outside the segment. The derivative per unit direction has magnitude at most one. Integrate and pass to all finite compressions by density of local CAR algebras and trace norm contraction.

Use eight uncoupled chiral lines each shared over n windows [jP,jP+1], time in units T. The common thermal multiplier is (1+exp ω)⁻¹ in dimensionless angular frequency (k_B Θ=ℏ/T). Off the diagonal its kernel for lag s>0 is i/(2 sinh πs) with inverse transform exp(−iωs)/(2π). Indeed shift the Fourier integral of the derivative down by 2πi. Vertical edges vanish by exponential decay, the sole double pole at −iπ has leading coefficient one, giving (1−exp(−2πs)) times the unnormalized derivative transform equal to −2πs exp(−πs) by clockwise residues. Divide by 2πis.

Between slots k periods apart expand the kernel into exponentials i exp(−(2m+1)πs), m≥0. Each is rank one with trace norm at most exp(−(2m+1)π(kP−1)) by factoring from the nearest endpoints and bounding both remaining L² norms by one. Deleting off-slot blocks therefore costs at most

    D = 16 n q^(P−1) / [(1−q^(2(P−1)))(1−q^P)],   q=1/20 > exp(−π).

This counts both directions. The resulting block diagonal quasifree state is a product across slots. No finite detector rank enters this estimate.

## AP1827IE · CONDITIONAL · Positive-energy train and adaptive comparison

Keep IB's disk inputs, five ports, mandatory .8 transmission, independent comparison rules and HZ storage. Use P=12 and Δ=T. Receivers access only the unit windows, with no line feedback or access to discarded fields. Allow the independent strategy arbitrary temporal rows there, classical adaptation across pairs and joint within-pair measurement. Internal hardware resets are assumed. The field is never reset.

Take the normalized unit-window taper g=C sin^24(πt) extended by zero, h=g exp(−1024it). The 24th weak derivative of g has norm at most (24π)^24 by endpoint vanishing and Fourier series. Hence the norm outside [512,1536] for h is ≤τ=(76/512)^24. Replace h by a band packet f with orthonormal P-translates as follows. In unitary angular Fourier coordinates fold into fibers spaced 2π/P. Their squared norm is P/(2π) almost everywhere by orthogonality of time translates (the Fourier coefficients are the translate inner products divided by cell length). Delete outside-band coordinates then restore the old norm radially, using a fixed allowed coordinate on zero retained fibers. This preserves the fold and costs ≤2τ in L² by the reverse triangle inequality. No time compactness of f is presumed.

Prepare the product of n logical pairs on the eight f translates per slot by swapping with occupied source registers carrying the disk states, discarding the displaced field modes in the registers. This specifies an ideal global preparation, not an online local injector. Compare with swaps onto h translates. A swap of register mode a with packet v is implemented by 1−2n((a−v)/√2), the second quantization of the corresponding reflection. The norm difference of two such unitaries is at most √2||f−h||: the difference of the underlying rank-one projections has eigenvalues ±sin(angle), so its number lift has the same norm, and the sine is bounded by the distance between unit representatives. Telescoping costs at most 8n·4τ in half state distance, also on an infinite sea by the CAR norm bound.

For the h swaps all preparation acts inside the windows. Thus ID applies before these swaps, by contractivity with independent source registers. In the resulting product experiment the matched h rows carry exactly the signal, and the independent converse of IB applies to the whole local window complement. Adaptive protocols are single channels of the entire input. Total variation of their records changes by at most D+32nτ. Project every estimate to the disk, so squared loss is bounded by four. Uniformly in the parameter the scaled risk moves by at most 4n(D+32nτ)<.001. Consequently HZ achieves below 3.94 while independent minimax exceeds 3.97. This argument includes possible use of field correlations as memory by the independent receiver.

Use IC at resonance 1024ℏ/T. Since C²=2^48/binom(48,24)<9, Fourier coefficient absolute sum gives bounds 3, 3·76 and 3·76² on the first three envelope orders starting at zero. Substitution in IC gives command below 15 and slew below 3000 in its units with pole time .01T. The [rational check](checks/shared_sea.py) and [receipt](experiments/shared_sea.txt) also price both distance errors. The period includes unused guard time and assumes readout and reset fit after 2.001T. This is neither a necessary spacing nor a hardware calibration.

OPEN. At zero temperature the exponential estimate fails. Determine whether the independent converse survives long-range sea memory without making the guard time grow impractically. The prepared packet swaps, carrier and HZ slew also need physical implementation.
