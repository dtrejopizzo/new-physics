# CLOSED · A finite low-carrier disk protocol

## Record check

[719-1](../phase-719-finite-shot-obstruction/FINAL-MEMO.md) reopens with different spectra, carrier and aperture jets. [501](../phase-501-continuous-pauli-disk/FINAL-MEMO.md) uses four translated modes. [Priority limits](bibliography/README.md). The [exploratory grid](checks/search.py) selected a source and pulses by an idealized known-response variance proxy using binary64 midpoint quadrature, 200 cells, no seed. Its [output](experiments/search.txt) is NUMERICAL only. The carrier, controls, drift bounds, calibration design and allocation were selected after exploration. A first coarse variance envelope 0.076 failed the proposed 0.49 RMS check. Separate bounds for reference and unknown inputs below justify 0.070. No fitted data or hardware claim.

## LCD1 · PROVED · Continuous positive-energy source and marginal obstruction

Use the same unit aperture, pole, filled negative line, fresh dots and independent inputs as [718](../phase-718-ringdown-clock/FINAL-MEMO.md). Write x=t−0.6. The orbitals are

    F=exp(5ix) sin(3x)/(x√(3π)),
    G=exp(5ix) (cos(3x)−cos(5x))/(x√(2π)),

with removable values by continuity. Under unitary angular Fourier transform the real envelopes are inverse transforms of a constant 1/√6 on [−3,3] and −i sign(ω)/2 on 3<|ω|<5 respectively, before translation. Thus the orbitals are normalized and orthogonal with disjoint spectral interiors in [0,10] after modulation. A single point at zero has zero spectral mass. The sharp edges are idealizations and finite time variance is not claimed.

Use density R_z=[[1,z],[conjugate(z),1]]/2 in this basis, |z|≤1. Time density depends only on Re z and energy density is fixed. Even infinitely many independent draws of either marginal cannot distinguish ±i. Their equal prior forces worst squared complex error ≥1, attained by zero. This comparison excludes coherent preprocessing and joint records. It does not apply to arbitrary measurements in the signal plane.

## LCD2 · PROVED · Conditional finite risk certificate

Assume physical time, command gain and templates known exactly, τ=T=1. Only the filter retains memory. As in FSO2 let c'=v−c. Each v rises linearly from zero at a to one at a+1/4, stays there until b, then falls linearly to zero at b+1/4. Use (a,b)=(0,3/8),(1/4,3/4) for signal settings and (0,3/4) for gain reference. This respects amplitude one, slew four and at most 16 interior knots. Pay 20 units of zero drive between shots, so 0≤c(0)≤exp(−20) starting from rest. A readout has probability d_i+η_i p with 0≤d_i≤0.001, 0.9≤η_i≤1 and d_i+η_i≤1. They may depend on history but precede the private arm choice. No arm-specific drift is allowed.

For a rested pulse define w=c exp(−∫_t^1 c²/2), q=1−exp(−∫ c²), f=〈w,F〉, g=〈w,G〉. Occupation is

    q/2 + (|f|²+|g|²)/2 + B_j (Re z, Im z)^T,
    B_j=(Re(f conjugate(g)),−Im(f conjugate(g))).

This follows from the real kernel identity in 713. Use the two rounded overlap pairs from the [receipt](experiments/disk.txt) to form the matrix B₀ by the same formula. Its squared inverse Frobenius norm is below 75950 by [rational arithmetic](checks/disk.py). The third rounded q divided by two is r₀=0.05248579.

### Enclosure details

The solver uses c(t) as a signed sum of four ramps 4(y+exp(−y)−1) for y>0 and zero otherwise, by direct ODE substitution. With 20000 equal midpoint cells all corners are cell boundaries. On each cell |(c²)''|≤12 by FSO2. Full-cell midpoint errors for any tail sum to ≤12/(24·20000²). The half-cell at its left edge is evaluated at the midpoint of the full cell, costing at most 2/(8·20000²) by |(c²)'|≤2. Thus the attenuation error is ≤1/20000². Each orbital derivative through order two is bounded by 10^k for order k, by spectral Cauchy–Schwarz with total support length ≤6. The second derivative of w times either orbital is bounded by 29/4+30+100<138 by FSO2. Hence total overlap quadrature error ≤(1+138/24)/20000².

