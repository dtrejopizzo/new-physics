# CLOSED · A geometry-dependent endpoint
## Record check
[Screen](bibliography/). Reopen [1592 C](../phase-1592-six-controls/FINAL-MEMO.md). Keep the exogenous independent pair model of [1590](../phase-1590-drift-character/FINAL-MEMO.md) and fixed source alphabet with private index choices. A plane means the real two-dimensional image of the distinguished block in the exterior square. The nine-setting extension is post-design. Priority OPEN.

## PE1593A · PROVED · Exact erasure on any two planes
Let P,Q denote arbitrary rank-two real source plane projectors. In a common four-space L choose principal vectors so P spans p₁,p₂ and Q spans c_i p_i+s_i r_i for i=1,2. Here the four p,r vectors are orthonormal and c_i²+s_i²=1. Indeed diagonalize the two-frame overlap by singular value decomposition, normalize residuals and complete unused directions when a residual vanishes. Define J p_i=r_i, J r_i=−p_i and extend by a quarter turn on the remaining two-space. Then Jᵀ=−J and for either plane projector F,

    F+JFJᵀ=Π_L.

Choose a fresh Haar first mixer and independent relative rotation D=cos β I ± sin β J with equiprobable signs and β=min(α,π/4). This path distribution does not see the prepared settings. On traceless symmetric tensors the average conjugation H is cos²β I + sin²β R(J), self-adjoint. Each prepared tensor is a pilot (F−I/3)/8 plus a traceless signal supported in F, linear in disk coordinates. Against any such signal T in either plane,

    ⟨T,H(F−I/3)⟩=cos(2β) ⟨T,F−I/3⟩,

because T is supported in L and trace free. Thus at β=π/4 all mixed pilot and signal terms vanish. The averaged ordered Gram is unchanged by z↦−z for every choice of two preparations. By [1591 A](../phase-1591-three-drift/FINAL-MEMO.md) the entire pair density agrees on each branch, even with classical feedback and joint output measurements. Opposite unit points give worst squared disk risk at least one, attained by returning zero. This holds even for infinitely many in-plane choices. Together with 1592 the original six have exact threshold π/4, with failure at equality.

## PE1593B · PROVED · Cost near the endpoint
For 0≤α<π/4 put h=cos(2α). Against opposite points ±r, r≤1/2, the ordered inner product difference is at most 4hr/√384 by A and the pilot and unit signal norms of 1581 A. The averaged pair density is I/36 plus that Gram entry times K/20 as in 1590 D, with ||K||=10/3. Since H is contractive, individual entries have magnitude at most 5/96. Hence the same 11/576 density floor and likelihood ratio calculation in 1590 D give conditional KL at most 4h²r². For B pairs choose r=min(1/2,1/√(8Bh²)). The lower bound is min(1/8,1/(16Bh²)). No matching finite upper constant is inferred.

## PE1593C · PROVED · Nine settings work strictly beyond the endpoint
Use the three trines of 1592 C on (1,j), j=2,3,4. For a unit vector v of three coefficients summing to zero put

    A_v=Σ v_j e_j e_jᵀ,    B_v=e₁vᵀ+ve₁ᵀ

where v is embedded on coordinates 2 through 4. By the same trine averaging, weighting by v and choosing signs, the three known virtual columns are

    A_v, x A_v−y B_v, −y A_v−x B_v.

Indeed Σ v_j D_j=−A_v and Σ v_j F_j=B_v, so negate the cosine and sine averages. Let H be the symmetrized gain-weighted relative conjugation averaged over pairs. We show that no nonzero t,u can give zero H-quadratic form simultaneously for all X_v=t A_v+u B_v in a specified finite test set, even slightly beyond π/4. This does not require H positive above π/4.

Normalize t²+u²=1. First suppose the cap is π/4. For one rotation D write K=D², with sym K positive semidefinite. Let Q_D(X)=⟨X,R(D)X⟩. The eigenangles of R(D) lie in [−π/2,π/2], hence

    ||X+R(K)X||² ≤ 4 Q_D(X)

by 4cos²θ≤4cos θ in each spectral component. All norms on matrices below are Frobenius.

If |t|≥1/4 take v=(1,1,−2)/√6. Block multiplication gives tr X_v³=(t³+3tu²)Σ v_j³ of absolute value at least 1/(4√6). Compare X_v with −R(K)X_v. Both norms are at most √2. Telescoping the cubes under trace and applying Cauchy–Schwarz bounds their trace difference by 6||X_v+R(K)X_v||. Thus Q_D(X_v)≥1/3456.

If |t|<1/4 take v₁,v₂ any orthonormal basis of the zero-sum coefficient plane. For B_i=B_{v_i},

    ⟨B_i,R(K)B_i⟩=2[(e₁ᵀKe₁)(v_iᵀKv_i)+(e₁ᵀKv_i)(v_iᵀKe₁)].

The first product is nonnegative and the sum of the second products is at least −1 by orthogonality and Cauchy–Schwarz. Thus Σ||B_i+R(K)B_i||²≥4. The corresponding sum for the A_i is at most 8. In the direct sum the triangle inequality gives a norm at least 2|u|−√8|t|>1 for the two X residuals. Hence Σ Q_D(X_{v_i})≥1/4.

For cap π/4+δ truncate the three rotation angles in their real rotation blocks to ±π/4, changing D by at most δ in operator norm. Conjugation changes each quadratic form by at most 2δ||X||²≤4δ. At δ=1/16000 the first bound minus 4δ and the second minus 8δ remain strictly positive. Each bound is uniform over D for the chosen t,u case, so averaging with positive gains bounded below preserves strict positivity of the indicated form or sum.

Now compare two disk points producing identical symmetrized pair records. For the first nonzero point the coefficient vector (−r²,x,−y) annihilates its three virtual columns for every v. For the other point (x',y') the same combination gives coefficients t=−r²+xx'+yy', u=−xy'+yx'. Equality of all measured quadratic forms forces t=u=0 by the preceding test. Thus the points coincide. At zero the last two columns vanish, likewise distinguishing it from any nonzero point. Compact separation and the randomized ordered-entry estimator of 1591 A give uniform consistency, including exogenous gain products in [.81²,1]. The certified extension is small and does not locate the best nine-setting threshold or rule out other six-setting geometries.

## PE1593D · NUMERICAL · Checks
[Exact checks](checks/local.py) test principal-block complementation, coefficient signs and residual margins. [Output](experiments/local.txt). Next classify six-setting lists outside the two-plane family at the endpoint. All gates OPEN.
