# CLOSED · Variance instead of worst count and a six-mode latency window

## Record check

Reopen [1164-2](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md) and [1163-2](../phase-1163-message-basis-law/FINAL-MEMO.md). Use their trace normalization, fixed arrays with r Slater auxiliaries and one-way Alice-first controls. [Checks](checks/) and [screen](bibliography/).

## SVL1165A · PROVED · Linear variance budget

In 1164B put Q_i=P_i−(D−1)I/D. Each has squared Hilbert–Schmidt norm c=(D−1)/D. Let F be the one-body projection onto the r occupied auxiliary output orbitals before counting. Center the matrix statistic as

    B_S=Σ_i (1_{i in S}−F_ii) Q_i.

Its pairing Σ Tr B_S Δ_S remains ≥1/[D(D+1)] because all patterns have the same size and ΣΔ_S=0. We claim

    Σ w_S ||B_S||²_HS ≤ (r+4)c.

The weights w_S are the count law of a mixture of pure states consisting of the common determinant on F wedged with a normalized two-particle vector on its orthogonal complement G. For a real diagonal one-body X the centered second-quantized observable dΓ(X)−Tr(FX) acts on each such vector in two orthogonal sectors. Within the fully occupied F sector it acts as dΓ(GXG) on two particles (write G also for its projector). The reverse off-diagonal block trying to fill F vanishes. In the one-hole sector removing orbital f from an orthonormal basis of F creates GXf on the remaining pair. Different holes are orthogonal and exterior creation has norm at most the vector norm. This costs at most Tr(FX²) in squared norm. The within-sector squared norm is at most twice the expectation of dΓ(GX²G), by (A+B)²≤2(A²+B²) on the two legs and (GXG)²≤GX²G.

Apply this to each real coordinate of Q_i in a Hilbert–Schmidt orthonormal Hermitian basis, taking X diagonal with that coordinate at output i. The sum of X² is cI. The two costs sum to at most rc+4c, proving the claim also for countable ports by bounded one-body operators at fixed particle number.

A traceless Hermitian D by D matrix has operator norm squared ≤c times squared Hilbert–Schmidt norm by Cauchy–Schwarz on the other eigenvalues. Weighted Cauchy–Schwarz with 1164B now gives

    δ ≥ ab / [(D²−1)² (r+4)].

Take the larger of this and the 1164 bound. Both are convex decreasing in r, so the maximum also holds at mean supply after disclosing the random supply. For D=2 this gives γ=1/[48(r+4)], recovering 1/192 at zero and improving every positive r. Approaching deficit ε therefore requires mean supply at least 1/(48ε)−4. This does not show sufficiency or a positive limit as r diverges.

## SVL1165B · CONDITIONAL · Storage model and achievable contrast

Assume D=2 and vacuum attenuation. Alice completes a local POVM. Bob's register must wait time τ before receipt of the message, suffering independent flagged erasure with survival s and otherwise dephasing in a fixed Pauli Z basis with real visibility v in [0,1]. No protected encoding, pre-message processing, other shared resources or access to the noise environment. Alice alone sees no parameter. Compare with an instantaneous fixed global mixer. Normalize central trace by 4p²t².

The three-symbol Pauli construction of 1163C uses the X,Y,Z tail directions separately. Each contributes one third of the ideal trace. The matched Bob eigenprojectors pulled back through dephasing have their traceless parts multiplied by v,v,1 respectively. The head register is tracial and so is each selected tail diagonal since each Pauli is unitary. Thus central probabilities stay fixed and the corresponding derivatives scale by those multipliers. This gives exactly

    L = s(1+2v²)/3.

The same L is a lower bound using [1162B](../phase-1162-one-way-disk-optimum/FINAL-MEMO.md) tetrahedral rows and Bob axes matched to the contracted directions since each unit tetrahedral direction has squared contracted norm (1+2v²)/3.

For any allowed one-way protocol disclose the channel branch in the decomposition v identity + (1−v) complete Z dephasing. In the latter branch Bob could have measured Z before Alice and simulated any later measurement by classical processing of its result and her message. Hence [1163A](../phase-1163-message-basis-law/FINAL-MEMO.md) at m=1 applies. Convexity by flag disclosure gives the upper bound

    U = s(2+3v)/5.

These are bounds on the optimum. The lower protocol need not optimize at long delay.

## SVL1165C · CONDITIONAL · Certified delay windows

Under the assumed laws s=exp(−τ/T_loss), v=exp(−τ/T₂), a sufficient condition for beating every instantaneous fixed array of mean Slater budget r is

    τ (1/T_loss + 4/(3T₂)) < 1/[48(r+4)],

by exp(−x)≥1−x and A. With no erasure the exact crossing of L with the proved fixed upper is τ/T₂=−log(1−3γ/2)/2. This is a guarantee boundary, not the physical optimum. For r=0, τ/T₂≤39/10000 suffices. Conversely if v≤1/60 then U≤41/100 < 16/39, the achieved fixed fraction of [1161](../phase-1161-crossed-passive-disk/FINAL-MEMO.md). Thus τ≥T₂ log 60 rules out an advantage even without erasure in this model.

For the six-mode sharp-sea aperture of 1164C with p=1/2, ε≤10⁻¹², r=0, s=1 and τ/T₂≤39/10000 the short-delay separation survives. Use the Pauli protocol's complex score of 1162B multiplied by the corresponding visibility v,v,1 on each branch. Vacuum second moment is p²L and both diagonal mean derivatives are p²tL by the same phase sum. Repeating 1164C gives a normalized trace lower bound

    [p²L(1−ε)−2ε]² / [p²(p²L+ε)],

which exceeds 191/192+ε/p² by the exact check using L≥1−4τ/(3T₂). All scores are bounded by one. The guarantee presumes trusted controls and is not a measured speed in seconds. The long-delay comparison above is for vacuum residuals.

## Next decision · OPEN

Can the supply dependence be removed by exploiting higher count correlations, or is there a fixed-array sequence approaching equality? Separately, optimize the dephased one-way measurement between the certified windows. Physical T₂, loss, switching and calibration remain unverified. Priority pending.
