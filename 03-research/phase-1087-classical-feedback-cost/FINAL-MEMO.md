# CLOSED · A classical reply replaces quantum transmission

## Record check

[1086 RQM1–3](../phase-1086-reverse-quantum-message/FINAL-MEMO.md) require four transmitted levels without feedback. [1085 SRL2](../phase-1085-schmidt-register-law/FINAL-MEMO.md) excludes the opposite classical direction. Keep precisely the [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) ensemble. [Search](bibliography/) incomplete. [Checks](checks/) cover integer geometry, not asymptotic optimization.

## CFC1 · PROVED · One return bit suffices

Use RQM1 notation: Alice holds rails and environment, Bob the D-level register, M=ceil(nδ²), D=ceil(√M), δ→0, M→∞. No preshared entanglement or quantum messages. Local coherent memory is allowed. The target is a fixed positive fraction of δ in summed risk improvement over the restricted optimum, with final estimates at Alice.

Alice implements the first RQM1 instrument but **keeps** its four levels and sends only j. Nonparticipating branches use an existing dummy value and ignore the reply. Bob measures the spectral projections of U_j. For eigenvalue exp(iθ) he sends the sign of cos(θ−φ_j), with fixed tie breaking. Choose φ_j so the normalized trace average of |cos(θ−φ_j)| is at least 2/π; averaging uniformly over the rotation proves existence. Alice multiplies her fourth level by the sign times exp(−iφ_j) before the RQM1 tetrahedral projective readout.

Indeed the tail-to-head coherence in the sense of the lower-left block is proportional to U_j. The corrected real trace is the displayed average. Head probabilities are unchanged after summing replies. The RQM1 cross payoff is therefore at least (2/π)8c²t/9 with t=δ/128, c=1/8. All selected tail diagonal effects cost O(M/(4n))=O(δ²) and other sectors retain their baseline. This attains linear order. Without a reply Alice's final estimate alone cannot depend on Bob's operation by trace preservation. This does not give a classical hidden-variable simulation: Alice must preserve superpositions during the exchange.

## CFC2 · PROVED · Interactive converse

Allow arbitrary finite classical interaction, shared randomness independent of the input and local ancillas, and condition on the shared randomness. Let T be the number of complete public transcripts, excluding Alice's private final report. Let f be the worst-case number of forward bits in a binary protocol tree, counting every public choice including timing or termination. Then gain is at most

    O(δ²) + O(t) min(√(T/M), √(D 2^f/M)).

Each transcript l induces a POVM density or measure A_l(dx) tensor B_l with total A_l tensor B_l. This follows by composing each party's local maps along the public path, retaining private memory and summing private branches. Write p_l=Tr B_l/D and h_l=Tr(head compression of A_l). Then Σ h_l p_l=3 and Σ p_l≤2^f: at a Bob node his effect splits additively, at Alice nodes it is copied with one fewer forward bit available. Zero probability paths may be dropped.

Only the cross term needs a leading bound. For the uncoupled head and unselected sectors arbitrary measurements cannot beat their product baseline, and selected tail weight is O(δ²). Put u_lj=Tr(B_l U_j)/D. After tracing Bob the coherence for this path has environmental vector u_l/√M and overall factor t/3 multiplying the fixed rail matrix C_23. For any scalar report moment |g|≤1 the head-to-tail block of ∫g A_l(dx), applied between a head unit vector and any unit tail vector, has modulus ≤√h_l by positive-measure Cauchy–Schwarz and A_l≤I. Expanding the three Jordan terms and summed second moment in the fixed rail basis therefore costs at most a universal constant times t √h_l ||u_l||/√M. By Weyl orthogonality

    ||u_l||² ≤ Tr(B_l²)/D ≤ min(p_l,D p_l²).

Cauchy–Schwarz with Σ h_l p_l=3 gives the result. This argument also works with arbitrary reply measures for a fixed finite forward budget by replacing Bob's finite-dimensional effects at each node by normalized trace densities, using only the D p_l² bound and integrating against the dominating path measures.

Consequently linear gain requires Ω(M) transcripts and at least log₂ D−O(1) forward bits. The binary reply scheme uses log₂ M+O(1) total bits, optimal up to additive constants.

## CFC3 · PROVED · Trading forward for return bits

For a single round trip with F forward and R≥2 return symbols, the necessary forward order max(D,M/R) is sufficient up to absolute factors. For R<16 use CFC1. Otherwise set L=min(D,floor(R/16)). Use the cyclic Weyl convention U_j|x⟩=exp(2π i b x/D)|x+a mod D⟩; known extra phases can be removed locally. Group by shift a and consecutive frequency intervals of length L. Alice keeps j private, sending only the group. This uses at most D ceil(D/L) forward symbols. Ignore shifts 0 and, for even D, D/2 by using the baseline head tetrahedral measurement on their branches (their fraction is at most 2D/M).

For any other shift take disjoint directed edges x→x+a covering at least D/3 edges in the sense of cardinality: each cycle of length s≥3 contributes floor(s/2). On each edge Bob measures in the two equal superpositions with relative sign ± and phase exp(2π i b₀ x/D), where b₀ starts the frequency interval. The expectation of U_j in that vector is ±exp(2π i (b−b₀)x/D)/2 since the reversed edge is absent. Bob reports the sign and the bin containing x/D among 8L equal bins. Unmatched singleton vertices have zero expectation and may use any existing message. Alice corrects the sign and the residual phase evaluated at the bin midpoint. The phase error is at most π/8. Summing both vectors on each edge gives corrected real normalized trace at least cos(π/8)/3. This retains a constant fraction of CFC1's scale. Thus forward and return alphabet orders match the converse for every R≥2; one may cap the used return alphabet at 16D. The raw count of classical messages is distinct from the number of locally stored quantum levels.

## Next decision

Does Alice need all four local quantum levels across the waiting interval when no quantum system is transmitted? RQM3 constrains a transmitted system, so the applicability to local storage must be checked explicitly. Response latency, physical coherence cost and priority remain OPEN.

## CFC4 · PROVED · Local memory in a single round trip

The waiting question above has an exact answer in this order. Count all of Alice's retained quantum systems jointly, including private ancillas. Allow any local classical storage. If at most three quantum levels survive after her first instrument, transmit those levels and all private classical outcomes instead to Bob in a hypothetical one-way protocol. Bob can simulate his original response on his register and then Alice's final conditional readout locally. This is exactly within RQM3, even if the instrument has private randomization. Hence the gain is o(δ). CFC1 attains the target with four local levels. This reduction does not price several alternating rounds. Next test dephasing during a finite return time and whether the waiting obstruction extends to interactive schedules.
