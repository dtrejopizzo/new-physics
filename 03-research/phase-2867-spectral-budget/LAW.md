# A spectral budget for adaptive experiments
## Record check
[Design](DESIGN.md), [screen](bibliography/), [dual probes](../phase-2866-late-energy/LAW.md), [guard](../phase-2863-guard-spectrum/LAW.md), [oracle](../phase-2864-two-guards/LAW.md), [prior](../phase-2843-guarded-comparison/LAW.md). Reopen 2866-7 with a common cost law rather than a new stencil for each degree. Nuisance slope and test costs are selected design parameters.

## SB2867A · CONDITIONAL · Resources
Keep TG2864A with arbitrary finite degree D, period four, one fixed allowed gain and pole, aligned timing, full exterior cap and at most n=100000 fresh attempts. Use zero commands to pad short protocols. Let a be the two-vector polynomial before gating. Price E as the upper bound on the expected average of ∫period |a|² at every source parameter, including adaptive choices. This is normalized squared command, not electrical energy. Frequency cap is D/(4T) before gating. No constraint on unobserved hardware is inferred from E.

## SB2867B · PROVED · Two quadratic constraints
In any real harmonic basis v of degree D, write each complex coordinate as vᵀx_i and S=Σ x_i x_i*. Let P=∫period vvᵀ and B be the Gram on [0,∞) of the basis after the gate and the common causal pole including gain. Then tr(PS) is the price and tr(BS) the delivered squared integral from zero onward. For any finite independent family of real clamped right probes f, form H from LE2866B's three derivative weights and M=∫f g vᵀ. Put Q=MᵀH⁻¹M and ε=.00013.

In fact tr(QS)≤ε². In LE2866B replace the scalar test by a complex vector of probes paired with the command. Cauchy against the single vector q in the guard and the operator norm bounds on Z,Z' give the same estimate with the sum of coordinate squared norms under the root. Maximizing over probe coefficients in this direct sum gives the displayed trace inequality. Testing coordinates separately would lose a factor two.

## SB2867C · PROVED · Exact relaxed cost
Define

    J_D(E) = min { λE + μ ε² : λ,μ≥0,  B ≤ λP + μQ }.

For E>0 this equals the maximum tr(BS) over positive S with tr(PS)≤E and tr(QS)≤ε². Indeed the maximum exists since P is positive definite. As a function of both positive budgets it is finite, nondecreasing, concave by mixing and homogeneous. A supporting plane to its hypograph at an interior budget gives a nonnegative supergradient (λ,μ), with zero intercept by homogeneity. Apply the plane to the two costs of every rank-one matrix, adding arbitrarily small positive budget slack, to obtain the matrix inequality. The converse follows by tracing. At zero energy use J=0.

A rank-one optimum exists unless zero suffices. For rank r≥2 select a nonzero Hermitian perturbation supported on its range annihilating both cost traces (r²>2 real dimensions). Both small signs are feasible, so optimality forces zero objective derivative. The perturbation is indefinite by P positivity. Move to the first singular boundary, preserving both costs and objective, and repeat. One complex coordinate thus suffices for the relaxation. This is not a realization theorem for the original nonlinear guards. The function is nondecreasing in D for fixed probes by nesting. Each valid dual pair also bounds expected average delivered cost by conditional linearity, including history-dependent commands.

## SB2867D · PROVED · From drive to observation
On [0,3] solve q'=Xd+cq backward with c=6.125, b=3.5. Passivity gives ||X||≤1. After 3 the remaining drive area is below 10⁻⁸ by GS2863B, so |q(3)| is at most that by integrating backward with nonnegative damping. The aperture HS norm before loss is at most b||d||₂/c+10⁻⁸ by exponential convolution and b²=2c. Add the exterior cap after loss. Thus the endpoint nonvacuum probability is bounded by

    m(J)=min{1,(√.8 b √J/c + .000365 + 10⁻⁸)²}.

Apply first per shot with J the actual delivered integral. This increasing concave function bounds the expected average by m(J_D(E)) by Jensen. An energy-only substitute is J≤1.000001² E by filter contraction.

## SB2867E · PROVED · Risk law
Restrict to v_visibility=.8 and bias −.32x, |x|≤R=.35. A target has label mean .48x, a standard u has mean .8u−.32x, |u|≤.8. For a revealed label the maximal information is

    I=max{.48²/(1−(.48R)²), .32²/(1−(.64+.32R)²)}.

Use the common vacuum construction of TG2864F with the per-command bound in D. Conditional on the simulated history the flag probability depends only on the selected receiver. Only a revealed label carries score, and the conditional score has zero mean. Retaining the entire simulation history including the flags and labels gives a classical experiment from which all quantum readout can be sampled: conditional on those draws the prepared residual states and subsequent instruments have no parameter dependence. Consequently score variances add even for adaptive selection. The same cosine prior integration by parts gives

    worst squared risk ≥ 1 / [π²/R² + n I m(J_D(E))].

Known receiver parameters can be granted for this lower bound. The result is uniform for the specified pole family by taking a supremum of J over that family. A different command family or coherent source queries need another score argument.

## SB2867F · NUMERICAL · Useful and vacuous regimes
The [check](checks/control.py) and [output](experiments/control.txt) give I<.237092. At E≤.065, even the energy-only estimate implies risk above .002057 for every degree. The same exclusion holds whenever J≤.065. At degree one the GS2863 weighted test gives delivered peak below .138 including gain (its polynomial bound is below .137718). Thus J for admissible controls is below 2.502·.138² by the exponential tail after 2.5. This last estimate uses the original constraints.

To test the relaxation at E=25 and nominal pole 500, use a single scalar a=11 cos^256(π(t−.5)/4). Its degree is 128 and period cost is 4·121 binom(512,256)/2^512 by exponential expansion. On the right guard |a|≤11·.855^128<10⁻⁶ since cos²(π/8)<.855. Cauchy and the weight 38 in H imply the dual probe constraint even for every clamped test. On [.45,.55], the preceding .01 interval lies on the gate plateau with |t−.5|≤.06. The nonnegative pulse there is ≥11·.74 by the quadratic cosine bound. The pole collects at least .98 of that lower value. Thus J_D(25)>6.36 for D≥128 and m saturates at one. This example tests only the relaxation. It need not meet the physical exterior cap. It proves the right probes alone can lose all improvement over the full-label bound.

## SB2867G · OPEN · Remaining cost
The certificate is sharp for two quadratic budgets only. It does not demonstrate that any receiver attains the risk lower bound or that the threshold .065 is optimal. The high-degree example concentrates inside the aperture. To control this failure use signal-specific response rather than charging every nonvacuum event as a perfectly revealed label. Test a common positive part of the two endpoint states beyond their vacuum block.
