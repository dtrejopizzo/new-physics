# Two questions on one transition
## Record check
[Design](DESIGN.md), [screen](bibliography/), [EC1828A–B](../phase-1828-entropy-curvature/CURVATURE.md), [IP1911A–B](../phase-1911-inclusion-profile/LAW.md), [LS1912A–C](../phase-1912-logarithmic-sharpness/LAW.md). The two tasks below optimize over the same class of classical records separately.

## SQ1913A · PROVED · Alignment on any von Neumann type
Let N⊂M be unital with faithful normal state s and a projection P in N in the centralizer of s. Write U_φ=1−P+exp(iφ)P and α_φ for its inner conjugation. Assume a centered Hermitian normal pair ℓ=(ℓ₁,ℓ₂) transforming by planar rotation under α (choose the orientation of the second axis), with −s≤ℓ₁≤s. Then s+θ·ℓ is a state throughout the real unit disk by rotation. Work on either algebra. One POVM is chosen before the coordinate question. For a finite effect list E_j let p_j=s(E_j), v_j=ℓ(E_j) and skip null outcomes. Its center Fisher matrix is Σ v_j v_jᵀ/p_j. Its two sign contrasts are Σ |v_ji| for i=1,2. For general outcomes use the integrals of score products and absolute scores against the reference law. Scores have Euclidean norm at most one by disk positivity. Finite partitions approximate these quantities simultaneously by binning the two bounded scores into cells of vanishing diameter.

For each j choose an angle rotating v_j onto the first axis. Replace the effect by its rotated half and another half rotated by π more. This gives a POVM because each sum is the original diagonal compression P E_j P+(1−P)E_j(1−P), and the compressions sum to identity. Probabilities are halved and scores become ±‖v_j‖/p_j on axis one. Therefore

    Tr F ≤ W,       Σ ‖v_j‖ ≤ T,

where W is single-axis SLD information and T=‖ℓ₁‖ is the predual norm. Indeed the aligned record has these scalar Fisher and absolute-score values. The first scalar optimum follows from EC1828B by the SLD spectral record. The second follows by taking the positive and negative supports of the Hermitian functional, or by maximizing over self-adjoint contractions. These are mathematical comparisons of POVMs, not rotations conditioned on a future outcome.

## SQ1913B · PROVED · Preparation and exact attainable regions
Let C_i be the bounded self-adjoint symmetric logarithmic derivatives of EC1828B. They rotate as a pair up to orientation by uniqueness and invariance of s. Their diagonal blocks vanish by the π rotation. The quarter turn multiplies the two off-diagonal blocks by opposite imaginary units. Consequently

    C₁²=C₂²,   C₁C₂+C₂C₁=0,   Var_s(C_i)=W.

The mean vanishes by centering. For W>0 the commutator is nonzero since its squared modulus is 4 C₁⁴. The real preparation covariance is W times the identity. For every direction the spectral record of its SLD attains W in that direction, so A forces zero transverse information. Mixing such records with logged choices and an uninformative record realizes exactly

    F positive semidefinite,   Tr F ≤ W.

Indeed use the eigenvectors of the target matrix with probabilities equal to the eigenvalues divided by W. Thus the best minimum directional Fisher information is W/2, achieved by a single POVM with two logged axes. The separate-question sum is 2W, the shared sum W and the incompatibility deficit W. This conclusion holds also for zero W by triviality. Equality of the minimum requires F=(W/2)I.

The contrast vector lies in the positive quadrant of the disk of radius T by the triangle inequality applied to componentwise absolute values. Conversely rotate the optimal scalar sign record onto any direction in that quadrant. Its total projected absolute score equals T, hence all its nonzero vectors are collinear by A. This gives the entire arc and dilution gives the disk. For equiprobable signs of states s±rℓ_i, 0<r≤1, the success rate for question i is (1+r times its contrast)/2 by the classical likelihood rule. Best worst-question success is (1+rT/√2)/2, attained on the bisector. The separate success is (1+rT)/2. At T=1 this recovers the Pauli deficit. Neither region asserts simultaneous achievement of the two separate task optima by the same POVM.

## SQ1913C · PROVED · Sharp restriction loss with zero sign penalty
Apply B to LS1912 with P the projection on site 0 tensored with hidden identity. It commutes with both sign blocks. Take the real star tangent and its quarter turn, using orientation as in A. They are nonzero on both algebras. The two directions share the same sample and the same reference. Write W_M,W_N for the single-coordinate values and D for the one-coordinate curvature drop. By symmetry the summed curvature drop is 2D. The loss in optimal shared Fisher trace is W_M−W_N, and the loss in the best minimum direction is half that difference. Thus along the sequence both have order

    D log(W_M/D)

by LS1912B and IP1911B. The restriction loss is distinct from the incompatibility deficit within either algebra, which is already W on that algebra. The total shortfall from separate full access to shared restricted access is exactly (W_M−W_N)+W_M.

In contrast the tangent density in LS1912 is the visible tangent tensored with the maximally mixed sign, even though the reference is correlated. Partial trace preserves this tangent's trace norm exactly. Thus both contrast regions agree and the optimized delayed sign success has zero restriction loss for every radius. The same conclusions hold on the single fixed type III inclusion of LS1912C using the direct sum of site-zero projections. The active block weight multiplies tangent norms on both sides equally, and spectator slicing and constant lifts preserve all attainable statistics. This rules out any vanishing upper modulus from the optimized sign drop alone to shared Fisher drop. The construction requires the rotation symmetry and classical output. It does not show a logarithmic cost caused by incompatibility alone.

## SQ1913D · NUMERICAL · Control
[Exact script](checks/control.py), [output](experiments/control.txt). A tracial qubit checks the two regions on rational axes. The hidden-sign midpoint uses the exact LS1912 formula. No device data or independent novelty certification.
