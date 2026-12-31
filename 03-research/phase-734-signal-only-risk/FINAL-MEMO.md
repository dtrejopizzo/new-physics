# CLOSED · Removing standards reverses the asymptotic mirror order

## Record check

[733-1](../phase-733-sequential-gauge/FINAL-MEMO.md) supplies the two full-rank menus. [730](../phase-730-calibrated-design-order/FINAL-MEMO.md) permits paid standards. The route scan covered signal-only calibration, reversal and calibration penalty. [Priority limits](bibliography/README.md). The binary64 angular [exploration](checks/cost.py) used 126 angles spaced by 0.05 radians after decimal quadrature. Its [output](experiments/cost.txt) suggested a reversal. The witness, allocation and regularization were selected after exploration. All claims below use the separate [certificate](checks/order.py) and [receipt](experiments/order.txt). No novelty claim.

## SOR1 · PROVED · Optimized leading order without standards

Take the second menu in SEQ3: H(0,3/8), H(1/4,3/4), H(0,3/4), H(1/2,3/4). Keep the LCD disk, a known rested transfer and independent repetitions. Compare fixed detunings 0 and 10 using reflected coordinates as in MIR1. Each trial reads one unknown signal preparation once. No references, zero command, ancillary outcomes or other settings are available. Allow arbitrary feedback among the four actions. Readout intercept d and slope η are unknown fixed constants with 0≤d≤0.001, 0.9≤η and d+η≤1.

Write A for the exact four-by-four matrix of rows (1,c_i,b_iᵀ), so p=A(d,η,ηz)ᵀ in block notation. The ideal occupations c_i+b_iᵀ z are in [0,0.17] by DRO3. The slope rows b_i are identical across the two instruments, while the center c changes. Define C as the limiting square root of N times minimax squared risk. Then

    C = sup_{d,η,z} Σ_i sqrt(p_i(1−p_i)) ||V_{3:4,i}−z V_{2,i}|| / η,    V=A⁻¹,

with one-based indices. Indeed the proof of CAD1 uses the two standards for a spanning basis and pilot, both supplied here by the four invertible signal rows. More explicitly, a pilot split evenly among these settings estimates the four coordinates by V times the empirical means and projection onto the parameter set. Its fourth moment of error is O(n⁻²) since V is fixed. The coefficient constraint for the target derivative now has the unique solution G V with G=(0,−z,I₂)/η. Thus the displayed sum is the local root cost. CAD1's interior cube score bound still applies to all feedback policies. All p_i are strictly between zero and one even at boundary parameters by positive filled-sea mass for nonzero compact captures and the upper load bound. The formula is continuous, so interior points suffice. The pilot followed by allocation proportional to local standard deviation times coefficient length, with positive slack as in CAD1, attains the limit. Squaring C gives the leading risk constant.

The resulting bounds are

    C₀ < 832,        C₁₀ > 1295,
    lim R_N,10 / R_N,0 > 2.42.

The denominator is positive by full rank and positive variances. This compares optimized risks, not a chosen estimator.

### Certificate

Use the [SEQ3 enclosure](../phase-733-sequential-gauge/FINAL-MEMO.md) with deterministic 20000-cell midpoint quadrature, Taylor orders 42 and 44 for the spectral mass and decimal precision 48. The new check recomputes the same rows and uses exact fractions after rounding. The matrix infinity error ε=1.5·10⁻⁷ bounds each row's absolute sum of errors. For rounded matrix A₀ with inverse V₀ of infinity norm n, each inverse entry differs by at most ε n²/(1−ε n) by the resolvent identity and SEQ3. Both menus here mean the same four pulses at the two detunings. The norm in each summand thus changes by at most three times this entry bound.

For the resonant upper bound, writing s=c_i+b_iᵀz, the squared noise factor p_i(1−p_i)/η² increases with d for p_i<1/2 and decreases with η since it equals d(1−d)/η²+(1−2d)s/η−s². Use d=0.001, η=0.9, s≤c₀,i+||b₀,i||+ε and the triangle inequality for the inverse columns. For the shifted lower bound take the single interior disk point z=(0.707,0.707), d=0.001 and η=0.9. Decrease each rounded s by ε and use reverse triangle inequalities. The check encloses every square root by integer square roots on a grid of 10⁻⁸.

### What changes the order

On these same four actions the known-readout comparison of ADO2 favors detuning 10. Adding the two trusted standards to both menus with each standard charged also favors 10 by CAD2. Removing them while fitting the gain and intercept from the signal alone reverses the asymptotic comparison. The change in background changes the gain column of A even though it preserves the phase columns. The measured noise alone cannot determine the ordering.

## SOR2 · PROVED · Finite constructive risk without external calibration

For 100000 shots use counts n_i=(30000,30000,30000,10000) in menu order. Let B be the last two columns of the rounded A₀, c its second column and 1 the vector of ones. Define independent proportions Y and the following fixed rule, which uses just the given nuisance ranges:

    v_i = (0.001+c_i+upper_norm(B_i)+ε)/n_i,
    M = diag(v_i)+0.0005² 1 1ᵀ+0.05² c cᵀ,
    W = (Bᵀ M⁻¹ B)⁻¹ Bᵀ M⁻¹,
    estimate = disk projection of W (Y−0.0005·1−0.95 c)/0.95.

Here upper_norm is the certified square-root upper endpoint. Undo reflection for the shifted instrument. This is a finite-budget bias and variance tradeoff. It need not be consistent as N grows at fixed regularization.

The check verifies WB=I. Before division by 0.95, trace variance is bounded by Σ_i v_i ||W_:,i||² by independence and Bernoulli variance ≤mean. The bias norm is bounded by

    max_{a,b=±1} ||W(0.0005 a 1 + 0.05 b c)|| + 0.05
      + ε sqrt(Σ_j (Σ_i |W_ji|)²).

Indeed the nuisance contribution is convex on the enlarged rectangle, the direct slope error multiplies a disk vector, and each row error changes a mean by at most ε. Add squared bias to variance, divide by 0.95² and use contraction of projection. The resulting worst risks satisfy

    R_100000,0 < 0.17715,       R_100000,10 < 0.06053.

These are two upper bounds. They do not order the optimized risks at this budget or establish a crossing time. Both beat the separate-marginal obstruction of LCD1 under the stipulated parameter box. The large asymptotic constants reflect the cost of resolving arbitrarily small changes in unknown readout. Finite estimators may instead tolerate residual bias.

## Next dependency

Find a finite comparison or construct a better self-calibrating menu. Test whether the reversal persists under continuous waveform optimization. It cannot yet be attributed to all detectors or taken as a universal uncertainty principle.
