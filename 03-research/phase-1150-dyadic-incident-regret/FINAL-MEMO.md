# CLOSED · Local incident regret on dyadic register groups

## Record check

Reopen [1149-2](../phase-1149-quiet-column-absorption/FINAL-MEMO.md). Retain the expansion and incident estimate of [1148B–C](../phase-1148-incident-score-cancellation/FINAL-MEMO.md), and the contraction and rank arguments of [1146](../phase-1146-fourth-direction-frontier/FINAL-MEMO.md) and [1147](../phase-1147-register-exchange-universality/FINAL-MEMO.md). [Checks](checks/) test finite summation bounds. [Search](bibliography/) incomplete.

## DIR1150A · PROVED · Statement

Use the same equalized matched preparation problem as 1149, arbitrary collected covariance G, η=Tr G and t=δ/128. Assume only η²=o(t) beyond the standing source and collector hypotheses. Then Δ=Φ(G_TT)+o(t). The clean-fraction criterion and isotropic transition of 1146 follow. Constants below are uniform in register dimension D. The proof works on the truncated dephased record and charges the true coherent cross separately.

## DIR1150B · PROVED · Local replacement

Let h be the truncated dephased deficit of any record. For any register subspace S of dimension k let P_S=H wedge S, u_S=||G|S||_HS and d_S its weighted vacuum head deficit as in 1149C on P_S. Write L=∧²(T⊕R). Replace only the P_S compression by the vacuum tetrahedral record, retaining the old complementary compression and deleting links between the two. This is a valid even measurement. Its increase I_S obeys

    h ≥ I_S ≥ d_S − C √(D d_S) (u_S + η√k/D) − C(η²+t²).

Indeed the scalar vacuum term gives exactly d_S. The first single update of 1148B has column HS norm O(u_S) since it acts by the head matrix and G on the register input. The other single update has size O(η√k/D) by the uniform register average. The derivative acting after the head matrix costs O((η√k+u_S)/D). For its adjoint the part acting on the head keeps the register in S and has the same bound. The part acting on the register uses the compression of G|S and costs O(u_S/D). Thus all exiting signed terms use incident columns only: the adjoint head term stays internal, and the register term carries C_ij. On internal entries the adjoint can instead be paired against incident rows. The numerical moment errors against the vertex values have HS norm O(√(D d_S)) by 1148C. This proves the bound with trace remainders uniform even for a one-dimensional S.

Solving the scalar quadratic gives

    √d_S ≤ C (√h + η + t + √D u_S).

In particular the original record's first-order cross payoff between P_S and L is at most in absolute value

    C (η√k/D) √(D d_S)
       ≤ C η [√(k/D)(√h+η+t) + √k u_S].

Here the first single update never exits to L, and the only remaining exiting columns to L apply G to the head, leaving the register index in S. The bound concerns the first-order operator itself. No trace remainder has been summed over subspaces.

## DIR1150C · PROVED · Summation without a logarithmic loss

Order the right singular vectors of G restricted to R by decreasing singular values σ_i. Take groups with indices 2^j through min(2^(j+1)−1,D), j≥0. Then

    Σ_S √(k_S/D) ≤ 1/(1−1/√2),
    Σ_S √k_S u_S ≤ 3 Σ_i σ_i ≤ 3η.

The first follows by a geometric series. The singleton costs σ₁. Each later group costs at most 2^j σ_{2^j}, bounded by twice the sum on the preceding full group. The final trace inequality uses right contraction of G. All first-order links to L from outside L originate in these groups by 1148B. Summing B bounds their total contribution by O(η√h+η²+ηt). The trace remainder of the entire expansion costs O(η²+t²) once. This argument tests different replacements of the same record, without requiring that the replacements improve it simultaneously.

For h=O(t) the total error is o(t). Pinching just L and reporting zero there therefore improves the payoff by Tr W_L Q_L + o(t), where W_L is the leading mean of 1148B. Consequently h≥Tr W_L Q_L−o(t). The estimate applies to coherent near optimizers since their dephased deficit is O(t) by bounded cross response. It also applies to any dephased optimizer. In particular the latter may be pinched at L at cost o(t).

## DIR1150D · PROVED · Attainment with the old complementary compression

Take the dephased optimizer and perform that last pinching. Choose f=η/√t+1/D, so f→0 and η²/f=o(t). Within the remaining register take S spanned by singular vectors with σ_i≤η/(Df), taking the full space if η=0. The complement has dimension at most Df and D u_S²≤η²/f. Apply B to this once-pinched record, whose deficit is o(t). Completing the square gives I_S≥−O(D u_S²+η²+t²)=−o(t). Thus there is a block diagonal benchmark with exact vacuum tetrahedral P_S, zero L and unchanged compression on the rest, within o(t) of the dephased optimum. Its coherent cross is o(t) since L is separated, by vacuum replacement in the cross functional alone.

For the upper bound apply the fourth-character estimate on all register columns as in 1147B. Part C charges its exterior cost and this cost is O(t) by the benchmark. The 1148D Schur sandwich therefore gives Δ≤Φ(G_TT)+o(t). For the reverse inequality restrict the maximizing ordered contraction on its input to S as in 1149D. The response loss is O(tf) and the cost cannot increase. Insert the four joint effects of 1146B on P_S and L by exterior inclusion. The P_S compression is unchanged, and its vacuum deficit is exactly zero. All first-order cross payoffs between P_S and L vanish by B, with only the global O(η²+t²) remainder. No other new links are introduced. The L price and coherent response are precisely the leading ordered quadratic and linear terms of 1148D, proving A.

## DIR1150E · PROVED · Separation from the earlier sufficient budget

Take t=D⁻⁷, η=D⁻⁴, K=M+D+3, and G=(η−t)vv*+(t/K)I. Let v have squared norm 1/3 on each of H,T,R with flat nonzero entries there. Choose the environment count as floor(D²/δ²) so M=D². Then η²/t=1/D, while ρ=||G_EH||₁=(η−t)√2/3. Any nonempty deleted register costs at least ρ/D in 1149A, much larger than t. With no deletion D||G|R||_HS²≥D(η−t)²/3, asymptotically t/3. Thus even the optimized sufficient test of 1149 fails. Here the gain is At+o(t) by removing one tail direction and using its marginal mass 1/M. The minimum t/K exceeds the initial leakage of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) eventually. This compares sufficient conditions, without asserting failure of every other approach.

## Next decision · OPEN

At η² comparable with t the discarded two-particle remainder can compete with the claimed advantage. Determine which second-order terms affect the optimized difference rather than only the common baseline. The fully shared Fourier ladder at much smaller t, physical controls and priority remain open.
