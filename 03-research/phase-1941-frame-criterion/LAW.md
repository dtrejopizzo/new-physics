# Exact finite ancillary criterion for tight frames
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1939 A–B](../phase-1939-frame-separation/LAW.md), [1940 A–B](../phase-1940-mixed-ancilla/LAW.md). Reopen 1940-1,2. All assumptions below concern the classical output game, not a retained quantum memory.

Let n≥2 distinct unit rays in dimension d have projectors P_i with ΣP_i=I/p, p=d/n. Put c=max pairwise absolute inner product and K=(1+c)/(1−c). Fix 0<e≤p/(K+2). A finite ancillary density τ has dimension a, rank r and support projection Q. Measure on the full d by a tensor product. Input i gives ρ_i=P_i tensor τ. The accessible calibration constraint on any deleted submeasure of the click POVM is that its total be ≤eI on the **whole** tensor product. Full capture, single fallback, no side record on deletion. As in 1939 A success is correct guessing, equivalently one minus minimax expected trace distance when reconstructing the full targets with hidden orthogonal flags. Let V denote optimal worst success under total deletion and S=p[1−e(1−1/n)] the local optimum.

## FC1941A · PROVED · Finite criterion
The following are equivalent.

1. V=S even as a supremum over arbitrary measurable records and randomized decoders.
2. There are n effects X_i summing to I with Tr ρ_i X_i=p and ‖X_i‖=1 for every i.
3. A finite refined measurement attains S with uniform fallback.

For necessity take a sequence of designs approaching S. Use the 1939 notation with X_i=∫x_i dG, p_i=Tr ρ_i X_i, q_i fallback probabilities, D₀=d−Σp_i and J_i as there. By compactness pass to convergent coarse effects and q. The 1939 local converse gives

    s Σ_i 1/(1−e+eq_i) ≤ d−[1−eK/(1−e)]D₀

for guaranteed success s. The bracket is strictly positive. Strict convexity and s→S force q_i→1/n and D₀→0. Hence ΣJ_i→0. The individual attacks with probability e x_i give s≤(1−e+eq_i)p_i+eJ_i. Thus each limiting p_i≥p and the sum forces equality. If a limiting X_i had norm below one, a fixed α strictly between e and one could be chosen with αX_i≤I e along the tail by norm convergence. Thinning by αx_i then bounds limiting success by p[1−α(1−1/n)]<S. Thus (2) holds. No compactness of the original record was used.

For sufficiency take a unit eigenvector h_i at eigenvalue one. On the support of X_i the Hermitian matrix

    X_i^(1/2) (ρ_i/p − |h_i⟩⟨h_i|) X_i^(1/2)

has trace zero. Take a discrete Fourier rotation of its eigenbasis, obtaining an orthonormal basis v_ij with every diagonal entry zero because all squared coefficients are reciprocal rank. Refine X_i into rank-one effects F_ij=|√X_i v_ij⟩⟨√X_i v_ij|. Each has Tr ρ_i F_ij=p⟨h_i,F_ij h_i⟩. Every deleted subeffect is proportional to its ray. Evaluating the total bound on h_i shows that the probability of losing a correct click is ≤ep. Uniform fallback yields S since wrong deletions can only help. This proves (3), and (3) implies (1) by the local converse. The physical labels must remain distinct until after loss.

## FC1941B · PROVED · Sharp vacancy count for independent projectors
Let L=d(a−r) be the dimension outside the populated joint subspace. Then L≥n−d suffices for every such frame. It is also necessary when the projectors are linearly independent as Hermitian matrices.

Indeed compress the effects of A to I tensor Q. Since Σ Tr[((I−P_i) tensor τ) X_i]=d−np=0 (trace of each product understood), positivity and faithfulness on Q imply that the compressions are P_i tensor B_i with ΣP_i tensor B_i=I tensor Q. Independence forces B_i=pQ by coefficient comparison. Eigenvectors h_i from A are orthonormal since all other effects annihilate each. Their squared populated components are ≤p by compressing X_i≥|h_i⟩⟨h_i|. Their squared unpopulated components therefore sum to at least n(1−p)=n−d, at most L by Bessel.

Conversely choose one ancillary unit vector w in Q. On the d-dimensional sector with ancilla w, the map x↦(√p⟨u_i,x⟩)_i is an isometry into ℂⁿ. Extend it to a unitary using n−d vacant joint directions. Pull back the n coordinate projections on this enlarged sector. On the rest of the populated space use pP_i tensored with its ancillary identity. Assign any remaining vacant subspace to the first outcome. The resulting effects have norm one and compression pP_i tensor Q, so A applies. This construction needs no purity or spectral uniformity.

Example with d=3,n=9. In each of three cyclic coordinate placements take (0,1,−ω^j)/√2 for j=0,1,2 and ω a primitive cube root. Summing cancels off-diagonals and gives 3I. Every distinct squared overlap is 1/4, hence the projector Gram matrix is 3I/4 plus the all-ones matrix divided by four, positive definite. Exactly two vacant ancillary dimensions are necessary and sufficient. The one-vacancy trine rule does not extend unchanged.

## FC1941C · PROVED · Faithful success and failure under dependence
For m≥2 orthonormal bases in dimension d≥2 with every cross-basis overlap nonzero and all rays distinct, take their union. Here p=1/m. For faithful τ the exact criterion is a≥m. Indeed X_i=P_i tensor B_i by B. A unit eigenvector of B_i at one must lie in the kernel of B_j for every nonorthogonal other ray, by testing the sum on u_i tensored with that eigenvector. Picking one ray per basis thus gives m orthogonal ancillary directions. Conversely for a≥m take a Fourier rotation of an eigenbasis of τ, giving basis vectors of expectation 1/a. Give each basis index one separate rank-one ancillary projection and add to each 1/m of the residual projection. These m ancillary effects sum to I, have norm one and expectation 1/m. Pair each with every ray of its respective basis. A proves attainment even for a fully mixed state.

In contrast, if every distinct pair overlaps and d>1, a faithful τ cannot suffice in any finite dimension. The same kernel argument leaves only P_i active on the ancillary eigenvector of B_i, contradicting normalization on its tensor product with a vector perpendicular to u_i. For example the five vectors (1,exp(2πij/5))/√2 form a tight frame by root summation, have no orthogonal pair and their projectors are dependent since five exceeds four. Both families have dependent projectors, so dependence alone cannot decide the outcome.

## FC1941D · PROVED · Stability of a strict obstruction
When A fails, write γ=S−V>0. Enlarge the flagged family at each label by allowing arbitrary visible states within trace distance δ of ρ_i, including the centers. The total reconstruction risk cannot decrease. The local receiver reporting the original flagged targets loses at most 2δ in expected distance by the effect and triangle bounds of 1939 C, uniformly over admissible attacks. Thus the gap remains at least γ−2δ. This is existential when γ is not quantified. It does not require orthogonality among the visible states.

## FC1941E · NUMERICAL · Limits
[Checks](checks/control.py), [output](experiments/control.txt) test exact frame identities and threshold examples. The theorem is finite-dimensional with arbitrary record space. It does not classify general signal ensembles, non-tight frames, infinite ancillary attainment or physically restricted calibration. Independent priority remains open.
