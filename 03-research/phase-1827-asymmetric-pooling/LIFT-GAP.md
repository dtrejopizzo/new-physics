# Uniform leakage control with unequal branch weights

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CI–CJ](UNIFORM-LIFT.md) by replacing triangular growth estimates with weighted inertia, and counting the correction as a block operator. An initial squared gap 1/16 failed on two sites at amplitude ratio 3/4. The balanced case retains it. The range and constants below were chosen after exploration. [Exact replay](checks/lift_gap.py), [transcript](experiments/lift_gap.txt).

## AP1827CK · PROVED · Gap of the constrained derivative

In CI choose u=(a+r c)/√(1+r²) with independent r in [3/4,1] on each site after branch relabelling and phase choice. The smallest positive singular value in CI is at least 1/10 on one or two sites, and at least 1/4 at balance.

### Constant rank

Keep CI's support, vacuum projection A and ordered coefficient notation. On the kernel of all listed commutators the output sectors are C a_S for the single map C=AX. Conversely any number-preserving C into the remaining modes defines commuting columns by these sector formulas. Indeed extracting one more omitted occupation gives the same ordered product on input and output by CAR, with repeated indices zero. The supported block of X is Hermitian exactly when A* C on support is Hermitian. Necessity follows by CI's inclusion-exclusion identity. Sufficiency follows by summing ⟨A a_S w,C a_S v⟩ over S. In each particle sector the rank of A on support is constant since the same orthogonal basis projections as in CI are nonzero for every positive r. In singular bases the free part of C into the orthogonal complement of ran A is arbitrary and A* C ranges over all Hermitian matrices supported on the row space of A. Thus kernel dimension is constant.

### Weighted inertia

For each site ratio on the mesh 12/16 through 16/16 the replay forms the real and imaginary commutator matrices exactly in physical occupation coordinates. As in CI each Hermitian variable represents both ordered entries, with opposite signs for imaginary parts. The input norm diagonal W adds supported weights of these entries, counting a diagonal once. The output Gram H sums row outer products weighted by their supported input probabilities, dividing by 1+r² for normalization. Both norms omit the same factor 25 to the power minus the site count. The script skips absent variables, which contribute only negative directions to H−δW.

Exact row elimination gives rank, and symmetric elimination on H−δW counts positive pivots with no zero pivot. By congruence with W to the power −1/2 the count equals the number of squared singular values above δ. It equals the rank in both real sectors at every grid point for δ=1/25, using 1/16 at balance. Site permutation covers reversed grid pairs. The nearest grid ratio differs by at most 1/32. The orbital derivative in r has norm 1/(1+r²)≤16/25. By [AQ](GRADED.md) the stacked map moves by at most √10·16/(25·32)<1/10. Singular values change by at most the operator norm difference by the min-max formula. Constant rank therefore proves the claim.

## AP1827CL · PROVED · Quantitative lift

Use CI's D,P,T_i,G and the above ratios. At η=4/5,

    √J ≤ √(5/9−G/(720N)) + C √(D/N),

with C=160000 for independent ratios and C=7000 when all are balanced.

### Ideal part

Use [CD](FULL-TRIPLES.md) on the exact intersection P. The replay repeats its two endpoint and two orientation checks subtracting (t+f)(3−t−f)/300 from the local surplus polynomial. All 81 terminal boxes pass, giving G/720 after normalization by g/η²=5/12. The frozen triple tests are represented in the actual triple norm by multiplying balanced donor columns by the ratio of balanced to actual input weight and the imbalance square root of [CA](PARTNER-ODDS.md). Each ratio is at most 1/(1−7/25) since the branch probability difference is at most 7/25. Before rescaling a partner row removes a single with multiplier of modulus at most one and a contracted swap row of norm at most one. A flag row removes a flag and swaps singles with multiplier at most (g/k)(5/3)=1/2. Consequently each embedded donor, extended by zero on other triple inputs, has column norm ≤2. These maps still preserve triple support. CI's descent holds verbatim since projected pairs remain nonzero orthogonal and the removed component of each pair remains proportional to a partner. The density stays diagonal in the chosen singles and intact pairs. Thus the ideal projected estimate holds.

