# CLOSED · Continuum comparison with number or parity symmetry

## Record check

[Coverage](bibliography/). CC1326 used a single finite charge sector. We allow both choices of symmetry and require compatibility of all local descriptions. DERIVED, priority OPEN.

## SC1327A · PROVED · Local Gaussian tests

Let H be a separable infinite-dimensional orbital space, for example L² of a finite time aperture with finitely many rails, and A the norm-closed fixed-point CAR algebra for either gauge rotations or fermion parity. For n initial basis modes A_n is the direct sum of full matrix blocks on charge sectors or on the two parity sectors, respectively. Local polynomials are dense by the CAR norm bound on each annihilator and averaging the symmetry. The embeddings append identity on the remaining modes. On disjoint registers use the commuting local observable algebras. A joint count tested on a block means its compression to the specified local sectors, not an extra nondestructive sector measurement.

For gauge symmetry the pure test vectors are Slater wedges. For parity use occupation vectors in arbitrary Bogoliubov bases, allowing both parities. Equivalently their states satisfy the even Wick rule with pure covariance. Here Majoranas satisfy {γ_i,γ_j}=2δ_ij and G_ij=〈iγ_i γ_j〉 for i≠j, G_ii=0. An even Wick state has zero odd moments and i^k times each ordered distinct 2k-point moment equals the corresponding Pfaffian. For any real skew contraction G, real orthogonal block reduction gives independent commuting pair observables iγ_1γ_2,... with means in [−1,1]. The product density of factors (1+g iγ_aγ_b)/2 in these coordinates supplies the Wick moments by expansion. Orthogonal changes preserve the alternating moments by multilinearity and antisymmetrization. Coordinate reflections can be absorbed in a sign of g. Plane rotations are implemented by exponentials of Majorana bilinears by the CAR commutator. These densities are mixtures of occupation projectors and are pure exactly when all |g|=1. Majorana monomials span the matrix algebra since they generate the creation and annihilation matrices. Thus these moments specify the state.

Two facts extend CC1326. First, pure Gaussian projectors span each parity block over the Hermitian reals. Every even Majorana monomial with the Hermitian phase is diagonal in a paired basis obtained by grouping its factors into pairs and completing the basis. Its spectral expansion uses Gaussian projectors, and even monomials span both blocks by parity averaging.

Second, contraction of a joint pure Gaussian vector against a local pure Gaussian vector gives a pure Gaussian vector or zero. Rotate the local vector to an occupation word and condition one pair at a time. For the first pair outcome s=±1 let d=1+sG₁₂. When d>0 the remaining covariance is

G'ᵢⱼ=Gᵢⱼ+s(G₁ⱼG₂ᵢ−G₁ᵢG₂ⱼ)/d.

