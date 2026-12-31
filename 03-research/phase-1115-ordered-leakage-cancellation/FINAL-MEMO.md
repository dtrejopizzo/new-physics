# CLOSED · One unfinished block per spectral cut

## Record check

Reopen [1114-2](../phase-1114-relative-transverse-budget/FINAL-MEMO.md) at c_j=1 throughout. The change is to modify the test range before taking the threshold integral of [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). Neither the receiver nor the source is projected in the actual experiment. [Search](bibliography/) incomplete. [Checks](checks/) cover finite mask and budget identities.

## OLC1115A · PROVED · Statement

Use 1114 notation and assumptions on capture and dilution, including η log(2+D)→0, but replace both transverse budgets by the following. Put Y=X A⁻¹, r=rank Y and B=||Y||_HS². It suffices that

    r² D B / M² → 0.

Then linear optimal source coherence contrast requires S=Ω(M) and R=Ω(log(1/δ)). No basis alignment, order of the Weyl list, spacing of eigenvalues or nondegeneracy is required. In the geometric stress family of 1114 with all c_j=1, r=1 and B=M, so the test ratio is D/M→0. More generally for B=O(M) it suffices that r=o(√D). This is a sufficient budget and does not assert a physical rank threshold.

## OLC1115B · PROVED · Ordered test range

For r=0 the transverse term vanishes. Otherwise choose μ=√(B/D). In an orthonormal eigenbasis of A sorted by decreasing eigenvalue, give direction i weight ||Y e_i||². Isolate each weight above μ as a singleton. Within each remaining run greedily form consecutive blocks of total weight ≤μ, ending a block just before the next weight would exceed μ. Including heavy singletons the number is O(1+B/μ): each adjacent pair in a run exceeds μ and the number of runs is at most one plus the heavy count.

Let P be the sum of orthogonal projections onto the kernels of Y restricted separately to these blocks. Heavy singletons are deleted. The lost dimension is at most O(r(1+B/μ))=o(M) since r≤D+3 and r√(BD)/M→0. Importantly this projection need not commute with A. Let V₁=(P ⊗ P_B₀)V with the register projection of 1113B. By both partial traces of [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md), ||V−V₁||_HS²=o(D). For any prefix projection C in this ordered list,

    ||Y C P||_HS² ≤ μ.

Complete blocks vanish exactly. A partial block contributes at most its own weight by right contraction. No partial block can be a singleton.

## OLC1115C · PROVED · Operator cost of the mask

On the full tail times retained register set A'=A ⊗ I and

    Z=2α ∫₀^∞ exp(−sA') V₁ V₁* exp(−sA') ds,    α=min spec A.

This is a positive contraction with {A',Z}=2α V₁V₁*. In the eigenbasis, A'Z/(2α) is the average for uniform 0<v<1 of matrices N_v retaining block (i,k) of V₁V₁* just when λ_i ≥ v λ_k/(1−v). The retained rows for each fixed tail column k form a prefix C_k. Write V₁,k for the kth register block row of V₁. The kth column block of (Y ⊗ I)N_v equals

    [(Y C_k P ⊗ P_B₀)V] V₁,k*.

The bracket has squared Hilbert–Schmidt norm ≤Dμ/M by the tail partial trace. Each V₁,k has squared operator norm ≤D/M because even its squared Hilbert–Schmidt norm is ≤D/M by the same partial trace and the row contraction e_k*P. Summing squared norms of disjoint column blocks gives

    ||(Y ⊗ I)N_v||_HS² ≤ D²μ/M.

The output lies in rank at most rD. Trace norm conversion, averaging and X=YA give

    ||(X ⊗ I)Z||₁ / (2αD) ≤ √(rDμ/M) = (r² D B/M²)^(1/4) → 0.

This step uses the order of the spectral mask, not a commutation of P with its eigenvalue weights. In particular X P need not vanish.

## OLC1115D · PROVED · Payoff and scope

Insert Z into the exact factorization of 1114B on the full tail. The longitudinal errors cost O(α(η+u) log(2+D))=o(α) by 1113D, with u=√(η/log(2+D)). The transverse errors cost o(α) by C. Writing Z' for the exterior extension and Π₁=J₀V₁V₁*J₀*, we get

    ||{W,Z'}−2a₀α Π₁/D||₁ + Σ_i ||D_i Z'||₁ = o(α).

As in [1112C](../phase-1112-extensive-noise-filter/FINAL-MEMO.md), attenuating by I−sZ' and reporting zero on failure yields dephased deficit ≥cαq²−o(α), q=Tr Π₁Q/D. Indeed the linear term is 2sa₀αq−s o(α), and positivity gives Tr W Z'²≤Tr W Z'=O(α), bounding the quadratic cost by O(s²α). Choose s a sufficiently small constant times q. The coherent increment is O(t√q)+o(t): replacing V by V₁ costs o(t) by the rank-D trace estimate, the moment bounds use X_i²≤Q and Q²≤3Q, and the other errors are O(tη+t/√M+δ²). Linear contrast forces q bounded below on nearly optimal records and then α=O(δ). Apply [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) and [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) for the two necessities. The scalar construction of 1112D still attains the fixed-band order for this class.

The all-ones family therefore cannot bypass the logarithmic cost. This conclusion concerns source contrast on the equalized collector, not an optimal physical device. A direction with much larger relative norm, or many independent leakage directions, may exhaust the present budget.

## Next decision · OPEN

Test whether joint rank and weight can be priced by singular-value groups rather than worst output rank. In particular challenge r comparable with √D at B=M and the separate dilution assumption. Hardware and priority remain open.
