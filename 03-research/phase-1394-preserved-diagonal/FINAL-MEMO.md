# CLOSED · A duration bound with a perfectly preserved diagonal
## Record check
[Coverage](bibliography/). DERIVED. Use [FC1393](../phase-1393-contracting-carry/FINAL-MEMO.md) with the strict contraction assumption removed. Every attempted boundary passes the entire quantum carry through a Schur multiplier Φ(ρ)=G∘ρ, G positive with unit diagonal. Such maps are channels by decomposing G into outer products and using diagonal Kraus operators. Bases and maps may depend on history. Require uniformly

1. |G_ij|² ≤ 1−γ for i≠j, γ>0.
2. At the null before each attempt, conditional on all retained history, λD ≤ ρ ≤ ΛD for D=diag ρ, 0<λ≤1≤Λ.

The second condition concerns the actual experiment. The same bounds hold after the channel by positivity. Zero population coordinates may be removed by positivity and tangent domination. No eigenvalue floor on D is needed. Initial independent memory can be absorbed into the first instrument.

## PD1394A · PROVED · Charge only the score outside the diagonal
For one conditional direction write L,B for the SLDs before and after the boundary, J,J' for their squared norms, and P for classical Fisher information of the population measurement, identical on both sides. Set Δ=J−J'. With Ψ the trace adjoint,

Δ = tr ρ(L−ΨB)² + tr ρ [Ψ(B²)−(ΨB)²].

Indeed the symmetrized cross term is twice the output tangent applied to B. The bracket is positive by writing Ψ as compression of B tensored with identity by the stacked Kraus isometry. Its diagonal at i is Σ_j (1−|G_ij|²)|B_ij|². Consequently, for κ=Λ/(λγ),

J'−P ≤ tr Φ(ρ)(B−diag B)² ≤ Λ tr D(B−diag B)² ≤ κ Δ.

The first inequality uses real symmetrized orthogonal projection onto diagonal matrices: coefficients there are population derivatives divided by populations, with squared norm P. Thus J−P≤(1+κ)Δ too. There is no contraction requirement on P.

## PD1394B · PROVED · Frozen diagonal comparison
Let l be the summed two-direction final classical deficit. Keep all available classical history. In the FC1393A notation, total segment processing loss Σ(m+u−F−v) plus total boundary drops ΣΔ equals l by telescoping. Both terms are nonnegative. In each segment separately append a virtual population measurement on its outgoing memory, after the segment labels and before its boundary. At final readout append nothing. This is a local comparison on the actual distribution of starting histories. No sequence of virtual measurements is run.

For each history and direction let E_j be these refined stopped effects with duration b and r_j their conditional joint scores. Write W_b for the fresh score sum and L_in for the entering conditional SLD. With reference φ_b the product of entering memory and fresh copies, define the squared residual

Σ_j φ_b[(W_b+L_in−r_j) E_j (W_b+L_in−r_j)].

As in FC1393A this is m+u−F minus expected outgoing population information. Summed over actual histories and directions it is at most (1+κ)l by A. Replace L_in by its population projection H. The squared norm of the change, summed in the same spaces, is ≤κl by stopped completeness and the postchannel bound in A. Hence the new total residual is at most (√(1+κ)+√κ)² l by the triangle inequality.

Replace each entering reference by D at fixed H and fixed reports. The new total is at most 1/λ times the preceding bound because each sandwiched effect is positive. With diagonal reference the residual is an average over initial basis labels i of fresh-only residuals with reports r_j−H_ii and effects ⟨i|E_j|i⟩. These effects are causal stopped experiments on fresh copies. Their reports may be suboptimal. Apply [SC1391B](../phase-1391-stopped-centralizer/FINAL-MEMO.md) to both directions together for each i, then Jensen over i and actual starting histories. If M,V denote the resulting sums of first and second duration moments, the total is at least c M^(3/2)/√V. Indeed the weights are conditional mean lengths divided by M times the original history and diagonal-label probabilities. By comparison of the positive duration effects M≥n/Λ and V≤E Σ T_j²/λ. Therefore

l ≥ c (λ/Λ)^(3/2) n^(3/2) / [(√(1+κ)+√κ)² √(E Σ T_j²)].