Indeed insert (1+s iγ₁γ₂)/2 in every moment. For any remaining even list I the numerator is Pf(G_I)+s Pf(G_{12I}). Expanding along the first two indices gives d Pf(G'_I): the correction is a decomposable two-form so terms with two or more corrections vanish by antisymmetry. Odd moments stay zero. A specified one-mode eigenvector leaves a pure conditional vector when starting pure. Iteration proves the assertion. For number conservation the corresponding facts are CC1326A's span and wedge contraction.

## SC1327B · PROVED · Local equivalence

Let N be any von Neumann algebra and T:A→N bounded completely positive in Heisenberg convention. At each finite block K require that its restriction (other blocks zero) lies in the point-ultraweak closed cone of finite sums X↦〈v,Xv〉H_v with H_v positive in N and v a pure test vector of A. Call this local preparation.

Equivalently test CC1326A's commuting comparison on each block: for every normal representation π of N and Hermiticity-preserving comparison Y into π(N)' positive on the companion pure tests, require positivity after applying πT and Y by multiplication to the compressed joint count. It suffices to use the one balanced count of CC1326B per block. For number use complementary charge. For parity use the companion parity differing by n modulo two. The projected vector still has equal signed complementary coefficients 2^(−n/2) across the whole block. The signed conjugate complement Θ maps pure tests to pure tests: contract this joint Slater vector with the first pure test and apply A, and reverse the roles for surjectivity. Its squared norm before renormalizing the contracted vector is 2^(−n). Thus the normal separating-functional construction of CC1326B applies unchanged, with the same signed matrix units. The forward direction uses A's contraction. One-dimensional blocks are automatic. The test quantifies over all companion comparisons, not over one fixed detector setting alone.

## SC1327C · PROVED · A single representation for the continuum

Let Q consist of the positive contractions on H for gauge symmetry, or real skew contractions on the real Majorana space for parity. Use the weak operator topology. Q is compact metrizable by diagonal extraction on countably many matrix coefficients and preservation of the norm and order constraints on finite vectors. Each q gives a consistent Wick state ω_q by compressing its covariance. For gauge symmetry diagonalize the compressed one-particle density and take independent occupations with those probabilities. Expansion of normal ordered products gives determinants of the compressed submatrices by multilinearity, hence consistency as in the parity case. The states extend by norm density. The map J:X↦[q↦ω_q(X)] takes A to C(Q) by polynomial locality and uniform norm approximation.

Then local preparation is equivalent to

T = M ∘ J,   M:C(Q)→N positive bounded.

If T is unital, so is M. In particular every normal input state gives an ordinary probability mixture on the same parameter space in the unital case. No assertion of a density matrix on vacuum Fock space is needed.

For the reverse implication restrict to a finite algebra. On each finite set of observables approximate the continuous functions J(X) uniformly by a finite partition of unity times point samples. Apply M to the partition. Each sample is a finite mixture of pure local test states by A, so the result lies in the local closed cone.

For the forward implication combine the finitely many block approximants on A_n. We justify a uniform bound before taking limits. Represent N faithfully and normally. On a finite basis including identity the approximating tuples form a convex cone. Their ultraweak closure implies approximation in the strong operator topology on those coordinates: otherwise real convex separation by a strongly continuous functional (a finite sum of vector coefficients by the defining seminorms) contradicts ultraweak closure. Choose such a net S_i and set H_i=S_i(1), H₀=T(1). For C>‖H₀‖ define f(t)=min(1,√(C/t)) for t>0 and f(0)=1. Then f(H_i)→I strongly even without a uniform net bound. Indeed the resolvent identity gives strong convergence of (1+H_i)⁻¹ by boundedness of the inverses and strong convergence on each fixed vector. Approximate f uniformly by polynomials in (1+t)⁻¹ on the compactified positive axis.

Replace every coefficient by its sandwich with f(H_i). The new total is ≤CI. To check weak convergence on each basis observable X, use
|〈a,S_i(X)b〉|≤‖X‖√(〈a,H_i a〉〈b,H_i b〉)
by the finite positive sum. For a fixed vector ξ the quadratic weight of (1−f(H_i))ξ tends to zero since H_i ξ converges and (1−f(H_i))²ξ→0. Thus the sandwiches preserve weak operator limits. Their uniform norm bound gives ultraweak convergence by approximating normal functionals by finite vector sums.

Extend every local pure test to a covariance in Q by adjoining vacuum. The bounded sums now arise from positive maps on C(Q) of norm ≤C via point evaluation. This set of maps is compact point-ultraweakly by weak-star compactness of bounded balls and closedness of positivity, linearity and the bound in their product. Hence for each n a map matches T exactly on A_n. The corresponding closed solution sets are nested. Their intersection is nonempty, and norm density gives the identity on A. This proves compatibility without assuming that independently chosen decompositions agree.

## SC1327D · PROVED · Exact noise threshold

Use the tracial Wick state τ with half occupations and Ω(X)=τ(X)I_N. Define s_n as the least s≥0 for which T+sΩ is locally prepared on A_n. It is the maximum of the block costs of CC1326C with that block's scalar noise normalized as 2^(−n) times the ordinary matrix trace, using A's span for parity. In particular each is finite. By C's partition argument any locally prepared map on a larger finite algebra restricts to a locally prepared map on a smaller one (extend each local pure covariance by vacuum and pass to the closed cone). Thus s_n increases weakly. The exact global cost is sup_n s_n, possibly infinite, by C. Any finite noise below threshold fails on a finite block. This statement is independent of the chosen dense orbital basis.

## SC1327E · NO-GO · Finite local costs need not give finite global cost

Take T a faithful unital representation of A into its von Neumann closure. On any finite block of dimension D≥2 the represented block acts as defining matrices with multiplicity on its support, by matrix units. Compress to one multiplicity vector to obtain the identity map on that block. Preparation is preserved by positive output compression. Use CC1326D's comparison Y(F_ij)=δ_ij I−E_ij, positive even on all rank-one projectors, with a maximally entangled input. Omitting the common 2^(−n) count factor, the value for T+sΩ after compression is

1−D + s(D−1)2^(−n).

Thus s_n≥2^n for all n≥2 by choosing charge one or a parity block. The [check](checks/local.py) verifies finite polynomial controls only. This divergence concerns tracial dilution of the identity experiment. It is not a physical temperature law.

## OPEN

Separate commuting comparison from available spatial detectors for continuum inputs. Quantify finite-mode witness size under physical energy and control constraints. The theorem concerns comparison preservation and does not yet equate it to preparation uncertainty, shared-record loss and recovery.
