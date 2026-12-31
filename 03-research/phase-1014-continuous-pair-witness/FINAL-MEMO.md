# CLOSED · An unknown pair rotation with an all-trial witness

## Record check

[1013](../phase-1013-interacting-remix-law/FINAL-MEMO.md) route 1013-2 left an exact dephasing control for one fixed pair of ports. [773](../phase-773-loss-witness/FINAL-MEMO.md) LAW1 tested a specified Bell endpoint under a thinning null. [091](../phase-091-paired-mixture-witness/FINAL-MEMO.md) GW1 bounds Gaussian fidelity. Here the angle is unknown, the classical null has unrestricted local losses, and the aperture and capture change. [Design](DESIGN.md), [sources](bibliography/), [arithmetic](checks/score.py), [receipt](experiments/score.txt). Thresholds, aperture and efficiencies selected during design. These are model predictions, not data. The Bell inequality and Gaussian fidelity criterion are prior ingredients. No priority clearance.

## CPW1 · PROVED · One family and a common continuum capture

Use the IRL4 family in vacuum with one additional specification of its previously free modes 3 and 4. Select them in the first six orthonormal Dirichlet sines on the spectral interval [1,3] in the common kernel of the four complex constraints of IRL4 (orthogonality to 1,2 and the old two rows). The kernel has dimension at least two. These choices are smooth on the closed band with zero endpoints and H¹ after zero extension, rather than requiring smooth extension across the band edges. This retains the earlier two-port ambiguity. In the map Ψ from four coefficients to time waves, every unit superposition has second time moment at most

    D=5/2+21/2+2(3π)².

Indeed the squared derivative norm is bounded by the sum for the four columns, using sine orthogonality for their derivatives and the endpoint traces. Write χ for a real window equal to one on [−140,140], falling to zero at ±150 by the IRL4 quintic on each ten-unit ramp. The aperture now has length 300 in original units. G=Ψ*χΨ ≥ (1−D/140²)I > 0.989 I. For κ=0.98 use the map of four rows

    W=√κ G⁻¹ Ψ*χ.

Then WΨ=√κ I and WW*≤κ G⁻¹ since χ²≤χ. The vacuum completion has slack greater than 0.009. On the source in question these outputs are exactly four equally attenuated copies of the corresponding orbital modes, since the remaining orthogonal input modes and auxiliary ports are vacuum and the output CAR fix the vacuum noise Gram. This is a common device independent of the unknown angle.

For a causal realization write W(s) for the four-entry kernel. Repeat the [744](../phase-744-coherent-mode-buffer/FINAL-MEMO.md) CMB1 construction with four empty memories: solve F'=WW*F^{−*}/2 pointwise backwards from F(150)=I and use K=F⁻¹W in z'=−KK*z/2+K u. Differentiation gives FF*=I−∫_s^150 WW*≥0.009 I. Thus continuation holds throughout the interval, and (Fz)'=Wu gives the terminal rows. The output u−K*z and memories conserve one-particle norm by differentiation. The bounded band and smooth ramp give bounded K and derivative by the inverse bound and the ODE. These bounds establish finite control, not engineering feasibility or a calibrated numerical slew capability.

## CPW2 · PROVED · Unknown orientation and nulls

Group left modes (1,4) and right modes (2,3), ordering left creation before right. Reordering the fermions gives coefficient matrix

    [ cos α    sin α ]
    [ sin α   −cos α ] /√2.

There is one particle on each side. Let v=(cos 2α,sin 2α), α∈[0,π/2]. For number differences in the two output eigenmodes of real Pauli directions in order Z,X, the correlation matrix before loss is M(v)=[[v₁,v₂],[v₂,−v₁]], by multiplying this coefficient matrix against the two Pauli matrices. Each local passive rotation is followed by detecting both occupations. Use their signed difference in {−1,0,1}, counting vacuum and double clicks as zero. With constant independent detector efficiency η≥0.90, the correlation matrix is V M(v), V=(κη)²≥0.777924. The alternative allows an additional absolute conditional error ≤0.002 in each product expectation, with the same underlying α and V across stages. This error is an assumption on the alternative, not inferred from the trial data.

