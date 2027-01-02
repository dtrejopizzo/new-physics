# II and III · audit of nulls and readout noise · 2027-01-02

## Record check

Follow [39](39-SOURCE-CHALLENGE.md). Challenge [II](38-PILLAR-II-HANDOFF.md) by comparing the Gaussian nulls and [III](37-PILLAR-III-HANDOFF.md) by testing the effect of a positive probability floor on local identifiability. A conflicting bound under identical assumptions would reopen the corresponding handoff. Searched the cached GS quantum physics title index for fermionic non-Gaussianity, robust tomography and tomography with noise. Located both IDs in live GS idx and retrieved full TeX from gs://arxiv-kb-tex/tex/. Targeted reading of definitions and arguments below. Archive snapshots identified by SHA256, revision numbers unverified. No exhaustive citation or independent review.

## II · Which set does the witness exclude?

CITED / KNOWN. L. G. C. Lakkaraju, N. D. Varikuti and P. Hauke, [Fermionic non-Gaussianity via computable measures and experimentally accessible bounds](https://arxiv.org/abs/2610.17219), 2026 preprint. 2610/arXiv_src_2610_106.tex.tar.xz, main_final.tex lines 50–58, b7aa85075bfd9491563f97f0ff487276bd10b3b2d351f33b8f6e26d2e3047adf. Their minimum infidelity uses the nonconvex Gaussian set.

NO-GO / KILLED. Positive distance to that set alone cannot exclude its convex hull. Mix vacuum and full occupation of four modes equally. Both are Slaters. All anomalous moments vanish and the one-body matrix is I/2, so Wick predicts joint occupation 1/4 for two distinct modes against actual 1/2. Wick identities are closed under limits in finite dimension. Fidelity one requires equality, so compactness gives strictly positive minimum infidelity.

PROVED / DERIVED. Conversely for a fixed Bell projector in [GW1](../03-research/phase-091-paired-mixture-witness/FINAL-MEMO.md), unconditional weight p>1/2 certifies minimum infidelity at least

    1/2 − √(p(1−p))

even against the convex Gaussian hull. Indeed q≤1/2 there by linearity. Split the trace of √ρ √σ U at the projector and its complement between the roots. Hilbert–Schmidt Cauchy bounds its modulus by √(pq)+√((1−p)(1−q)), maximized at q=1/2 since q<p. Maximizing over unitary U gives the trace norm by polar decomposition. Square and subtract from one. For pure Bell input a product occupation term attains the bound. An accepted-sector frequency alone cannot replace p. For instance a Slater of orbitals (A0+B0)/√2 and (A1+B1)/√2 has one-per-side probability 1/2 and a conditional Bell state by expansion. This confirms the zero scoring outside the sector in [2767 C](../03-research/phase-2767-weighted-nulls/LAW.md).

## III · Can detector noise remove the local rate?

CITED / KNOWN. A. S. Aasen and M. Gärttner, [Limitations for adaptive quantum state tomography in the presence of detector noise](https://arxiv.org/abs/2601.04020), 2026 preprint. 2601/arXiv_src_2601_029.tex.tar.xz, main.tex lines 344–358, 7298db120d0614250b6f618de037b7aa106bcb67303d962a7e4ba78c6c29e8dd. Their depolarizing probability floor limits Fisher amplification in adaptive infidelity estimation.

PROVED / DERIVED. Test [2763 B–D](../03-research/phase-2763-shared-tangents/LAW.md) with known independent replacement of the entire outcome by a uniform draw with probability ε per cell, retaining axes. For positive conditional probabilities p_i over m outcomes and any target plus nuisance direction with derivative v_i, the noisy Fisher form is

    Σ (1−ε)² v_i² / ((1−ε)p_i+ε/m).

It lies between c and 1−ε times the original form, with c=(1−ε)² p_min / ((1−ε)p_min+ε/m), using the smallest probability across the finite design with common m. Sum with unchanged axis weights and minimize both inequalities over the same nuisance directions. Thus c J ≤ J_noisy ≤ (1−ε)J. At fixed faithful interior points and ε<1 the local inverse information stays finite. At ε=1 the entire record loses the parameter. No uniform lower constant follows as p_min approaches zero. This comparison assumes known noise and gives no boundary infidelity guarantee.

PROVED / DERIVED. As a direct check on [2766 D](../03-research/phase-2766-before-drift/LAW.md), apply the same replacement after thinning with known efficiencies. The uniform component of the corrected mark cancels under the private fair sign because the correction map is identical for the two labels. Divide the update vector by 1−ε. Its conditional mean is restored and L increases by 1/(1−ε), so the displayed squared-error bound increases by (1−ε)⁻² for zero bias. Unknown label-dependent replacement need not cancel. This check does not extend the pilot model to contaminated pilots.

OPEN. Neither comparison contradicts the internal handoffs. Independent priority, proof review and apparatus validation remain separate gates. No inference of a universal uncertainty law.
