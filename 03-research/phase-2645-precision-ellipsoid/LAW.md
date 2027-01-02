# Local precision from a third, correlated input
## Record check
[Screen](bibliography/), [PT2644](../phase-2644-peak-tomography/LAW.md), [PT2638](../phase-2638-packet-tangents/LAW.md). Reopen 2644-6 with a local information region rather than comparing upper bounds. Priority open.

## PE2645A · CONDITIONAL · Access and metric
Use the PT2644 continuous incident packet qubit at its Bloch center. Retain all four words, setting labels and independent copies. Passive designs may choose any complex basis on the fixed optimal Paper 02 plane per shot. Augmented designs may additionally use PT2644's third mode z controlling the opposite-angle mixer, with arbitrary angle and azimuth. Only two occupations are read. The extra captured mode and nonlinear operation are explicit resources. No claim about arbitrary passive planes.

The sector probabilities for zero, one and two counts are 1−N+J, m=N−2J and J. They are identical across all settings. Write F₀ for their Fisher matrix Σ ∇p ∇pᵀ/p. Compare the additional information inside the one-count sector in units of the best passive directional information there. This metric is fixed before optimizing the augmented design. A common local displacement and reference cost are treated in E.

## PE2645B · PROVED · Exact region
Use column Bloch parameter r, passive imbalance vector b=(X,Ysign,Z) and controlled vector c=(Z,h Re U,h Im U), in PT2644 notation. Here h=1−2e for an independent reversal probability e of the signed hopping, 0≤e≤1/2. Every unit direction n is attainable as imbalance nᵀb by passive mixing or nᵀc by setting the polar angle to twice the hopping angle and choosing its azimuth. The two singleton probabilities are (m±nᵀb)/2 or (m±nᵀc)/2. Conditional on one count write s=b/m and v=c/m with Jacobians S,V at the center. D verifies m>0, both vector norms below one and S invertible. The Fisher chain rule here follows by splitting log probabilities into sector and conditional factors whose cross term has zero expectation.

Define H_s=I−ssᵀ and H_v=I−vvᵀ. A passive shot adds

    m Sᵀ n nᵀ S / (nᵀ H_s n)

to F₀. Put L=√m H_s^(−1/2) S. In normalized coordinates C=L^(−ᵀ)(F−F₀)L^−1 this is aaᵀ for a=H_s^(1/2)n/√(nᵀH_s n), ranging over the whole unit sphere. Thus recorded passive mixtures give precisely all positive semidefinite C of trace one by spectral decomposition. In particular the passive maximum of the smallest eigenvalue is 1/3. The same upper bound applies to sequential choices with recorded history by conditional score orthogonality.

Controlled shots instead give aaᵀ with a=H_s^(1/2) Bᵀ n/√(nᵀH_v n), B=V S^−1. Their vectors form the image of the unit sphere under T=H_s^(1/2) Bᵀ H_v^(−1/2). Their squared semiaxes are the generalized eigenvalues of G=B H_s Bᵀ relative to H_v. The complete augmented region is the convex hull of both sets of outer products. This uses only observed classical data.

## PE2645C · PROVED · Optimal balanced design
Let λ be the largest squared semiaxis. D verifies exactly one above one for h=1 and 0.8. In fact this holds for all 0<h≤1. The first controlled component is passive Z, so (H_v−G)₁₁=0. Its off-diagonal row scales by h, and is nonzero at one by the negative determinant. Its lower block equals (1−h²)I plus h² times the positive lower block at one. Schur elimination proves the inertia. At h=0 no extension survives.

In left principal coordinates every attainable C satisfies tr(diag(1/λ,1,1) C)≤1. For passive vectors this follows from unit length and for controlled vectors by the singular-value decomposition since the remaining squared semiaxes are at most one. Consequently

    max λ_min(C) = γ = λ/(1+2λ).

For equality choose the long controlled axis with fraction γ/λ and the two perpendicular passive axes with fraction γ each. This realizes C=γI. Equality forces this matrix by positivity and the strictly positive dual weight. Compared with the isotropic passive optimum, the full unnormalized Fisher matrix increases by (γ−1/3)LᵀL, positive definite. This is not domination of every anisotropic passive matrix. Along the long axis the conditional directional optimum improves by factor λ.

## PE2645D · NUMERICAL · Certificate
[Replay](checks/), [output](experiments/control.txt). The controlled imbalance at the old binary peak already gives normalized trace in (1.02825,1.02826). With azimuth and angle optimized,

    h=1     1.030076 < λ < 1.030077,   0.3366094 < γ < 0.3366096
    h=0.8   1.017905 < λ < 1.017906,   0.3352993 < γ < 0.3352995.

The replay uses the inflated PT2644 graph. Each affine imbalance f yields row ∇f−f∇m/m, equal to m times the conditional derivative. Solve for controlled rows in the passive basis by determinants, avoiding matrix square roots. Check positivity of the lower block at one, negative determinant at the lower bracket and all positive leading minors at the upper. The label “coherence” in the output is h, a classical sign reliability. A 10 percent reversal probability gives 0.8. These percentages concern the extra conditional Fisher term only.

## PE2645E · PROVED · Paid local comparison
Suppose signal and reference are programmed at Bloch coordinates b₀+δ and b₀ with unknown common b₀, both near zero. Estimate displacement δ at b₀=δ=0. In this comparison only those two types of trials carry the unknown common shift, with no external calibration of b₀. For any schedule the efficient information for δ is at most one quarter of the average full setting matrix per shot. Indeed along any direction u choose nuisance derivative −u/2. Signal and reference then have derivatives ±u/2. Minimizing over nuisance derivatives cannot increase this information. Balanced signal and reference within each setting attains the bound since opposite scores make this choice orthogonal to all common shifts. With unknown additional common response perturbations the same cancellation occurs. Thus for the paid frontier use C=L^(−ᵀ)(4F_eff−F₀)L^−1. All upper inequalities for positive dual weights persist and the achieving designs remain balanced.

For fixed settings with frequencies t_j and four-word Jacobians D_j, use the count-frequency differences signal minus reference. At the nominal center their mean derivatives are D_j and covariance is 4(diag p_j−p_j p_jᵀ)/(N t_j) for balanced allocations. Weight by t_j D_jᵀ diag(1/p_j) and premultiply the sum by the inverse of Σ t_j D_jᵀ diag(1/p_j)D_j. Since columns sum to zero this attains the inverse paid Fisher matrix at the center. For the balanced optimal design the latter is nonsingular. Unknown slopes can be learned asymptotically with growing o(N) pilot copies at known small signed coordinate offsets about the same reference by affine differencing. For design selection estimate b/m and c/m and derivatives with the three coordinate settings in each family, then refit at the selected settings on independent pilot batches. Invertibility and the isolated top singular direction give convergence of the design (the transverse basis can be chosen continuously in a local chart). Slutsky gives the same limiting covariance in the local Gaussian limit. No finite-budget claim for this adaptive optimization.

## PE2645F · NO-GO · Scope
If h=0 the controlled conditional derivative and offset reduce to the Z coordinate scaled by n₁. Its Fisher contribution is bounded by passive Z because x²/(1−x²s_Z²) increases on [0,1]. Thus complete randomization removes any balanced gain. Even at h=1 a passive mixer on all three captured inputs can change the sector probabilities and lies outside the fixed-plane comparison. A universal passive ceiling does not follow.