Thus order √n loss still forces a macroscopic attempt-free interval with positive probability. The proof uses only single-segment counterfactuals. Physically reading the populations at every boundary could destroy subsequent performance.

## PD1394C · PROVED · A channel outside both earlier criteria
Take the three by three correlation matrix with off-diagonal −1/2. Its spectrum is 0,3/2,3/2 and γ=3/4. It preserves all diagonal models, excluding strict full contraction. Its Choi support consists of Σ_i v_i |ii⟩ with Σ_i v_i=0. No nonzero product vector lies there since a diagonal rank-one matrix has just one nonzero entry. As in [IB1392D](../phase-1392-imperfect-boundaries/FINAL-MEMO.md), this excludes any positive measure-and-prepare channel weight. The theorem covers for example conditional references (D+σ)/2 for any qutrit σ with diagonal D: σ≤3D by entrywise positivity bounds and Cauchy, giving λ=1/2, Λ=2. Such references may carry nonzero coherences.

## PD1394D · NO-GO · Uniform off-diagonal damping alone does not imply A
Take four real unit environment vectors at angles 0, π/4, π/2, 3π/4. Their Gram G has |G_ij|²≤1/2 off diagonal. With A=diag(1,−1,1,−1), the two positive-sign vectors and the two negative-sign vectors separately form orthonormal bases. Hence G²=2G and GAG=0. Let u be the uniform unit column and input ρ_θ the projector on exp(iθA)u. Populations are constant. Output at zero is G/4. For either zero-point state σ, σ A σ=0 and the family rotates by A. The SLD is 2i[A,Q] with Q the support projection, since Q A Q=0 and symmetrizing gives i[A,σ]. Its squared norm is 4 by A²=I. Thus Δ=P=0 yet J'=4.

Even faithful references cannot give a uniform constant without additional control. Replace the input by (1−ε)ρ_θ+εI/4. For each side the zero-point state is a normalized rank-r projection diluted by εI/4 (r=1 or 2). The SLD matrix formula gives J_r=4(1−ε)²/(1−ε+rε/2), by summing across support and complement using Q A Q=0. Both tend to four. These are channel-level tests, not a protocol evading the duration theorem. The pure rotating tangent need not arise from a dominated incoming score. The faithful tests may be rescaled to bounded relative tangents without changing the ratio.

## PD1394E · NO-GO · A protected logical algebra
Post-design test of the two-direction exception. Label the coordinates by (b,j), b=0 for the positive pair and b=1 for the negative pair, j=0,1 within each basis. Encode |b⟩ as Σ_j |b,j⟩/√2. The Schur dilation maps |b,j⟩ to |b,j⟩⊗U_b|j⟩ with U_b the real orthogonal matrix of that environment basis. Apply U_b on the accessible j register controlled by b. Because Σ_j U_b|j⟩⊗U_b|j⟩=Σ_j |j,j⟩, the composite isometry on the code is exactly

|b⟩ ↦ |b⟩ ⊗ (|00⟩+|11⟩)/√2.

Linearity gives identity on the logical algebra even with external entanglement. Tracing the accessible auxiliary register recovers both noncommuting directions. This is the elementary error-correction mechanism of equal environment states. No novelty claim is made for it.

Consequently no dimension-independent duration theorem using γ alone holds for growing carries. Encode n qubits separately and use G tensor-powered n times across every gap. Every pair of distinct physical labels still has squared overlap ≤1/2. Start unused logical slots maximally mixed, insert each fresh tracial-model spin into its slot, and decode and re-encode between gaps. At the end [CD1368B](../phase-1368-centralizer-depth/FINAL-MEMO.md) attains O(√n) summed deficit although the maximum segment is one. The encoded reference violates the lower diagonal comparison. Even the logarithmic carry of [ST1379A](../phase-1379-streaming-calibration/FINAL-MEMO.md) suffices by protecting its qubits individually and retaining its classical flags. This counterexample prices no encoding latency and assumes independently available noise factors. It is not a fixed four-level streaming protocol.

## Next dependency
Characterize which Schur channels can protect a noncommuting logical algebra under tensor powers and whether excluding exact correction suffices for an approximate duration law. Compare fixed and growing carry dimension separately.