For reproducibility the 48-digit decimal evaluation has absolute error below 10⁻¹² before rounding the tables. Here are conservative bounds. All rational times are exact, |x|≥1/40000 and trigonometric arguments have modulus ≤3. The 24 nested pairs give Taylor degrees 49 and 48 with residual ≤3^49/49!<10⁻³⁸. The two Horner recurrences have intermediate magnitudes below 30 by the absolute exponential series. A local rounding allowance 10⁻⁴² per step covers multiplication, division and subtraction. Propagation factors are ≤9/(2i(2i−1)), below one except the last, so accumulated error is below 10⁻³⁹ before the final sine multiplication. The displayed π differs by <10⁻⁴³ (also from the alternating arctangent series for 16 atan(1/5)−4 atan(1/239), 40 terms each). Correctly rounded decimal exp and sqrt are used on bounded arguments. After division by x, orbital errors are below 10⁻³¹. Ramp errors are below 10⁻⁴³. Even allowing 10⁻³⁰ per cell in accumulated energy and 10⁻²⁴ per cell in each resulting overlap sum leaves the stated margin. Including final decimal rounding, each displayed overlap component and q has error <10⁻⁷. A nonzero initial residual changes c by at most exp(−20)<3·10⁻⁹ and w by at most twice that, hence any occupation by <2·10⁻⁸ by covariance contraction.

### All 100000 trials charged

Draw one of six arms independently each trial. For each of the two pulses give probability 0.225 each to the unknown input and a known incoherent R₀ mixture (equal random F or G). Give probability 0.05 each to source-off gain reference and source-off zero drive. This costs 100000 shots total, with expected 45000 unknown preparations. The ability to supply R₀ is a resource. No coherent external oscillator is used.

For each signal pair average the signed click divided by 0.225, positive on unknown, negative on mixture and zero elsewhere, obtaining Y. For the reference pair similarly use 0.05 and divide by r₀. Clip the reference estimate to [0.9,1], calling it H₀. Write H for the realized mean slope. The conditional means of the signal scores differ from η_i B₀ z_real by <10⁻⁶ per component using the enclosures, and that of the normalized reference differs from η_i by <10⁻⁵. The common intercept cancels.

The bounds |f|<0.101, |g|<0.071, q<0.0432 for both signal pulses follow with slack from the table. Hence the sum of unknown and mixture click probabilities is below 0.070 by adding q, (0.101+0.071)²/2, (0.101²+0.071²)/2, two intercepts and residual errors. The reference pair sum is below 0.056. Since each shot selects one arm, the conditional second moment matrix for signal scores is diagonal and bounded by (0.070/0.225) I. Centering can only decrease it in matrix order. Martingale orthogonality therefore bounds RMS Euclidean error after applying B₀ inverse to the centered averages by

    sqrt(75950 · 0.070/22500) < 0.49.

The residual mean error after inversion is below 300√2·10⁻⁶<0.001. Clipping and the analogous reference variance bound give RMS(H₀−H) ≤ sqrt(0.056/5000)/0.052 + 10⁻⁵ < 0.066. Project B₀ inverse times Y divided by H₀ onto the unit disk. The triangle inequality in mean square and H₀≥0.9 give worst risk

    ≤ ((0.49+0.001+0.066)/0.9)² < 0.39.

No independence of the slope estimator is needed. This prices readout calibration and filter waiting (at most 2100000 aperture units excluding preparation and readout overhead). The design does not price independent clock, pulse transfer or source characterization. No unit conversion to a particular device is assumed.

## Next dependency

The unrestricted signal-plane simulation of FSO1 still applies. Test a physically matched signal receiver, preparation error and gain uncertainty before claiming pillar IV. The 719 exclusion concerned different source constraints and is unchanged.
