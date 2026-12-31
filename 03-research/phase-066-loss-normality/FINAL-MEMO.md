# CLOSED · Loss on finitely many gates versus an infinite sea

## Record check

[Design](DESIGN.md), [sources](bibliography/), [CNL2](../phase-065-chiral-locality/FINAL-MEMO.md), [PA1](../phase-040-publication-audit/RECOVERY.md). The independent audit of CNL2 identified the normality question. The product test strengthens the single-mode obstruction to norm separation.

## LNR1 — PROVED · A detector sequence

Use the cyclic representation of the restricted sharp sea on any bounded interval of length T. Let g_j be the normalized interval exponential exp(2πijt/T) for positive integers j and n_j its occupation projection. These orthonormal gates shift the spectrum toward negative energies by 2πℏj/T in the [AL1 convention](../phase-053-aperture-limit/FINAL-MEMO.md). The filled half-line mass tends to one by integrability of the fixed envelope's spectral density. Thus (1−n_j)Ω tends to zero in norm on the sea vector Ω. For each fixed annihilator or creator with profile f the commutator with n_j has norm at most the absolute overlap of f with g_j by CAR. This tends to zero by orthonormality, hence commutators with fixed polynomials vanish in norm by the product rule. Cyclicity and uniform boundedness give strong convergence n_j→1. The same conclusion holds on the neutral cyclic subspace. The proof also works for fillings tending to one at negative infinity by dominated convergence in their own cyclic representations.

For fixed positive integer k, the product of k successive n_j starting at j also tends strongly to one by telescoping. Its expectation therefore tends to one in every normal state of the original closure, by bounded strong convergence and normality. Under common independent vacuum loss of transmission 0≤η<1 on the entire CAR line, its output expectation is at most η^k for **any** input. Indeed the all-click event requires all k original orthogonal modes occupied, with vacuum terms killed by normal ordering. For a fixed normal input in the original representation the limit is exactly η^k.

Consequently the output state on CAR has distance at least 1−η^k from the restriction of each normal state, in half-dual-norm units. Letting k increase gives the maximum distance one, witnessed entirely by neutral effects. No normal output extension to this original vacuum closure exists. In particular no normal channel there implements this attenuation on all modes. At η=1 the identity is normal and the obstruction disappears. This argument takes j large for each k first. It supplies no fixed bandwidth laboratory test of disjointness.

## LNR2 — PROVED · Operational scope

For any finite list of orthogonal gates mix only those gates with equally many independent empty modes by number-conserving two-mode rotations. To see normality, tensor the represented system with a finite ancilla Fock space using the ancilla parity string on the system fields or, equivalently, use the finite-mode CAR Kraus operators on the even observables. In the former construction represent system fields by a(f) tensor ancillary parity and ancillary fields by identity tensor their ordinary annihilators. They anticommute. Neutral system observables embed as X tensor identity. The rotation unitaries are exponentials of bounded quadratic field combinations. Conjugation and slicing with the ancillary vacuum are normal, and the slice preserves gauge neutrality by joint gauge symmetry. This realizes precisely the same count laws on the selected modes as uniform loss, including coherent superpositions within their span.

For increasing finite spans with dense union the corresponding output states of any normal input converge pointwise on the neutral CAR algebra to the uniform-loss statistics. Equality eventually holds on each finite stage and norm density gives the result by contractivity. Yet the state distance remains one by LNR1 for every stage when η<1. Thus a pointwise limit of correct finite receiver models cannot be substituted for a normal infinite-channel model in that representation.

## Decision

066-1 and 066-2 preserve MDA2 for the pre-loss background, PA1 on the CAR algebra and CNL2 for matched CAR tests. For uniform loss the output can use its own cyclic representation. LAD1 requires normal states in a specified common representation, never an implicit return to the undamped closure. No conclusion about microscopic ultraviolet physics follows. Next finish priority and reproducibility review of the surviving ordered-background result.
