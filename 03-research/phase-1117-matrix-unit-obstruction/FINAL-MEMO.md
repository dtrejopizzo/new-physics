# CLOSED · A transverse estimate can fail while the aperture floor holds

## Record check

Reopen [1116-2](../phase-1116-weyl-row-filter/FINAL-MEMO.md). Its trace estimate is sufficient for the filter argument. We test necessity separately using [1110](../phase-1110-correlated-side-ports/FINAL-MEMO.md). [Search](bibliography/) incomplete. [Checks](checks/) cover finite witness identities, not the asymptotic proof.

## MUO1117A · PROVED · Admissible family

Take even m tending to infinity, D=m², M=D². Use the matrix-unit orientation from 1116. In decreasing order of λ_h=2^(−M−h) for h=1,...,M, order the tail indices lexicographically by (b,g,i) with b=1,...,D and g,i=1,...,m. Write e_gi for the output register basis and f_b for an input basis. Thus

    V_h = |e_gi⟩⟨f_b| / √D,      A=diag(λ_h).

Let U_b run through the m² orthogonal m-dimensional shift-clock unitaries, and J embed m dimensions into the output register. Set Y_h=J U_b e_i as columns of Y, X=YA. Then rank Y=m, ||Y||_HS²=M. Complete the odds matrix F on head plus register by 4λ₁ I as in [1114D](../phase-1114-relative-transverse-budget/FINAL-MEMO.md). The shifted Schur bound there holds since Σ λ_h ||Y_h||²≤2λ₁. Choose G=F(I+F)⁻¹. Its trace times log D tends to zero and the head block is scalar and independent. The positive-band construction in 1114D applies using a tail basis rotation as in 1116. In particular this orientation changes no FTS5 partial trace. The perfect-square subsequence is permitted, e.g. n=M² and δ=1/√M.

## MUO1117B · NO-GO · Untrimmed estimate

For any column map U into tail times register let Z(U) be the [1115C](../phase-1115-ordered-leakage-cancellation/FINAL-MEMO.md) Lyapunov integral with source UU*. Put α=min λ_h. Define

    T(L,R)=(Y ⊗ I) [ w ∘ (LR*) ],     w_hk=λ_h/(λ_h+λ_k).

The mask multiplies whole register blocks. Then (X ⊗ I) Z(U)=2α T(U,U). We show that the trace norm divided by 2αD is at least 1/4−o(1), rather than o(1), even for the trims below.

For every b,g take a unit right vector r_bg supported on tail (b,g,k) with register component s_k e_gk/√m there, where s_k=−1 for the first half and +1 for the second. Take unit left vectors

    l_bg = Σ_i J U_b e_i ⊗ e_gi / √m.

The right vectors have disjoint tail supports. The left vectors are orthogonal by g and the trace orthogonality of U_b. Hence the sum of the real matrix elements between corresponding vectors is bounded above by the trace norm.

At U=V each element equals

    (1/(mD)) Σ_{i,k=1}^m s_k /(1+2^(i−k)).

Indeed the right register contraction selects f_b and the left one selects precisely the corresponding g. Replacing the logistic weights by 1 for i<k, 1/2 for equality and 0 otherwise gives signed sum m²/4. The absolute error is at most 2m by geometric tails. Summing Dm elements gives ≥D(1/4−2/m).

## MUO1117C · PROVED · Stability against trims

Let U=(P ⊗ P₀)V with orthogonal projections on tail and output register. Suppose ||U−V||_HS=o(√D/log(2+D)), as for tail trims of relative cost o(1/log² D) with no register trimming. In this family no register trim is needed because ||F|| is exponentially small. The estimate below concerns this specified class only.

For T(U,U−V) the sorted threshold integral and Fourier argument of 1116C give trace norm at most C log(2+D) √(D ||Y||_HS²/M) ||U−V||_HS=o(D). This uses only the left projection contraction and the partial trace.

For T(Δ,V), Δ=U−V, estimate the witness directly. The coefficient multiplying the register vector Δ_h f_b in the b,g element has norm at most

    |Σ_{k=1}^m s_k w_{h,(b,g,k)}| / (m√D).

Indeed the contraction with l_bg takes inner products of Y_h with the orthonormal J U_b e_i, whose squared moduli sum to at most one. For fixed b,h these coefficient vectors for different g have disjoint register supports. Inside the consecutive block (b,g,·) the numerator is ≤m. Outside at integer distance d≥1 from the nearest endpoint it is ≤2^(1−d): subtract the constant 1 on the earlier side using Σ s_k=0, or bound directly on the later side, and sum the geometric series. Thus over all h the squared coefficient cost per b,g is at most (m³+4)/(m²D). Summed over b,g this is O(D). Cauchy–Schwarz bounds the witness perturbation by O(√D)||Δ||_HS=o(D). Together these two estimates prove the lower bound of B for U. The signed witness is necessary in this argument to control distant rows.

## MUO1117D · PROVED · Independent physical check

This family satisfies the head split and dilution of 1110 exactly, since the range of Y lies in the register. Consequently linear optimal source coherence contrast still requires S=Ω(M) and R=Ω(log(1/δ)). The failed estimate concerns the transverse factor before the exterior column map. It proves neither saturation of an actual payoff nor an advantage from changing orientation. The same odds spectrum and leakage columns in Weyl row orientation instead satisfy the sufficient 1116 bound at r=√D. Thus the difference in this estimate alone cannot diagnose a violation of the aperture law.

## Next decision · OPEN

Separate register-directed leakage from head-directed leakage in the payoff itself, allowing a nonzero head component that removes the independent check. The trace test above cannot by itself resolve general mixing, larger trims, slower dilution or a physical device advantage. Priority open.
