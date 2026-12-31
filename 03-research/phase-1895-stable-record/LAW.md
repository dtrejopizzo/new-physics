# Stability of the shared-record separation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BR1894A–D](../phase-1894-boundary-record/LAW.md), [CS1891A](../phase-1891-compressed-spectrum/LAW.md). Reopen 1894-1 and 1894-4 with approximate rather than exact spectral saturation.

## ST1895A · PROVED · Projected generators
Keep the faithful compressed-parent assumptions, fixed distinct interior frequencies and matched populations of BR1894A. Use its phases and notation. Require l_i≥l₀>0 for all n observed slots. Put δ=1−Σ l_i², R=JCJ, and |a|₂=||aΩ||. Let T_i be the joint Fourier component of R at (−ξ_i,h_i) for the common and intrinsic modular actions. This is a contraction in the algebra: average against the conjugate character on growing squares. The implementing unitaries commute, and the scalar averages converge boundedly to the point indicator in the joint spectral theorem. Any ultraweak cluster point therefore acts on Ω as the desired projection and is unique by separation. The adjoint gives the opposite component. Write T=Σ(T_i+T_i*).

Let w_i be as in SF1893A. Since J reverses the two frequencies, the squared norms of T_iΩ,T_i*Ω are y_i w_i,x_i w_i respectively. Moreover

    |T_i−l_i E_i|₂² = y_i(w_i−l_i²),
    |T_i*−l_i E_i*|₂² = x_i(w_i−l_i²).

Indeed ⟨ζ,E_iΩ⟩=f_i and its contributing vector is J T_i*Ω=exp(h_i/2) T_iΩ. The adjoint identity uses the opposite exponent. Thus |R−T|₂≤√δ and |I−R²|₂≤√δ by contraction and ||RΩ||²≥1−δ.

For any intrinsic eigenoperator B of log ratio h, |aB|₂≤exp(−h/2)||B|| |a|₂ since BΩ=exp(−h/2) J B* J Ω. Set L=Σ 2 cosh(h_i/2). Expanding R²−T²=R(R−T)+(R−T)T yields

    |I−T²|₂ ≤ (2+L)√δ.

The pair separation argument of BR1894A also separates repeated same-sign indices by strict convexity up to the midpoint. Projection onto a cross frequency therefore bounds every |{T_i^±,T_j^±}|₂ by (2+L)√δ for i≠j, with either adjoint choice. Replacing T_i T_j by l_i l_j E_i E_j costs at most (exp(h_j/2)+1)√δ by replacing the left factor first. Consequently

    |{E_i^±,E_j^±}|₂ ≤ (4+L+exp(h_i/2)+exp(h_j/2)) √δ / l₀².

No operator norm estimate is used.

## ST1895B · PROVED · Operational tasks
Let θ_i be the Hermitian functional represented by J(T_i+T_i*)Ω. It is the signed pair of frequency components of φ. The commutant representative has norm at most two, so D±θ_i/2 are states (the component has zero mean). This common scaling ensures positivity even off the boundary. Use equal priors per question. For a decision contraction A normalize the resulting bias by f_i, obtaining θ_i(A)/(2 f_i). This normalization agrees with BR1894 at equality. In particular A=X_i gives exactly one by spectral selection.

For arbitrary a the normalized functional differs from

    a ↦ [D(X_i a)+D(a X_i)]/2

by at most √δ ||a|| /l₀. Indeed for B=T_i+T_i* the eigenoperator identities give θ_i(a)=√(x_i y_i)[D(Ba)+D(aB)] by modular KMS on each term. Now |B−l_i X_i|₂²=w_i−l_i²≤δ by orthogonality in the common frequency. Schwarz on both sides gives the stated bound.

## ST1895C · PROVED · Uniform decision limit
Fix b≥0 of Euclidean norm one. As δ tends to zero the unrestricted support of weighted normalized biases on one shared record converges uniformly over these parents to the finite optimum BR1894D. The limsup for exactly calibrated contractions η_i X_i is at most one.

Here are details avoiding any assumed faithfulness of a limiting state. For an arbitrary sequence with δ→0, pass to a subsequence with convergent l_i and all word moments in the finitely many E_i and their adjoints convergent. When proving the upper bound include near-optimal sign effects M_s in those words (randomized answers reduce to sign effects as in BR1894B). Boundedness gives diagonal extraction. Take the GNS representation of the limiting positive moment functional, equivalently restrict an ultralimit state on the product to the generated algebra. Denote its vector by Ω₀ and state by D∞.

For every bounded word W including effects the limiting identity is

    D∞(E_i W)=exp(h_i) D∞(W E_i),

with inverse ratio for adjoints. Indeed replace l_i E_i by T_i on each side using A and apply modular KMS before passing to the limit. Thus right multiplication by each E_i on word vectors is bounded: the bound in A follows also by replacing E_i on the right by T_i/l_i before taking limits, with error ≤||W||√δ/l₀. Consequently the zero vector relations of A persist after right multiplication by arbitrary active words. On the closed span K of active words applied to Ω₀ the left generators therefore obey the exact canonical anticommutation relations. K reduces the active generators. Their state is the product density D₀ of BR1894B by the limiting cyclic identities on matrix units. Thus K identifies with the Hilbert–Schmidt space of that matrix factor with vector √D₀.

Compress each limiting effect to K. It commutes there with right multiplication by active words: these bounded right actions on the full word space commute with all left actions, preserve K, and their adjoints preserve K as well. For the last assertion the cyclic identity gives the adjoint of right multiplication by E_i as exp(−h_i) times right multiplication by E_i* (move the rightmost E_i to the front). Thus compressed effects are left matrix effects summing to identity. By B they reproduce the limiting objectives exactly. This proves the unrestricted upper bound and, since calibration equations compress as well, the calibrated upper bound.

For the reverse unrestricted inequality start with any optimal finite effects F_s. Express √F_s as fixed polynomials in the canonical generators and evaluate them as B_s in the sequence. Put Q=Σ B_s*B_s. For τ>0 use effects

    (Q+τI)^(−1/2) B_s*B_s (Q+τI)^(−1/2)

and assign the positive leftover to one outcome. For fixed τ continuous functional calculus passes in moments by uniform polynomial approximation on a common bounded interval. On K the limiting Q is identity. Hence the resulting support tends to the chosen optimum as τ decreases to zero after the sequence limit. Applying this subsequence argument to any putative violating sequence proves uniformity.

## ST1895D · PROVED · Persistent strict gap and its scope
If b has at least two positive entries, write V>1 for BR1894D. For all sufficiently small δ the unrestricted support exceeds the calibrated support by at least (V−1)/2 by C. This is an existence threshold at fixed frequencies and amplitude floor. A does not supply an explicit threshold for C. Exact calibration may impose costs on small sectors. No convergence from below of calibrated support is claimed. The tasks concern isolated frequency questions supplied after recording, not estimation of simultaneous sharp electron coordinates.
