# CLOSED · Singular Schur banks require growing estimation width
## Record check
[Coverage](bibliography/). DERIVED, independent audit pending. Use [EW1396](../phase-1396-estimation-width/FINAL-MEMO.md) with fixed d-level Schur noise whose environment projectors are linearly independent, including the singular trine. Each slot consumes a fresh tracial spin with unit X,Z scores. Conditional on classical history, the controller maps incoming carry and spin to a classical outcome and m outgoing factors, followed by independent Schur noise on all factors. Width may depend on this outcome. No other quantum carry. Classical outcomes are retained, with ordinary measurable instruments. No conditional eigenvalue floor.

**Claim.** If total classical Fisher deficit is O(√n), expected total width is Ω(n log log n). In particular bounded width fails even for estimation alone. This is weaker than the logarithmic average upper order for nonorthogonal rays.

## SW1397A · PROVED · Weighted score probes
For a normalized input σ with derivative H define L_t by t L_t σ+(1−t)σ L_t=H for 1/3≤t≤2/3, setting joint kernel entries to zero. L_t*=L_{1−t}. Tangents are order dominated at each history because original spin sum scores have norm at most n and conditional normalization subtracts a scalar of magnitude at most n. In particular ||H||≤2n. Define J_t=t tr σ L_t*L_t+(1−t) tr σ L_t L_t*. It adds on independent inputs by the sum score (restricted to support). On classical blocks it splits into ordinary Fisher information plus mean conditional J_t by separating the scalar score.

Stack Kraus maps into an isometry V retaining an environment, including a copy of classical labels. Let B_t be the output score acting trivially on the environment. For R_t=B_t V−V L_t the processing drop is

Δ_t = t ||R_t √σ||²_F + (1−t)||R_{1−t} √σ||²_F.

Expand squares: the cross pairing before taking twice its real part is tr H V*B_t* V by the defining equation and cyclicity (equivalently its conjugate under the opposite inner product convention). This equals output J_t. Classical indices can be integrated using Kraus densities, with the same identity by summing branch norms. Consequently for each t and direction the sum of expected drops over all steps is at most the final classical deficit, by telescoping, starting with one unit per spin. Include a terminal decoding step. Histories carry no derivative into the conditional calculation except through their normalized memory states.

For any Hermitian environment test T, let E=V*(I⊗T)V. Commuting T past B_t gives

||√σ [L_t,E] √σ||₁ ≤ ||T|| (||R_t√σ||_F+||R_{1−t}√σ||_F).

Here and below trace norm uses no factor 1/2. For each outcome and Kraus index before the Schur noise let v be the adjoint of a single physical word row of that Kraus map. For m≤M one obtains E=vv* by selecting the outcome and Kraus index and applying the [SC1395](../phase-1395-schur-correction/FINAL-MEMO.md) product dual for the word on the channel environment. Its norm is at most h^M, h≥1 the largest one-site dual norm. Summing over such rows gives

Σ_low ||√σ [L_t,vv*] √σ||₁ ≤ 4(dh)^M √Δ_t.

Indeed for each word use the two residual norms restricted to the selected outcome and Kraus sector times the corresponding ||V_sector √σ||_F. Sum sectors by Cauchy (their squared input norms sum to one), then sum at most d^M words per sector by padding the word index list. This argument also applies pointwise to densities and then integrates. No physical measurement of the environment is assumed.

## SW1397B · PROVED · Filtering small eigenvalues
Take M=floor(log_d(c log n)), D=d^M, c>0 sufficiently small. Work on histories of incoming dimension ≤D, with σ=ρ⊗I/2. Order positive eigenvalues of ρ decreasingly. Start at the first index where cumulative mass reaches 99/100. Its eigenvalue is ≥1/(100D) because the preceding remainder exceeds 1/100. Keep through the first drop after or at that index with next/current ratio ≤r=n^(−1/(16D)), or all positive eigenvalues if none. Write P for this spectral projection tensored with spin identity. All kept eigenvalues of ρ are ≥b=n^(−1/16)/(100D). The ratio of any omitted positive to any kept one is ≤r.

