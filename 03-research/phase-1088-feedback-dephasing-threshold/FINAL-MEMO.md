# CLOSED · The sectors resolved by waiting noise matter

## Record check

[1087 CFC1,4](../phase-1087-classical-feedback-cost/FINAL-MEMO.md) allow classical round-trip feedback and a four-level local memory. [1086 RQM1–3](../phase-1086-reverse-quantum-message/FINAL-MEMO.md) bound smaller messages. [849](../phase-849-pointer-phase-noise/) concerns a different phase channel. [Search](bibliography/) incomplete. [Checks](checks/) are finite controls.

## FDT1 · PROVED · Model and rank-one converse

Use the same input and asymptotics as CFC1 (δ→0, M=ceil(nδ²)→∞, t=δ/128). Alice processes rails and environment, sends a classical message, keeps at most four quantum levels through one wait and any classical data, and uses Bob's classical reply to produce the final report. No bypass, intermediate correction, noise flag or pre-shared entanglement. The wait channel is (1−p) id + p Π for fixed known orthogonal pinching Π, independent of branches and input. We ask for gain at least c₀ δ for some constant c₀>0 along the sequence.

If Π resolves the four individual levels, this is possible **iff p=O(δ)**. For necessity refine Alice's instrument into Kraus branches y, using RQM3 notation A_y on the head, T_y on the coherently coupled tail, and Bob plus Alice's final readout as a joint POVM F_y on waiting levels and register. In fact allowing any such joint POVM after noise only strengthens the converse. Register traces are normalized. We have Σ||A_y||²=Σ||T_y||²=3 in the Hilbert–Schmidt conventions there. Write row i of A_y as a_i* (suppress y), and let x_i be the three expectations of the scores in normalized a_i, or zero for a zero row.

The head loss for the pinched branch, apart from head factor (3/4)/3, is at least

    l = Σ_y,i ||a_i||² ∫ |x−x_i|² tr_register F_y,ii(dx).

This follows by evaluating RQM2's positive L(x) on a_i and completing squares. Unpinched head loss is nonnegative. For each f among the coordinates and squared report norm, let Z_y=∫ f F_y. Subtract the register-independent diagonal matrix with entries f(x_i). Then

    Σ_y ||(Z_y−diag f(x_i))(A_y tensor I)||² ≤ 4 Lip(f)² l.

Indeed split the input by pointer rows and use squared triangle inequality with four terms. On row i apply the POVM inequality (∫g F)²≤∫g² F to g=f−f(x_i), then trace over the register. The bound also holds for pinched Z_y by the same argument with pinched effects, thus for the mixture. No stability of the ideal optimum is assumed.

In the cross term the error costs at most C t √l by Cauchy–Schwarz against T_y as in RQM3, including the fixed score multipliers (right multiplication on A_y is bounded). The register-independent part costs C t/√M since only a possible identity Weyl element has nonzero trace. The selected tail diagonal costs O(δ²) and the unselected sector has no advantage. Thus for p>0 the gain is bounded by

    C(δ² + δ/√M) + Cδ √l − p l/4
      ≤ C'(δ² + δ/√M + δ²/p).

All constants are uniform in the message alphabets. This rules out fixed-fraction gain along any subsequence with p/δ→∞.

## FDT2 · PROVED · Tunable return correction

Use CFC1's branches. Denote the local four-dimensional tetrahedral measurement basis by w_v=(v ⊕ 1)/2. Before the wait apply a fixed phase exp(iφ_j) on the fourth level and encode the w_v basis into the four physical pointer states. Decode after waiting. Unflagged pinching then measures and forgets the w_v label. Bob measures the eigenphase θ of U_j and returns a sign s. Alice applies a phase exp(i s β) on the decoded fourth level, 0<β≤1, before tetrahedral readout.

Choose s=−sign sin(θ+φ_j). Averaging over φ_j allows a fixed choice for each j such that the mean real corrected phase is at least (2/π) sin β: the cosine term averages to zero and the absolute sine averages to 2/π. In the ideal branch the head is unchanged and the cross payoff is at least (8c²/9)t (2/π) sin β with c=1/8. In the pinched branch the head on input to the final rotation is a mixture of w_v states, with optimal reports at β=0. Each wrong-output probability summed over other outcomes is at most β² by the norm of the change in the unit vector. Thus the head loss is at most 12β² by bounded summed squared loss, also conditional on Bob's sign (the head register is independent). The pinched cross term costs at most C t by trace norm. Tail errors remain O(δ²).

For p≤Bδ, gain is therefore at least

    δ [c₁ β − 12 B β²] − O_B(δ²)

for some absolute c₁>0, using sin β≥β/2 and eventually 1−p≥1/2. Taking a sufficiently small fixed β depending on B proves sufficiency. This adjustment matters because a fixed large correction need not certify every bounded ratio p/δ.

## FDT3 · PROVED · A three-plus-one split

If Π separates the fourth level from the other three while leaving all coherence within the triple, the exact requirement is liminf(1−p)>0. Use CFC1 in the original basis. The head is unchanged in both branches, and only the unpinched branch supplies the desired cross term. Conversely in the pinched branch even revealing the sector gives at most three retained levels, hence o(δ) by CFC4 and RQM3. The other branch gives at most O(δ) by SMT2. This proves necessity along subsequences as well.

## FDT4 · CONDITIONAL · Clock interpretation

Assume exponential visibility 1−p=exp(−T/T₂) with deterministic total waiting time T and coherence time T₂ in identical units. The requirements become T/T₂=O(δ) for individual-level pinching and T/T₂=O(1) for sector pinching, by monotonicity and −log(1−p)∼p at zero. If the forward message is serialized entirely after capture at R bits per unit time with fixed packet length and no early processing, CFC2 requires T≥(log₂ D−O(1))/R. CFC1 uses ceil(log₂ M) forward bits and one reply bit. Under equal rates, negligible additional latency and the given channel this matches the required order of R T₂, respectively log₂(D)/δ and log₂(D). This is a model scaling, not a measured device threshold.

Next test whether a larger local memory, adaptive waiting or protected encoding changes the individual-level requirement. Priority OPEN.
