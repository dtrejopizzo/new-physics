# Compatible position–momentum tomography and finite readout

12 December 2026. Targeted screen for [phase 006](../README.md). All numbered sources below are preprints in the [versioned catalog](../../../00-references/modular-reconstruction/README.md). The catalog gives authors, URLs, exact versions, passages read and local copies. No journal equivalence or priority clearance is assumed.

## Record check

Compared the [design](../DESIGN.md), [opening references](README.md), [D1 brief](../../../01-context/RESEARCH-BRIEF.md) and [earlier detector test](../../phase-005-detector-response/FINAL-MEMO.md). The distinction between a recorded reference and an ignored one carries over. The present loss is worst-direction Fisher information at the mixed qubit center. A previous binary discrimination probability cannot decide this task.

## Search scope

Used arXiv literature search and general web search, including arXiv-specific queries and a Nature-domain check. The following groups record the principal combinations, including rival formulations.

| Target | Search terms grouped by family |
|---|---|
| Single parent and compressed effects | `Zak transform`, `modular position`, `modular momentum`, `informationally complete`, `compatible measurements`, `projective measurement compression`, `finite dimensional subspace tomography`, `Naimark qubit basis` |
| Encodings, geometric equivalents and counterexamples | `GKP syndrome logical information leakage`, `finite energy`, `Weyl characteristic sampling lattice`, `Gabor phase retrieval`, `Hermite subspace`, `finite Fock basis`, `periodic coarse graining`, `reference offset tomography misalignment` |
| Statistical criterion and competing optima | `tight informationally complete`, `qubit Fisher trace Gill Massar maximally mixed`, `six outcomes trines two cones Fisher information E optimal`, `tetrahedral distinguishability norm`, `total variation trace distance`, `minimal singular value` |
| Phase channel and adjacent fields | `uniform probability measure unit circle n means optimal quantizers`, `centroid Voronoi regular polygon distortion`, `Rosenblatt Roychowdhury`, `phase quantization Fisher information three bins`, `trines post-processing covariant phase` |
| Physical and historical comparisons | `double slit periodic modular position measurement tomography two bins three phase outcomes`, `multislit modular position momentum`, `electron position momentum modular displacement`, `spatial qubit optical tomography single plane`, `GKP ancilla measurement` |

## What the sources preempt

**CITED.** Reciprocal periodic functions already commute in the settings of 1, §III and 2, (3)–(9). Source 3, (2.1)–(2.11) and (2.63), supplies the Zak representation. Periodicity, common spectral coordinates and origin conventions have prior treatments.

**CITED.** Source 4, (4)–(5), already gives the rank test and compatible measurement on a larger space compressed to an informationally complete observable on a chosen subspace. Figures 3 and 5 distinguish successful reconstruction from ambiguity when the promise changes. This directly rules out broad priority for one-setting tomography by compression.

**CITED.** Source 5, (16)–(17), uses a common envelope on two disjoint modular half-cells. **PROVED.** For these two codewords an outcome diagonal in the same modular coordinates has zero off-diagonal matrix element, since the integrand contains the pointwise product of disjoint supports. The two balanced superpositions with opposite relative signs therefore give the same such statistics. This deduction concerns the bare diagonal readout only.

**CITED.** Source 6, Theorem 2.2.1, gives distortion $1-n^2\sin^2(\pi/n)/\pi^2$ for a uniform unit circle with $n$ unconstrained Euclidean centers. The three-center retained fraction $27/(4\pi^2)$ is preempted as a scalar quantization result.

**PROVED.** To compare losses, write $Z=(\cos\phi,\sin\phi)$ for the uniform angle, $B$ for a possibly random label and $m_b=E[Z\mid B=b]$ on positive-mass cells. Expanding the square and conditioning gives $E\|Z-m_B\|^2=1-\sum_b P(B=b)\|m_b\|^2$. For fixed centers a nearest-center choice weakly reduces this loss pointwise. Replacing each center by its conditional mean reduces it again by the within-cell square identity. Thus randomization cannot improve the optimal scalar distortion. For the phase proof, check arbitrary measurable bins directly because the cited proof writes Voronoi cells as arcs. Converting the scalar comparison into a directional matrix bound and proving attainability by a regular code remain separate obligations.

**CITED.** Source 7, Propositions 12–13 and Theorem 18, treats tight rank-one frames and a linear reconstruction risk. Source 8, (3) and Proposition 1, distinguishes weak Fisher symmetry at the completely mixed state from unrestricted Fisher optimality. A scalar Fisher matrix alone demonstrates only the weaker condition. Source 9, (25), Theorems 1–2, obtains $1/\sqrt{6}$ for tetrahedral qubit measurement under the four-outcome trace-norm ratio criterion. Changing the alphabet or loss changes the comparison.

## Remaining priority work

**OPEN.** No inspected passage supplied the combined optimization over finite-energy adjacent-cell packets, two position pixels, a conditional three-letter phase channel and the minimum central Fisher eigenvalue per incident electron. The components have close precedents. This search cannot establish originality of their combination.

Search hits are leads only. A follow-up web query for compatible tomography located [Wavefront sensing reveals optical coherence](https://www.nature.com/articles/ncomms4275), but the publisher page was inaccessible to the search reader. Bibliographic and citing-paper coverage is partial. Compare the final journal texts, earlier commuting-function results cited in source 1, optical path-qubit tomography, phase quantization under directional loss and subsequent citations of sources 4, 6 and 8 before any priority decision. No hardware patent clearance was attempted for this mathematical measurement class. A concrete device would require a separate search.
