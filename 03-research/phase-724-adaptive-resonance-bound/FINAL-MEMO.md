# CLOSED · Adaptive two-pulse comparison with a calibrated readout

## Record check

[723-1](../phase-723-mirror-detuning/FINAL-MEMO.md) compares one estimator. Here the resonant allocation and inference rule are free within the same two signal pulses. Searches on van Trees and Bayes risk include earlier schedule information work in phase 449. [Search limits](bibliography/README.md). The directional prior bound, calibration tolerances and rounding margins were chosen during analysis. An initial 0.161 noise RMS check failed. The final [rational check](checks/adaptive.py) uses 0.166 and extends MIR2 quadrature. [Receipt](experiments/adaptive.txt). No priority claim.

## ARB1 · PROVED · Resonant lower bound with feedback

Use the two LCD2 signal pulses and all physical assumptions of MIR3, including idle time 20, arbitrary predictable drift and at most N=100000 shots. For this comparison grant both receivers predictable calibration displays for the current slope and intercept, with absolute errors at most 0.0002 and 0.000002 respectively. The displays may simply be constants for a stable readout. Their acquisition is outside N. Each shot may measure either pulse on a fresh unknown disk input or use an independent parameter-free control preparation with the same equipment. No coherent input transformation or extra observed output. The physical transfer is known. Risk is worst expected squared complex error over the unit disk and permitted nuisance and display sequences.

Fix η=0.9, d=0.001 and exact constant displays. At a given history the actual resonant probability has the form p=p₀+0.9 B z in real disk coordinates. By [LCD2](../phase-720-low-carrier-disk/FINAL-MEMO.md) and the receipt, the zero-coordinate occupation is in [0.0275,0.029], ||B||≤0.0065 and

    |B e₁|≤0.00292,   |B e₂|≤0.00576,
    e₁=(7,−4)/√65,     e₂=(4,7)/√65.

The arithmetic tests the rounded rows with slack 0.00001. Quadrature and residual errors change a row by less than 0.000001 by differencing opposite unit coordinates. Hence p₀≥0.0257, p≥0.0198, 1−p≥0.963. For r=||z||,

    1/p ≤ (1 + 0.00585 r / 0.0198)/0.0257.

Use prior density 3(1−r²)²/π in the disk. Direct polar integration gives E r²=1/4, E r≤1/2 and prior directional score variance 12 in either unit direction (score −4 e·z/(1−r²)). For any estimator projected onto the disk, integrate the derivative along e of the joint density times e·(estimate−z). The boundary term vanishes and the estimator at fixed transcript has zero derivative. Thus the product of directional error with joint log-density derivative has expectation one. This holds conditionally on independent policy random seeds by finite transcript summation. Unbounded estimators cannot improve on their projections.

The joint score is the prior score plus conditionally centered increments, mutually orthogonal in mean square given z for the data terms. Choices at a fixed transcript contribute no derivative. Blanks add zero information. The conditional directional Fisher contribution for an unknown preparation is 0.81 (B e)²/[p(1−p)]. Cauchy–Schwarz and summing the two orthogonal losses therefore give

    risk ≥ Σ_{h in {0.00292,0.00576}} 1/(12+K h²) > 0.030,
    K=100000·0.81(1+0.00585/(2·0.0198))/(0.963·0.0257).

This allows biased estimators, arbitrary feedback allocations and early stopping by padding.

## ARB2 · PROVED · Shifted upper bound for the same display class

Use constant detuning 10, 50000 shots per pulse, all on unknown inputs. The mirror law uses coordinates (Re z,−Im z). At the disk center the ideal occupation vector is approximated by h=(0.007257,0.009132). The response matrix in reflected coordinates is approximated by B₀ of LCD2.

To check h, use the [MIR2](../phase-723-mirror-detuning/FINAL-MEMO.md) positive midpoint weights and their moment formula, now through degrees 42 and 44. Successive integrations of the elementary cosine bounds give lower and upper polynomials respectively. Both finite sums are within 10⁻⁸ of the listed subtractions 0.02034734 and 0.01950567. The same absolute coefficient sum bound 10 exp(20) holds at either degree. The 48-digit moment rounding allowance 10⁻²⁰ and the integrated power error below 10⁻⁶ still apply. More explicitly the quadrature amplitude error is below 1.7·10⁻⁸, hence integrated power error below 6·10⁻⁸. Rounded base occupations differ by less than 10⁻⁷ from the rested ones (component errors below 10⁻⁷ and overlap magnitudes below 0.11). Subtracting the spectral masses gives h to within 0.000001 including initial residuals. Adding the response row error gives

    |occupation_j − h_j − (B₀ z_reflected)_j| ≤ 0.000002.

The actual occupations are bounded above by u₁=0.0138, u₂=0.0157 using row norms below 0.0065.

For each click Y subtract the displayed intercept and divide by displayed slope. Average separately per pulse, subtract h, apply B₀ inverse, reflect back and project onto the disk. The conditional scalar bias before inversion relative to the rounded affine model is bounded by

    b=(0.000002+0.0002·0.016)/0.899 + 0.000002.

The conditional variance is at most (0.001+0.9 u_j)/0.899² since (0.001+η u_j)/(η−0.0002)² decreases for η≥0.9. Let w_j denote squared column norms of B₀ inverse. Martingale centering gives total noise mean square after inversion at most

    Σ_j w_j (0.001+0.9 u_j)/(50000·0.899²) < 0.166².

The norm of the accumulated bias is at most √(2Σ w_j) b <0.0032. No independence between drift and earlier clicks is needed. Projection and the RMS triangle inequality give worst risk below 0.1692² < 0.029.

## Scope and next dependency

These disjoint bounds compare optimized risks for the two fixed pulse menus at 0 and 10, since the shifted optimum is no worse than the exhibited strategy. The gap is small and applies under the specified knowledge of the readout. The experiment differs from MIR3, which spent shots on references with much less prior calibration. No conclusion follows for arbitrary resonant waveforms, for unknown display errors outside tolerance, or for the cost of producing the calibration displays. Test a common in-budget calibration schedule or enlarge the resonant control class before a hardware verdict.
