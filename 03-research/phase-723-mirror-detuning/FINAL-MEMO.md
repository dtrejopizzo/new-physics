# CLOSED · Same signal contrast, different sea noise

## Record check

[722-1](../phase-722-phase-contrast-optimum/FINAL-MEMO.md) reopens under a statistical loss. [720](../phase-720-low-carrier-disk/FINAL-MEMO.md) supplies the source, control pulses and quadrature bounds. Searches for mirror detuning, reflected detuning and carrier reflection found no previous matched protocol. [Search limits](bibliography/README.md). The mirror pair, four-arm estimator, Taylor degree and numerical thresholds were selected during analysis. The first quadratic cosine estimate was too loose for the comparison. [Check](checks/mirror.py), [receipt](experiments/mirror.txt). No priority or hardware feasibility assertion.

## MIR1 · PROVED · Reflection at the carrier

For a real capture magnitude w and mode w exp(iωt), the LCD1 overlaps at 10−ω are complex conjugates of those at ω up to a common phase. This follows by factoring exp(5i(t−0.6)) from both orbitals. Thus reflecting z to its conjugate preserves the full excess probability. In contrast, for the sharp filled sea the background is

    b(ω)=∫_{−∞}^{−ω} |ŵ(ν)|² dν,

by translation in unitary angular frequency. For a nonzero compact w this is strictly decreasing because the transform is entire and cannot vanish on an interval. For 0≤ω<5 the higher mirror lowers the background. When both click probabilities stay below one half this increases the conditional Fisher matrix in reflected coordinates since the gradient is unchanged and Bernoulli variance decreases. This does not imply Blackwell dominance or a nuisance-adjusted Fisher ordering.

Use the two signal pulses of LCD2, the same pole, calibrated control transfer, fresh inputs and dots, idle time 20 and readout drift. Compare constant detunings 0 and 10 with common allowed cap 10. Both receive the same upper budget, with different actual use. The detuning is assumed settled throughout each aperture. There is no switch inside a shot. For the rested pulses, b(0)−b(10)>0.0194 by MIR2 below. The initial filter residual changes any probability by less than 2·10⁻⁸ as in LCD2. The high-detuning click probability is at most 0.029−0.0194+0.0066+0.001=0.0172. The low-detuning one is below 0.037. At fixed nuisance and matched history the probability difference exceeds 0.0174 since η≥0.9. Thus the ratio of low to high Bernoulli variances exceeds (1+0.0174/0.0172)·0.963>1.93. This bounds the Fisher multiplier on each informative input at fixed nuisance. The two disk coordinates are compared after the known reflection.

## MIR2 · PROVED · Certified spectral mass

Write N₀=20000. The [program](checks/mirror.py) reuses the LCD2 midpoint construction and computes moments M_l of its positive discrete weights at cell centers. For K=10 the finite sum

    (1/(2π)) Σ_{n even, 0≤n≤14} (−1)^(n/2) K^(n+1)/(n+1)!
                 × Σ_{j=0}^n (−1)^j binom(n,j) M_j M_(n−j)

bounds the discrete Fourier mass on [0,K] from below by expanding cos(ν(t−s)). The degree-14 polynomial is a global lower bound by integrating the alternating bounds twice repeatedly from cos x≤1 and using evenness. The mass equals that on [−K,0]. The receipt includes K=7,8,9 for diagnostics. Only K=10 is used.

For each frequency through 10, the unnormalized Fourier amplitude error is at most (1+138/24)/N₀² by the LCD2 midpoint argument with exp(iνt) replacing the orbital. Both amplitudes are at most one. Integrated power error after division by 2π is below 10⁻⁶. The 48-digit moment accumulation contributes less than 10⁻²⁰ per moment by the LCD2 ramp and attenuation bounds, since all added powers have magnitude at most one and fewer than 20001 additions are used. The sum of absolute polynomial coefficients before division by 2π is below 10 exp(20)<10¹⁰ by the binomial theorem. Even allowing 10⁻²⁰ additional error for final decimal operations, the mass error is below 0.00001. Both discrete lower bounds exceed 0.01945, proving MIR1's bound. The extra third pulse in the arithmetic is inherited from LCD2 and receives no trials here.

## MIR3 · PROVED · Strict finite risk separation for a common estimator

Give each of the two pulses crossed with unknown and incoherent R₀ input probability 1/4 privately on every shot. Use exactly 100000 independent arm draws with the predictable nuisance model of LCD2. This charges every reference trial. The gain interval [0.9,1] is assumed calibrated beforehand. Use its midpoint m=0.95 rather than a separate gain estimate. For each pulse average four times signed clicks (unknown positive, reference negative, otherwise zero). Call this two-vector Y. Apply B₀ inverse from LCD2, divide by m, project to the unit disk and conjugate for detuning 10. This is the same estimator in reflected coordinates. It differs from the six-arm protocol of 720.

**Upper bound at 10.** The checks enclose the rested zero-detuning R₀ occupations between 0.0276 and 0.0289 and the response row norms below 0.0065 using rounded coefficients, hence between 0.0275 and 0.029 and below 0.0066 including numerical and residual errors. The sum of the two click probabilities per pulse at 10 is below 0.028 by MIR2 and the intercept bound. Conditional second moments of the signed scores are therefore ≤4·0.028 on each diagonal with zero off-diagonals. The inverse matrix has squared Frobenius norm between 75940 and 75950. Martingale centering as in LCD2 bounds the RMS noise after inversion by sqrt(75950·0.028/25000)<0.292. The average realized slope differs from m by at most 0.05, while inversion of the mean approximation error contributes less than 0.001 by LCD2. Projection is contractive. Thus worst squared error is below ((0.292+0.051)/0.95)²<0.131.

**Lower bound at 0.** Fix z=0, η=1, d=0. First take exact filter reset so the scores are independent and centered, since the two inputs coincide. Let X be the unprojected estimate and V its expected squared norm. The covariance of each score has diagonal 8 times the respective occupation and zero off-diagonals. Thus

    75940·0.055/(25000 m²) ≤ V ≤ 75950·0.060/(25000 m²).

Each independent centered summand of X has norm ≤D=4·300/(100000 m). Expanding the fourth moment leaves the single-index terms bounded by D²V and the paired terms bounded by 3V² (each cross inner product squared is at most the product of squared norms). Since (x−1)₊≤x²/4 for x≥0, the projected risk at zero is at least V−(3V²+D²V)/4. Restore actual memory by coupling with the same arms and uniforms until the first different click. The mismatch probability is ≤100000·2·10⁻⁸=0.002. At zero projected loss lies in [0,1], so subtracting 0.002 still leaves risk above 0.15 by the rational check.

The bounds compare worst risks of these specified estimators. They do not lower-bound the optimized resonant risk, establish a matched signal-plane advantage, or certify laboratory timing. In particular an unknown disk is required throughout the design but the lower bound can use its center.

## Next dependency

Test whether the same physical phase budget can implement a signal-plane benchmark with comparable sea suppression. A robust comparison needs detuning response uncertainty and the cost of producing the reference mixture.