After the pilot fix a unit vector w. On each held-out trial choose independent uniform fresh settings x,y∈{0,1} after capture and independently of source and history. Use left Z,X and right directions M(w)^T (1,±1)^T/√2 for y=0,1 respectively. Score T=(−1)^(xy) times the product. Its ideal conditional expectation is V v·w/√2 by matrix multiplication.

* Local classical null: conditional on any past, allow any common hidden variable independent of the current settings and arbitrary local stochastic outputs in [−1,1] given the local setting and hidden variable, including correlated preparation, losses and private randomness. The conditional score mean is at most 1/2 since |b₀+b₁|+|b₀−b₁|≤2 for the two right conditional means. This covers the dephased IRL4 rival under the specified mode-local channels because each string is a product of local occupation states. Communication, setting leakage or selection of retained pairs invalidates this null. No spacelike separation is established here.
* Gaussian null: allow any convex mixture of parity-invariant fermionic Gaussian states including pairing at the analyzer inputs independently of current choices, with trusted passive analyzers and ideal counts after common setting-independent loss. Absorb that loss into the state since identical thinning commutes with passive rotations and preserves Gaussian mixtures by vacuum dilation. Local number differences vanish outside joint singles. On joint singles the setting-averaged operator is a local rotation of (ZZ+XX)/(2√2), with eigenvalues ±1/√2 on two Bell vectors and zero otherwise. The positive vector has full-space fidelity ≤1/2 by GW1 after the corresponding passive basis change. Thus the mean is ≤1/(2√2). The same bound passes through passive capture of a Gaussian input. Arbitrary nonlinear detectors are not covered.

The larger bound 1/2 tests both nulls with the same statistic. An unrestricted central simulator that sees both settings can sample the joint probabilities. No such simulator is ruled out.

## CPW3 · PROVED · Paid estimation and held-out test

Use 10000 pairs each for ZZ and ZX. Let r be the two product averages. Normalize w=r/‖r‖, choosing any unit vector if zero. Estimate the original signed parameter by w₁. The chord distance to v is at most 2‖r−Vv‖/V by the triangle inequality, including the zero case. Each coordinate has expected absolute martingale fluctuation ≤0.01 and RMS fluctuation ≤0.01 by orthogonality of differences. Predictable bias adds at most 0.002 to each RMS. Thus the worst expected absolute error of w₁ is below 0.044. Neither the efficiency nor the angle is supplied to the estimator.

With probability at least 1−4 exp(−18) both coordinate fluctuations are within 0.06 by conditional Hoeffding for scores in [−1,1]. On this event v·w≥1−2(0.062/V)²: project Vv onto the measured ray, whose angle is acute since the error norm is less than V, and use cos≥1−sin² there. Hence each of the remaining 80000 conditional score means exceeds 0.54 even with the allowed bias. Reject the union null when the held-out mean exceeds 0.52. Conditional Hoeffding, including all zeros, gives

    false alarm ≤ exp(−16) < 1/8000000,
    miss ≤ 4 exp(−18)+exp(−16) < 23/120000000.

No favorable pilot is selected under either null. The score directions may depend on the full pilot history. The total is 100000 two-electron preparations, not 100000 electrons. The estimate and test use the same schedule. These statements are uniform in the continuous source parameter.

## CPW4 · NO-GO · Efficiency stress and limits

At η=0.8 even perfect alignment and κ=1 give at most 0.64/√2<1/2 in the ideal zero-assigned score. This mean criterion cannot certify a violation there. This does not exclude other outcome assignments, witnesses or trusted-loss models. Relative to the earlier two-port protocol we require four coherent memories, longer coverage, higher efficiency and independent fast local choices. The program still needs a priced test of analyzer leakage and response, a physical interaction producing the source, and a comparison to optimized matched controls. This result does not close any pillar alone.
