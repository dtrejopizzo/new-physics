# CLOSED · How much interface information becomes classical?

## Record check

[670-1](../phase-670-interface-tangents/FINAL-MEMO.md) left extraction open. Compare [570](../phase-570-passive-spin-carry/FINAL-MEMO.md). [Priority limits](bibliography/README.md). The occupation argument and greedy schedule were selected during analysis. [Enumeration](checks/pair.py), [receipt](experiments/pair.txt). The initial pair check wrongly subtracted the different-flag baseline from a same-flag measurement. It failed already at S=1. The correction below keeps the flag score.

## CEX1 · PROVED · Exact block optimum at the origin

Take m independent outputs of ITR3 with the same local parameter. Access starts after the vectorization partner is discarded. Write n=2S. At zero the density is I/n and its coordinate derivatives are 2H_j/n for the traceless Pauli basis of the two blocks normalized by Tr H_i H_j=n δ_ij. Optimize the trace of classical Fisher information in these coordinates. This trace depends on the chosen parametrization.

Resolve all public flags first. This loses nothing since pinching preserves the model and splitting outcomes increases Fisher trace by Cauchy–Schwarz. For a nonzero effect in a flag string normalize it by its trace to a density. Let R be the sum of its m one-site reductions embedded into their respective blocks. The score components are 2 Tr(R H_j) by differentiating the product density at zero, including flag probabilities. Hence the squared score is

    4(n Tr R²−m²).

At zero the effect weight is its trace divided by n^m. Contributions to Tr R² add across flags. For k copies of a given flag define L_S(k) by the following finite spectral recipe, with L_S(0)=0.

On (C^S) to tensor power k write E_ab for the sum of matrix units |a><b| over sites. Split into orthogonal irreducible invariant subspaces for all E_ab by successively taking minimal invariant spaces and their orthogonal complements (adjoints are included). On each summand V take a unit joint eigenvector of the commuting E_aa with lexicographically largest weight λ. The weights count occupations, so sum to k. Define

    L_S(k)=Σ_V (dim V / S^k) Σ_i λ_i².

Here is a proof of optimality without a multiplicity formula. All E_ab with a<b kill the highest vector since they raise lexicographic weight. The words in the generators applied to that vector span V by irreducibility. They can be ordered with lowerings on the left, diagonals in the middle and raisings on the right: swapping inverted neighbors introduces a shorter word by the matrix-unit commutator, so induction on length and inversions suffices. Thus every weight has each leading partial sum bounded by the corresponding one of λ. Simultaneous one-site unitary rotations preserve V since their tensor powers are exponentials of linear combinations of the generators. Permutation rotations imply λ is decreasing and the one-body sum of any density in V can be diagonalized in decreasing order there. Its diagonal μ therefore obeys the same partial sum inequalities by convex averaging. Summation by parts against the decreasing λ+μ yields Σ μ_i²≤Σ λ_i².

Pinching effects into these summands preserves all score numerators and weights because the derivatives are collective generators and identities. Refining into summands can only improve the objective. The preceding bound applies also to the reduced effect when the two flag groups are entangled. The highest vector has diagonal one-body sum λ since off-diagonal generators change weight. Its simultaneous rotation orbit resolves identity after normalization: the convex hull of orbit projectors is compact in finite dimension (affine dependence reduces combinations to at most dimension plus one terms). Its unique minimum-HS-norm element commutes with every rotation by uniqueness, hence is scalar on V by invariance of its eigenspaces. Its trace is one. This gives a finite optimal POVM in each V. Taking products across groups attains both bounds. With K binomial of parameters m and one half the exact optimum is consequently

    F_m = 4(n E[L_S(K)+L_S(m−K)] − m²).

## CEX2 · PROVED · Eventual recovery with unrestricted blocks

The quadratic operator Σ_ab E_ab E_ba commutes with every generator by cancellation in the commutator expansion. On a highest vector its eigenvalue is Σ λ_i²+Σ_i(S+1−2i)λ_i by commuting each raising term past its lowering partner. Its normalized trace over all k sites is kS+k(k−1)/S by separating equal and distinct sites. Thus, with the summand weights above,

    L_S(k)=k²/S+k(S−1/S)−δ_k,
    δ_k=E Σ_i(S+1−2i)λ_i ≥0.

Nonnegativity follows by summing λ_i−λ_j for i<j. Subtract k/S from each λ_i inside the linear form. Cauchy–Schwarz and E‖λ−k/S‖²≤k(S−1/S) give δ_k≤(S²−1)√(k/3). Using E[K²+(m−K)²]=(m²+m)/2 gives

    0 ≤ 4m(2S²−1)−F_m
      = 4n E[δ_K+δ_(m−K)] ≤ 4n(S²−1)√(2m/3).

The leading term is the summed variational information for the product: the sum of the individual maximizing observables in each direction solves the variational problem at the maximally mixed product by completing the square. Thus at fixed S the accessible fraction tends to one. This is local trace recovery with a growing collective apparatus. It does not imply exact reconstruction of arbitrary states or saturation by fixed memory.

## CEX3 · PROVED · Two copies and a single waiting register

For k=2 the symmetric space has top occupation (2,0,...) and the antisymmetric space (1,1,0,...) when present. Indeed permutations of a doubled basis vector and one lowering generate the symmetric basis, and permutations of one wedge generate the alternating basis; the respective top weight spaces are one dimensional, implying irreducibility by orthogonal decomposition. Dimensions S(S±1)/2 give L_S(2)=3+1/S. Hence F₁=4(2S−1) and F₂=20S−12. Immediate separate readout, even adaptive with no carry, gives at most 2F₁ by conditional score centering.

When flags match the optimum conditional average squared full score is 4[n(3+1/S)−4]. When different it is 4(2n−4). Separate rank-one bases on a matching pair give 4[n(2+2/S)−4] on average since the mean squared overlap of independent uniform basis vectors is 1/S. This exceeds the different-flag baseline by 16. The actual gain per matched pair is 8(S−1).

Keep one unmeasured register and its public flag. On matching arrival use the optimal pair POVM and clear. On mismatch read the older register and retain the newer. Read any remaining singleton at the end. Conditional on the complete flag string the within-block scores center after subtracting the fixed flag scores, and different groups are independent. Thus each matched pair adds exactly the gain above relative to separate bases. If q_j is the chance of a waiting register after j arrivals then q₀=0 and q_(j+1)=1−q_j/2. Summing q_j/2 gives expected pair count

    m/3 − (2/9)(1−(−1/2)^m).

The achieved asymptotic trace per arrival is F₁+8(S−1)/3. For S=8 this is 236/3 versus 60 immediately and 508 in the unrestricted block limit. Only one S-dimensional quantum register persists between arrivals. This comparison allows resolved classical measurement outcomes, a public flag and temporary joint processing. It does not meet the strict one-bit-per-slot interface of PMI1 without pricing serialization.

## OPEN

Bound extraction with a fixed coherent register and a strict output clock. The pair advantage is relative to immediate measurement of the prescribed mixed outputs. It is not a lower bound against classical receivers with direct access to the original pure inputs. Independent priority and device implementation remain open.