Set k=64D. Take 2k+1 equally spaced t_j=1/3+j/(6k) and real coefficients satisfying

Σ_j a_j / [(1−t_j)x+t_j y] = (xy)^k / Π_j [(1−t_j)x+t_j y].

Indeed multiply by the denominator, set x=1 and interpolate at the distinct roots y_j=−(1−t_j)/t_j. Then a_j=y_j^k t_j^(2k)/Π_{i≠j}(t_j−t_i). Symmetry gives a_j=a_{2k−j}, Σa_j=1 at x=y=1, and Σ|a_j|≤2^k(6k)^(2k) 2^(2k)/(2k)! ≤ exp(10k) by factorial integration. Fix c=1/20000 so this is ≤n^(1/16). All asymptotics below are for sufficiently large n.

The filtered score A=Σ a_j L_{t_j} is Hermitian. On input support it equals the filtered incoming memory score plus the fresh Pauli W, because coefficients sum to one. Its off-block norm ||P A (I−P)|| is ≤2n D 3^(2k+1) r^k / b = O(n^(−2)) for large n. Indeed the memory derivative entries have magnitude ≤2n, each denominator factor is at least the larger eigenvalue divided by three, and r^k=n^(−4). Zero eigenvalues have vanishing cross derivative by domination.

For each direction the low-width rows therefore satisfy

Σ_low ||[PAP,Pvv*P]||₁ ≤ (8/b)(dh)^M Σ_j |a_j|√Δ_{t_j} + O(D n^(−2)).

Compress the weighted commutator of A and invert √σ on P. The two cross terms are bounded by twice the off-block norm times Σ||v||²≤2D. Averaged over a uniform slot among 2,...,n−1 and its incoming history, restricted to incoming dimension ≤D, the right side tends to zero. Indeed each expected drop is O(n^(−1/2)), and the remaining factors are at most n^(1/8) times powers of log n. This is the point of using many metrics on the same experiment.

## SW1397C · PROVED · Product commutator obstruction
On P write A_X,A_Z for the two compressed scores. Form the group commutator U of exp(iπ A_X/4) and exp(iπ A_Z/4), in order U_X U_Z U_X* U_Z*. It factors into a memory unitary and a spin unitary whose normalized trace is 1/2: conjugation turns Z into ±Y and the two orthogonal Pauli exponentials contribute only their cosine product to the trace. Therefore

||(U−I)√(PσP)||²_F ≥ tr(Pσ) ≥ 0.99.

A near common eigenvector of both generators must instead be almost fixed by U, regardless of the sizes of its eigenvalues. For w=Pv≠0 let μ_W be its normalized Rayleigh quotient. The commutator trace norm with ww* is 2||w|| ||(A_W−μ_W)w|| by its two-dimensional matrix. Replacing the four exponentials on w successively by their scalar phases costs at most (π/2) Σ_W ||(A_W−μ_W)w|| by spectral calculus and telescoping. Hence for G=Σ_low ww*,

||(U−I)G||₁ ≤ (π/4) Σ_{low,W} ||[A_W,ww*]||₁.

Also 0≤G≤P by completeness. If p_high is the conditional probability of outgoing width >M, the missing term satisfies

||(U−I)(P−G)√(PσP)||_F ≤ 2√p_high,

since (P−G)²≤P−G and P commutes with σ. Combining and averaging gives √0.99 Pr(incoming small) ≤ o(1)+2√Pr(outgoing large). Incoming large probability equals outgoing large probability up to O(1/n) by shifting the uniform slot. Thus outgoing large probability is bounded below by a positive constant. Expected total width is Ω(n log log n). The same argument rules out any cap ≤M, including fixed width. It uses no lower bound on the conditional memory spectrum.

## Scope and next dependency
This is a derivation pending independent scrutiny. The trine has independent projectors by SC1395C, so the proof applies despite singular channel Gram. The four-ray code has dependent projectors and lacks the dual tests. The remaining trine gap is between log log n and log n average width. The spectral filter uses degree proportional to incoming dimension. Seek a comparison avoiding that exponential conditioning cost. No physical latency, interaction or priority gate is closed.
