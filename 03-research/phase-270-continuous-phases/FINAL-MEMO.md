# CLOSED · Two unknown phases with real receiver nuisance

## Record check

[269-1](../phase-269-reference-probe/FINAL-MEMO.md) reopens with continuous phase imprinting. Use [OCR2–3](../phase-268-coherent-record/FINAL-MEMO.md), [AXR2](../phase-267-axis-record/FINAL-MEMO.md) and [ERP2](../phase-269-reference-probe/FINAL-MEMO.md). Compare [cross tangents](../../02-foundations/CROSS-TANGENTS.md). [Search](bibliography/). Priority OPEN.

## Task

Before the symmetric receiver insert diag(exp(iθ_j)), j=0,1,2. Work at θ=0 in the plane Σθ_j=0 with Euclidean metric in radians. One fresh probe per attempt, one phase use, no processing between plate and fixed receiver. Only the qubit survives on pass, plus a retained reference if allowed. Failure carries no phase information. Unknown stationary pass probability m and real contrasts c=(2P,2Q,K) independent of θ. Assume trusted preparations and measurements, no PMX2 setting biases. Compare the trace of classical Fisher information after projecting phase scores off nuisance scores. It measures summed local sensitivity in orthonormal phase coordinates, not inverse covariance or a global risk.

A continuum realization of the input family uses any three normalized smooth energy packets with disjoint compact supports above the Fermi level. Multiplication by a phase constant on each support acts exactly as the plate on their span (smooth interpolation in gaps). The uniform probe has unchanged energy density. The two independent relative phases are encoded in interband coherence. The reference labels can be orthogonal states of a separate fixed-charge register. This embedding presumes coherent access to the packet code and the specified channel. It establishes neither finite-time capture nor access to a purification of an arbitrary unknown electron. Time marginals need not coincide.

## CPH1 · PROVED · Sharp unassisted trace

Write C=max |c_ij| with 0<C<1. Per pass every unassisted input and arbitrary single-output POVM give trace at most 2C², attained by the best edge. For a POVM write each effect as weight times I+n·σ with |n|≤1, weights summing to one (use half the trace measure for continuous outcomes).

Its density is 1+C l, where l is expectation of a Hermitian contraction on the phase-coded input: dividing the Bloch vector by C still maps every state into the unit ball by OCR2. For any unit phase direction the diagonal generator has spectral range ≤√2 by Cauchy, hence variance ≤1/2 by centering at the midrange. The commutator derivative by centered Cauchy satisfies |∂l|²≤2(1−l²). Taking the steepest direction gives the same gradient norm bound. Therefore the trace is at most 2C² times the weighted mean of (1−l²)/(1+C l), at most one for that mean since Σ weight·l=0 and (1−l²)/(1+C l)≤1−C l. Projection cannot increase it. Equal amplitudes on a maximizing edge at the zero crossing of its real or imaginary quadrature, measured on the corresponding Pauli, attain the bound with zero contrast score. Choosing the edge may require prior knowledge. The upper bound allows even that knowledge. Adaptive classical histories obey the summed bound by conditional score centering. No collective output measurement is allowed.

## CPH2 · PROVED · A nuisance-orthogonal joint measurement

Use ERP1's uniform purification and controlled Pauli decoder. The decoded reference has entries c_ab exp(i(θ_a−θ_b))/3 with c_aa=1 by the same block identity. Let H be the projector onto the uniform vector. Apply H±i(I−H) with equal allocation, recording the choice, then read label i. At zero both signs give

    p_i=1/3+2(2c_jk−s_i)/27,   s_i=c_ij+c_ik,   {i,j,k}={0,1,2}.

Indeed off-diagonal row products have real part 2/9−(δia+δib)/3 and imaginary part ±(δia−δib)/3. Thus gradients are opposite, up to sign

    g_i=(2/9)[c_ij(e_i−e_j)+c_ik(e_i−e_k)].

All real nuisance derivatives are equal across signs. The phase scores are therefore orthogonal to them, including the herald score.

For positive probabilities the efficient matrix per pass is Σ g_i g_iᵀ/p_i. It has full rank on the plane for positive contrasts since the gradients are rows of a scaled connected weighted Laplacian. With mean contrast c̄, trace is at least 8c̄²/3: apply Cauchy to Σ g_i·(e_i−1/3·1)=4c̄/3 using Σ p_i ||e_i−1/3·1||²=2/3. At equal positive contrasts the matrix is 4C²/3 times the plane identity. Such channels exist by ERP1's controlled Choi reduction to the correlation matrix with constant off-diagonal C. Thus the explicit assisted trace exceeds the optimal unassisted trace by a factor 4/3 there. This is an achieved ratio, without an assisted optimality claim.

## CPH3 · CONDITIONAL · CAT2 accounting

Of 100000 independent attempts use 49000 per decoder sign and 667,667,666 for separate contrast calibration with OCR1 pair probes at quadrature extrema. Their signed means are c_ab cos(θ_a−θ_b), so phase derivatives vanish at zero and each adds positive diagonal nuisance information m n_ab/(1−c_ab²). All flags inform m. This gives a nonsingular local joint information matrix without using unknown settings in the measurement. Calibration does not provide a uniform error guarantee outside the local model.

At m=.51 the [check](checks/phase.py) uses the rational contrast brackets of ERP2, lower bounds on gradient squares and upper bounds on probabilities. The [receipt](experiments/phase.txt) gives assisted trace above 91660 versus unassisted below 90110 even with all attempts devoted to sensing, a ratio above 1.017. Initial integer rounding targets failed the joint check and were relaxed before registration. These are expected Fisher quantities including erasures, not measured errors. Neither arbitrary complex phase drift nor reference hardware costs are priced.

## OPEN

Can the contrast calibration yield a finite-sample estimator with a certified two-parameter risk advantage under phase drift? Unknown static phase offsets can be confounded with the plate unless pilots bypass it.
