# Finite minimax separation with an unknown blocking function
## Record check
[Search](bibliography/), [EE2722](../phase-2722-edge-erasure/LAW.md). Reopen 2722-1 and 2722-6. No diagonalizing rotation, known intercept, local unbiasedness or oracle inversion on the collective side.

## BE2723A · CONDITIONAL · Experiment
Use N=100000 independent accepted additions and no herald frequencies. For θ in [−a,a]², a=3/20, inject the incident disk of EE2722. Use its eight translated modes and polar-normalized filtered input **before** any occupation-dependent rotation. A declared positive band B has |F−1/2|≤e=1/100000, otherwise arbitrary stationary gauge-invariant quasifree occupation. The same unknown multiplier is used throughout. Take worst expected squared Euclidean error times N over θ and this class. This includes any thermal subfamily satisfying the envelope. No calibration data supplied beyond this band promise. Separate strategies receive the entire field per accepted copy and may adapt classically. Collective storage and finite but unrestricted aperture duration as before.

## BE2723B · PROVED · Blind response
Write dθ=tr(U*LUρ). It is within e of 1/2. By EE2722C the filter error ≤2e and compressed background deviation ≤e+e² still hold. Now ||P*LU/√dθ−J/√2||≤6e by numerator error ≤2e and derivative magnitude <2 for inverse square root here. Thus the added covariance differs from JρJ*/2 in trace norm ≤10e by expansion. These bounds apply also to pure components with their own normalization. The measured planar differences cancel stationary means exactly. Double the two corrected outcomes without subtracting an intercept. Bias norm ≤20e by testing all planar unit axes. Projecting to the square can only decrease squared error.

## BE2723C · PROVED · Uniform joint variance
The pure and mixed covariance errors relative to their ideal forms are ≤δ=1/1000 in operator norm. The pure-component second moment bound V=2/3+17δ of EE2722D therefore applies to every θ after averaging with acceptance weights. Use EE2722E's weighted pointer with α=1/25. First scaled variance ≤V+α. For second readout put R=exp(1/(2αN)). The expected conditional variance contributes ≤R²V after scaling. Away from the center the conditional mean m(u) need not be flat. At zero rotation its derivative has magnitude ≤8Rδ because every ideal longitudinal mean vanishes throughout the planar disk. Its second derivative is bounded by 8R since each local Pauli norm is one and the absolute weights sum to two. Thus the even part differs from m(0) by ≤4Ru². The odd part is bounded by 8Rδ|u| for all u by the sine bound and the longitudinal errors (each at most 2δ). By symmetry their covariance vanishes. With rotation variance 1/(4αN), the scaled variance of m is at most R²(16δ²/α+3/(α²N)). The exact Gaussian mean correction is unchanged. Hence total scaled risk ≤

    4[V+α+(V+16δ²/α+3/(α²N))/(1−1/(αN))]+N(20e)² < 5.72.

## BE2723D · PROVED · Separate Fisher ceiling with biased acceptance
Fix any permissible F and disclose it. The filled-port comparison EE2722B still holds with l=1/2+e and normalization dθ, since pure mixing weights are proportional to acceptance. Within the informative flag, pulled effects divided by d₀ have form c(I+v·σ) with |v|≤1, sum c=1, and planar barycenter m of norm ≤e/(1/2−e) from U*LU. Put x=v_planar·θ, y=m·θ. Outcomes have probabilities c(1+x)/(1+y). Their Fisher trace is the variance trace of v_planar/(1+x), bounded by

    Σ c/[(1+y)(1+x)] ≤ (1−y)/[(1+y)(1−2a²)]

since (1+x)⁻¹=(1−x)/(1−x²). This proof uses densities against the trace measure for general outcomes. Thus each conditional information trace is ≤H=l(1+s)/[(1−s)(1−2a²)], s=e/(1/2−e), including the flag probability. Conditional zero-mean scores give total trace ≤NH.

## BE2723E · PROVED · Worst-case error without unbiasedness
Take independent prior densities cos²(πx/(2a))/a on the two intervals. Their joint score has mean squared norm 2π²/a² by integration. Clip any estimator to the square. Integration by parts against the prior times likelihood gives expected dot product of estimation error with joint score equal to two (boundary zero and derivative of error −I). Derivatives are justified by bounded per-shot likelihood scores from D and finite N, including adaptive kernels at fixed histories. Prior and likelihood scores are orthogonal. Cauchy–Schwarz bounds scaled worst risk below by

    4/(H+2π²/(Na²)) > 7.50.

The rational check uses π²<10. This applies even if only a single thermal multiplier is considered.

## BE2723F · PROVED · Interpretation
The two minimax risks separate at the stated budget. The collective upper bound uses no occupancy pilots. It does require a trusted narrow envelope and a coherent pointer across the trials. The bias term grows after scaling with N, so fixed-envelope asymptotic recovery does not follow. Neither finite-aperture feasibility under bandwidth limits nor the cost of locating B is resolved.

## BE2723G · NUMERICAL · Control
[Rational checks](checks/) certify margins. B–F DERIVED. Priority open.
