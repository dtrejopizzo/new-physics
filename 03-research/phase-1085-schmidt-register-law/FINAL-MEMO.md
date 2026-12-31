# CLOSED · Two different costs of classicalizing a register

## Record check

[1084 FTS1–5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) fix the flat tail and the coherent construction. [276](../phase-276-separable-readout/FINAL-MEMO.md) concerns another protocol. Here we separate a state constraint from an ordered readout constraint. [Search](bibliography/) incomplete. [Checks](checks/) test integer resource counts and finite code identities.

## SRL1 · PROVED · State resource threshold

Use FTS1 with nδ≥1 and δ tending to zero. Write m=nδ². For each fixed sufficiently small positive fraction of δ as the required shared loss, the least accessible dimension d under Schmidt number at most s≥1 of the prior mean across system versus environment has order

    max(1, √m, m/s).

Schmidt number means the least upper bound on pure Schmidt ranks in a convex decomposition. This is a limitation on the mean, with all joint POVMs allowed. Constants do not depend on n or s.

For necessity compress the mean to the environmental tail. Each pure component ψ of rank ≤s satisfies

    |ψ⟩⟨ψ| ≤ s I tensor Tr_system |ψ⟩⟨ψ|

by Cauchy–Schwarz on its Schmidt expansion. Tail projection cannot increase rank. Summation therefore gives W_T≤min(d,s) q I with q=1/(4n). In FTS2 replace the original tail bound by this one. The head-tail trace norm is at most √(d a min(d,s) q), a=3/4, by the same block-row factorization. Hence loss is O(δ²+√(d min(d,s)/n)), proving both necessary inequalities.

For sufficiency put M=ceil(m), l=min(s,floor(√M)), g=ceil(M/l²). Partition M selected levels into g groups of sizes M_j between l²/4 and l²: use nearly equal integers, since M/g≥l²/2 and l=1 is exact. To keep the tail subtraction uniform while the register blocks have equal weights, remove τ/(g M_j) from each selected environmental weight in group j, with τ=δ²/256. This leaves positive weights since g M_j≥M/4. Take g equally likely classical blocks, each with an l-dimensional accessible register beside the three rails. In block j use FTS5 with an isometry V_j into register tensor group j built from M_j orthogonal Weyl unitaries, and add τ P_j with P_j=V_j V_j*. The subtractions just specified occur in every block. With the coupling t=δ/128 the active tail weight is b_j=q−τ/(g M_j)+τ≥τ. Head weight is a. Both marginals are unchanged by the partial trace identities of FTS5.

Equivalently the total isometry is the direct sum from the gl-dimensional register, each output retaining its block. The common subtracted environmental baseline commutes with every accessible input and with the range projection. The latter has environmental partial trace identity. Therefore the entire graph estimate of FTS5 holds even across classical blocks: the commutator with τP costs at most 2τ/min(1,u) and the coupling at most 8t²/(a min(1,u)) per squared input Hilbert–Schmidt norm before the common inverse-order and ratio factors at ratio u. Relative positivity and the Jordan sign states follow as in FTS4. The blockwise gain is at least (c²/9) min(t,t²/b_j), uniformly of order δ since q≤δ/4.

To count Schmidt number diagonalize C_23 on the rails. In each classical block the mean then separates into rail eigenprojections tensored with positive operators on an l-dimensional register and the environment. Their spectral decompositions use ranks at most l. Thus the mean meets the cap. The accessible dimension 3gl is O(max(1,√m,m/s)) by rounding. This construction controls the mean's Schmidt number, without claiming the same cap on each sign state.

For a classical register of D symbols alongside three quantum rails, a mean diagonal in that register has Schmidt number at most three. Conversely l=1 above uses exactly M symbols and all sign states are block diagonal on the register. The necessary and sufficient symbol count is therefore of order max(1,m), compared to order max(1,√m) coherent levels. These are dimensions; the corresponding bit counts are logarithmic.

## SRL2 · PROVED · Same input, arbitrary classical messages

Use exactly the FTS5 input with M=ceil(m), D=ceil(√M), and the three common sign scores. Before any interaction with the rails or environment let the register undergo any instrument leaving at most b quantum dimensions plus an unrestricted classical message. Follow by any joint readout of all remaining systems. Its payoff gain over the restricted optimum is at most

    6r τ + 6r t √(bD/M),   r=3.

Here the first instrument acts on the register only, with no retained purification or entangled bypass. For b=1 and m growing to infinity the gain is o(δ), while coherent readout obtains order δ. More generally a fixed fraction requires b of order D and keeping the register suffices.

Proof. Compare to the product mean W₀ with identical marginals. Because the scores act on rails, both Jordan experiments use the same payoff operator H(F) of [1081](../phase-1081-noisy-record-margin/FINAL-MEMO.md) with norm at most 3r. It suffices to bound trace distance in norm convention after the instrument: pull back the final record, or use that the instrument commutes with multiplication by every score. The product experiment admits no improvement by slicing. The tail redistribution costs at most 2τ in trace norm before the channel. Refine the instrument to single Kraus operators K with Σ K* K=I_D. Arbitrary message spaces use integration instead: take the trace of the finite Choi matrix measure as dominating measure, take its positive matrix density and use the columns of its measurable square root as Kraus vectors. Revealing the Kraus index only enlarges the strategy set.

For each branch the coupling is proportional to C_23 tensor (K tensor I)V K*, with V from FTS5. Weyl orthogonality gives

    ||(K tensor I)V K*||_HS²
      = Σ_j ||K U_j K*||_HS²/M ≤ (D/M)(Tr K* K)².

Indeed extend to the full Weyl basis and sum the squared matrix coefficients by Parseval. The input rank is at most b, so trace norm costs at most √b times the displayed norm. Summing branches, using ||C_23||₁=2, the two off-diagonal blocks and normalization 1/(3D), gives at most (4/3)t √(bD/M), bounded by twice that amplitude. This proves the stated bound. Measuring the register first does not prevent matching the restricted tetrahedral baseline by ignoring all messages.

## Limits

This is not a bound on arbitrary classical simulations with unconstrained extra inputs, nor on every separable POVM or the reverse order of access. Determine whether the same-input separation survives when the environment side can act first. No continuum realization or novelty conclusion follows.
