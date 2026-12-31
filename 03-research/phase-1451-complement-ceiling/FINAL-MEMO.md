# CLOSED · A discarded-register bound on environment assistance
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1450-3](../phase-1450-bin-order/FINAL-MEMO.md). Post-design strengthening to arbitrary correlated incident baths through a single occupation statistic. Keep the [1449](../phase-1449-time-bin-energy/FINAL-MEMO.md) finite-duration emitter. Compare unrestricted coherent storage of all m=16 emitted ports against storage of any finite set of outgoing field modes. Uniform vacuum collection η>0 precedes processing on either side. No emitter remnant, source metadata or loss output is accessible. No phase diffusion or sign noise here. The bound concerns a fresh input and the unconditional sea, not a uniform guarantee on postselected rare histories.

## CC1451A · PROVED · Loss of information to the terminal register
For fixed disclosed j take source density (I+tG)/m in the one-electron sector for a traceless Hermitian involution G. Write its eigenbasis as i with signs g_i. At t=0 choose i uniformly. For any readout the score derivative divided by central probability is the posterior mean of g_i (Radon–Nikodym derivative for general outcomes). Thus central Fisher information F is one minus the minimum mean squared error for g_i. The uniform continuous t prior gives optimal W=F/9 as in [1445 C](../phase-1445-invisible-memory/FINAL-MEMO.md). One common memory storing the collected modes permits every disclosed readout.

Write ε for residual probability and λ=1−ε. Up to phases the passive source unitary U pairs each initial register mode a_i with one incident mode e_i. The field signal row is √λ a_i+√ε e_i and the terminal annihilator obeys U* d_i U=√ε a_i−√λ e_i. Indeed the terminal homogeneous amplitude is √ε and the initial-register field column has norm √λ. Unitarity fixes the other coefficients by orthogonality. Equal transfer permits a simultaneous change to any eigenbasis. Other output rows involve only the incident complement.

Uniform output loss can be pushed to the input on every finite collection. Include the terminal modes and complete the chosen rows by adding the signal rows and the finite bath span needed for their pullbacks. Mixing each row with vacuum commutes with this finite passive unitary because the rotated vacuum remains vacuum. Discarding unobserved rows commutes with their loss. This avoids any normal infinite attenuation assumption. Grant a flag for input survival, probability η. The erased input is vacuum, independent of the sign. Conditional on survival the bath remains independent of the fresh register, with mean occupation per residual mode at most its original average p. This allows correlations among bath modes. A passive partial collection with singular values ≤√η also factors through this loss by further attenuation.

Purify the surviving branch bath, writing Ω for it tensored with empty source. For each input i and any field POVM with estimate z in [−1,1], let B_i be its integrated squared-error effect. It is positive, ≤4I and commutes with terminal occupations. Use even field effects, without loss for charge-invariant inputs by gauge averaging. Therefore the risk on Ψ_i=U a_i* Ω dominates ||B_i^(1/2) d_i Ψ_i||². By CAR,

    d_i Ψ_i = √ε UΩ + √λ U a_i* e_i Ω.

The common first vector carries no sign. In the direct sum over i with uniform weights its B_i^(1/2)-weighted norm is at least √ε since the average of (g_i−z)² is 1+z². The second contribution has norm at most 2√(λp). Reverse triangle and the survival flag give

    F_assisted / η ≤ 1 − (√ε − 2√(λp))₊².

The same inequality holds for the supremum over all finite collections regardless of size. No independence across time bins is used.

## CC1451B · PROVED · Signal-only lower bound
On the collected signal modes measure Y=Σ g_i n_i after disclosure. Its derivative of mean is ηλ by the field row and independence. At the center rotate into the G basis. Occupation probabilities depend only on diagonal bath entries there by pairwise number conservation with a diagonal source. Conditional on the source occupation string s and bath string h, the output counts are independent Bernoulli with means η(λs_i+εh_i), including when both inputs are filled. Average over the uniform single occupied source rail. In E Y² the diagonal contributes η(λ+εmp). The distinct-rail source-source term vanishes, and the mixed term is nonpositive since Σ_{i≠l} g_i g_l=−1 for fixed l. The bath pair term is at most η²ε²(m−1)mp. Cauchy on the score and centered Y yields

    F_signal / η ≥ λ² / [λ + εmp(1+(m−1)ε)].

At p=0 both bounds give λ. The bound is on optimal inference with known model, without calibration costs. For all j simultaneously the same ports suffice. Both bounds transfer to the mean game by averaging and dividing by nine.

## CC1451C · NO-GO · Large complementary gain for the finite emitter
In bin units the incident terminal envelope is h=b exp(−∫ᵤ¹ b²/2), divided by √λ and modulated at positive c=160, by solving the driven scalar register equation. Here b=√(80/3) sin²(πu). This is the reflected real envelope from 1449. Its negative frequency mass equals the occupation on the sharp sea. Translations leave that mass unchanged and basis rotations preserve its average.

For h before normalization the endpoint values and first derivatives vanish. The sum of absolute endpoint second derivatives is 4π²√(80/3)<210. Inside the interval the third derivative is the same exponential times

    b''' + 4b(b')² + (5/2)b²b'' + (9/4)b⁴b' + b⁷/8.

Its L² norm is below 38000 by 1449 B and ||b'''||∞<650. Three integrations by parts, keeping the endpoint jumps, then the squared triangle bound and Plancherel give

    p ≤ 2[210²/(5·6⁶ c⁵) + 38000²/(6c)⁶]/λ.

The first term integrates the inverse sixth power on one tail. The second uses the uniform inverse sixth power there. [Exact arithmetic](experiments/local.txt) brackets exp(10) by a Taylor sum and geometric remainder. Substituting the lower λ and upper ε in B is valid since x²/(x+y) increases with x and decreases with y for positive arguments. With ε=exp(−10),

    0 ≤ F_assisted/F_signal − 1 ≤ 0.000001669.

This excludes an order-unity improvement from additional outgoing modes in this comparison, even for perfect post-collection processing. It leaves strict tiny gain undecided. It does not constrain assistance from an initially correlated source, a different emitter, access to the terminal register, or memory protection under asymmetric noise. Next seek a converse or a saturating family at appreciable residual occupation and fixed energy. All gates OPEN.
