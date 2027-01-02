# Exchange inside the capture aperture
## Record check
[EB2670](../phase-2670-exchange-budget/LAW.md), [CR2669](../phase-2669-complex-rival/LAW.md), [SQ2668](../phase-2668-sea-quadrature/LAW.md), [GS](bibliography/). Reopen 2670-5 with simultaneous hopping and capture. Priority open.

## OE2671A · CONDITIONAL · Interface
Keep EB2670's half-filled reset, taper, disk, common capture port and bounds. The permitted signal couplings are exactly those synthesized for the real contractions in EB2670A with exchange switched off. Now grant both arms a concurrent Hamiltonian ℏJ(t)σ_x with |J|,|J′|≤1, zero endpoints and no post-capture hold. This changes the effective rows, so signal restriction refers to the programmed undriven receiver. Compare the unchanged sea design. Count immediately at 512. No cross-talk other than the explicit Markov equation. Exact simulation is at known response. The calibrated test separately learns affine slopes and offsets.

## OE2671B · PROVED · Transfer comparison
Let k be the real two-vector in SQ2668C. The homogeneous generator is −kkᵀ/2−iJσ_x. Its propagator is contractive by differentiation of squared norm. The map from initial levels and input field to levels at any time is a coisometry since the row Gram solves G′=HG+GH*+kkᵀ with G(initial)=I and H the generator. Compare a tent on the last h units with applying its unitary after undriven capture. In that interval assume ||k||≤K. Each terminal homogeneous transfer differs from its dissipation-free counterpart by ≤hK²/2 by variation of constants. The two dissipation-free transfers agree from the start of the interval. Thus earlier inputs contribute operator norm error ≤hK². On the late field interval the two kernels differ pointwise by ≤2K, giving ≤2√h K in operator norm. Combined error is at most hK²+2√h K by the triangle inequality.

For the two signal pairs of CR2669B the tail bound in CR2669C gives K²≤4·2·64(h/256)²/(510²−64)² for h=1,2, including the inverse transfer factor. Thus the combined error is below r₁=0.0000008 and r₂=0.0000025 respectively: use (2+√h K)²<5 and the checked inequalities. The earlier trial bound r₁=0.0000005 failed this sufficient test and was discarded. No waveform truncation is assumed.

A row perturbation r changes an occupation projection by at most 2r by CAR norm and telescoping. Products of two occupation or vacancy projections therefore change by at most 4r. Each word intercept changes by ≤4r and each coordinate slope by ≤9r: the signed injection derivative is a difference of two normalized-packet unnormalized addition functionals divided by the common success probability ≥1−10⁻¹⁰, by spectral decomposition of the unit-coordinate incident derivative. These bounds also hold after real output rotation.

## OE2671C · PROVED · One-unit simulation
Take a unit-duration tent of height 1/2, area 1/4, s=sin(1/2)≥23/48. First consider its post-capture surrogate. Let e=16/50000 and d=2/50000 as in EB2670D. For each desired setting use label probabilities 0.94 on that setting and 0.06 on the other. Apply the routing in EB2670D to the target with slopes divided by 0.99 and unchanged intercepts. With L the positive-word slope matrix, the required coefficient rows have absolute sum at most

    b=(0.16+2e)/[0.99(0.8s−2d)].

The secondary component is ≤(e/0.99+bd)/(0.8s) by multiplying by L. Twice these respective bounds fit the two label probabilities. The consumed mass per output is at most b(91/300+e)<0.13−e. Thus the routing is legal. Mix with a 1 percent independent draw from the central sea law p. The resulting exact surrogate kernel has every entry above 0.00129.

Apply this kernel to the actual overlapped captures. For each output w let e_w and f_w be the desired minus obtained intercept and two-component slope. By B their absolute component bounds are 16r₁ and 36r₁ respectively. Let μ_k+M_k θ be the actual count difference mean in setting k. The partial-angle intercept is retained because the two pre-mixer populations can differ. Its slope matrix differs from 1.6s I by at most 4d+36r₁ in maximum column sum by B and EB2670D. Therefore add to the kernel for label k and count difference t the correction

    e_w + (f_w M⁻¹)_k (t−μ_k)/q_k,

where q_k is the label probability. This sums to zero over outputs and corrects the affine error exactly. To bound the partial-angle intercept, the untapered ideal central covariance is scalar and CR2669C bounds the off and increment entry errors separately by 1/50000 even in the rotated basis. Thus |μ_k|≤4/50000+8r₁<0.01. The corrected entries remain nonnegative by F. This is a stochastic simulation on the entire continuous disk.

## OE2671D · PROVED · Paid readout
Instead use a two-unit tent of area π/4 inside the aperture. Its peak and slew are π/4. The actual difference slopes have symmetric part ≥1.598 I by CR2669C and the two-word derivative perturbation in B. The fitted intercept absorbs any static drift from overlap. Repeating CR2669E with the new floor gives RMS below 0.0183 within 100000 attempts, including signed standards and retries. No exact kernel knowledge is needed for this estimator.

## OE2671E · NO-GO · Small total action
For arbitrary concurrent schedules of integrated absolute hopping A, variation of constants against the undriven dynamics bounds row error by A: integrate the driven propagator times −iJσ_x times the undriven input-to-level coisometry, extended by zero on future inputs. Without exchange all signal word slopes vanish by EB2670D. The minimum ideal word probability is at least 19/300: minimize the joint formula at t=u=0.8, use the single-word bound there and vacancy 1/4+(t+u−tu)/12≥1/4. Thus all concurrent signal coordinate scores are bounded by 9A/(19/300−e−4A) when the denominator is positive. For A≤0.005 this is below (0.16−e)/(0.13+e), ruling out one-copy simulation by conditional score averaging. The sufficient action 0.25 in C is not claimed minimal.

## OE2671F · NUMERICAL · Controls
[Checks](checks/), [output](experiments/control.txt). The test includes a conservative extra d in the last score numerator. Both tail bounds, routing slack, corrections and paid risk pass. No hardware calibration or absolute time conversion follows.