### Centered repair

Write L for the maximum norm of the minimum-norm correction map, the pseudoinverse of the adjoint stacked derivative. Use L=10 in general, L=5 at balance by CK. For a fixed site the sum of squared norms of its centered correction columns is bounded by (100L)². Indeed the local functional costs at most 1+2√5·3√3 by Cauchy over nine entries of the local projection block. An edge costs at most 2√5·√18 times the Euclidean norm of the eighteen ordered entries. Their squared masses summed over neighbors total at most six by projection idempotence. Apply the correction map and CI's centered overlap count. This gives at most √15·100L√D in norm.

### Identity repair as a block operator

Let B_ij denote the odd column left at j by the identity component at i of its edge correction. We bound the map from real scalar inputs z_i to the list Σ_i z_i B_ij in the direct sum over j. Use canonical site coordinates, with i first on each edge. In an auxiliary map set the ratio at the correcting site i equal to a common parameter s in the correction operator only. Keep all original donor columns and physical recipient orbitals fixed. Thus for each j the real linear operator processing the edge functional into its identity component is independent of i. Suppose these processing operators have norm ≤M.

For the orientation with donor i, combine the three donor columns times z_i across all i by the off-diagonal blocks of P. This matrix has norm ≤2 by removing the block diagonal. The input list norm is at most 2√3 ||z||. The same bounds hold for transposes and conjugates. At j the three combined columns pair with three recipient derivatives at cost at most √15 times their list norm by AQ. Hence this orientation costs ≤12√5 M ||z||. All combinations are in common full-site column coordinates before taking real parts.

For donor j, first combine the three physical recipient vectors at i times z_i by the same routing operation. The starting list norm is √3 ||z||. At j each resulting vector specifies one derivative paired with a donor of norm ≤2. Cauchy gives a factor 2√15. Again the cost is ≤12√5 M ||z||. The fixed ordering and graded adjunction allow the routing coefficients to be absorbed into either input before applying the real linear operator. Thus 74M bounds the combined norm with room to spare.

To restore the actual ratios, start at 3/4 and integrate the derivative of the processing map in s, masking inputs by 1_{r_i≥s}. Masks contract. For a constant-rank map A the derivative of its pseudoinverse B is

    −B A' B + B B* (A')* (I−AB) + (I−BA)(A')* B* B.

This follows by differentiating ABA=A, BAB=B and self-adjointness of AB and BA on their range and kernel blocks. Differentiability follows locally by factoring through independent columns and using the ordinary full-rank inverses. Here A is the adjoint derivative and ||A'||≤√5. The identity projection is fixed in physical coordinates. The resulting effective M is at most 10+(1/4)·3·100√5≤180, or simply 5 at balance.

Finally expand w_i=(I−R)u_i in a real orthonormal coordinate basis of the complex orbital space. Applying the block bound coordinatewise gives squared coefficient norm ≤(74M)²D before taking derivative adjoints. For each j the adjoints acting on its odd column with identity elsewhere have norm ≤√5 for a single complex unit orbital. For a list over different orbitals, exterior sites are orthogonal by centering, but orbitals at the same site may overlap. Use Cauchy over the eight real coordinates per site, including j. Different exterior sites give different centered supports containing j, and the j-only term is orthogonal to them. At most two j labels share a support. Thus the safe norm factor is √80, rather than √10, for arbitrary column lists.

Adding the centered cost to √80·74M√D and dividing by η gives the displayed constants by the two-axis triangle inequality. The smaller preliminary constants were discarded because the scalar orbital norm alone did not price arbitrary lists of columns.

## AP1827CM · PROVED · Stress family

Repeat CJ with each u_i chosen independently in CK's interval, and the remaining local basis chosen in its orthogonal complement. The rank and G=81/5 are unchanged and D=20ε. The same square-root comparison gives strict exclusion at

    0 < ε < (G/720)²/(4·27·20·C²).

This includes 10⁻¹⁵ at balance and 10⁻¹⁸ with independent ratios. These are sufficient mathematical tolerances, still far from device validation. The estimate need not resolve vanishing G or substantial leakage. The next step is to bound the actual directional cost of the repaired edge tests instead of the entire inverse.
