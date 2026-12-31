# CLOSED · Matched Bayes risks on a continuous moment ensemble
## Record check
[Screen](bibliography/). Reopen [1641 C](../phase-1641-state-metric/FINAL-MEMO.md) by changing both the prior score weight and joint benchmark. Grid and displayed center selected after bounding. Priority OPEN.

## MR1642A · PROVED · Physical support
Use the [1638](../phase-1638-global-risk/FINAL-MEMO.md) raw model at t=.95, K=8, n=25000 four-slot trains. The unknown common moment M lies on the symmetric square of two complex coordinates. Let M=cI+X with 0<c≤1/4 and Frobenius norm of X at most c/2. This whole ball is physical.

Indeed extend M by zero on the antisymmetric line and form the real symmetric matrix T with entries tr(M σ_i⊗σ_j), using identity and the three Pauli matrices in that order. Exchange symmetry gives symmetry. Pauli orthogonality gives ||T(X)||_F=2||X||_F and injectivity. The swap identity 2 Swap=Σ σ_i⊗σ_i (direct basis multiplication) gives T₀₀=Σ_{i>0} T_ii. The symmetric projector (I+Swap)/2 gives T(cI)=diag(3c,c,c,c). Thus T is positive semidefinite and T₀₀≤4c≤1.

At fixed T₀₀ and spatial trace, every such matrix is a convex combination of rank-one matrices or zero. For rank k≥2 the symmetric perturbations within its range have dimension k(k+1)/2>2. Choose a nonzero one preserving both constraints. It is traceless and indefinite. The line through T hits a lower rank positive endpoint in each direction by positivity on its range and bounded trace. Interpolate and iterate. Each rank-one term is T₀₀ times the outer product of (1,u) with itself for a real unit three-vector u. The projector (I+u·σ)/2 has a unit spinor z and its tensor square realizes that normalized term. Use the convex weights times T₀₀ and put remaining probability at z=0. Both disk constraints hold. This construction can be made measurable by choosing the first nonzero projection of a coordinate basis vector onto each perturbation space and fixing spinor phase by the first nonzero coordinate. The averaged train law depends only on M.

## MR1642B · PROVED · Matched weighted identity
Use real orthonormal Frobenius coordinates, W diagonal with three ones and six twos. Choose s=c/20 and X=s W^(1/2) Y where Y is standard nine-dimensional normal conditioned on ||Y||≤7. The support lies in A since 98s²≤c²/4. Draw M once, then redraw the source independently per train conditional on M. Both receivers know the same distribution. Write
    k(Y)=1−exp((||Y||²−49)/2),   V=E||X||².
For smooth h, E[X_j h]=s² W_jj E[k ∂_j h] in X coordinates. Indeed k times the density vanishes on the boundary and differentiates to −X_j times the density divided by s² W_jj. Hence V=15s² E k. The ratio E(1−k) is at most (7/3)^9 exp(−20) by bounding the normalizing integral below on radius three. Let v be the lower bound using the degree-60 positive Taylor sum for exp(20), as in the check.

For passive risk condition on global vacuum of the normalized noise register. Let S be the full data score at M. For estimation error e=estimate−M, differentiating the likelihood times the error in the identity gives
    E ⟨e,s² k W S−X⟩ = V.
One may project to the radius-four ball first. On this compact interior support the affine conditional probabilities have bounded log derivatives on nonzero outcomes, with null-impossible outcomes identically zero. Feedback settings are fixed given the observed past. This justifies integration with a common null record measure. Since E[S|M]=0, Cauchy gives conditional Bayes risk at least
    V²/(V+s⁴ E[k² ||W S||²]).
This holds for arbitrary biased estimators. The prior enters as the actual unknown displacement, rather than a separate fixed-weight derivative penalty.

## MR1642C · PROVED · Raw budget transfer
All normalized cell radii of 1641 A are ≤α=c+7s: diagonals have perturbation at most 7s and off-diagonal complex entries have the same bound after the Frobenius factor. With g=726/3125, the mean cap in 1641 B is at most
    C=15+(9c²/4+73s²/4)/(1−α²)−g(1−α)²/(1+α).
Indeed the quadratic coefficients on the diagonals sum to 9/4 and each variance is ≤s². Four adjacent real coordinates have coefficient one and two outer coordinates coefficient two, all with variance ≤2s². Cross terms vanish by symmetry. Bound each remaining denominator by the common radial minimum. Using k²≤1, conditional score additivity, and the vacuum probability from 1638, the unconditional passive Bayes risk is at least
    L=(1−16nr) v²/(v+s⁴ n t⁸ C/128),
by monotonicity in V. Here r is the normalized noise occupation bound of 1638 A.

Let U be the unscaled raw mean-square upper bound of 1638 A (divide its displayed U by n). The ideal stored joint report after subtracting its known offset is conditionally unbiased. Shrink this estimate toward cI with weight V₀/(U+V₀) on the estimate, V₀=15s². Conditional centering removes the cross term and V≤V₀, so joint Bayes risk is at most J=UV₀/(U+V₀). This comparison uses the same prior and unchanged thermal line. It makes no unbiasedness demand on the passive competitor.

## MR1642D · NUMERICAL · Scale
[Exact enclosures](experiments/local.txt). At c=.16, s=.008, J≤.000952104431 and L≥.000952129498. The certified difference is at least .000000025067. At c=.20 the comparison overlaps. The distribution is continuous in all nine moment coordinates but concentrated, with center-only risk at most .00096. This is neither a full-body minimax verdict nor a macroscopic advantage. It assumes known channel, ideal joint charge-sector readout and one fixed passive network within each train, allowing classical feedback between trains. Next test whether the metric gap survives unknown calibration parameters when both receivers must learn them from the same finite budget. Hardware, priority and all gates remain OPEN.
