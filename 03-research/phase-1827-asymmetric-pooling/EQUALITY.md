# Uniform local optimality of the independent equality family

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827J–K](COUPLED-BLOCKS.md) at zero starting gap. Use the donor proof of [TRACE](TRACE.md) only on the active sites. The constants below were selected for simple strict inequalities, not optimized.

## AP1827L · PROVED
At the center of the continuous disk in [1825](../phase-1825-pooling-window/FINAL-MEMO.md), η=4/5, fix any rank 2N retained signal projection K on 4N modes. Use N divisible by three and partition sites into 2N/3 active sites A and N/3 other sites B. Set

    t_i = Tr (I−K)_{ii},    δ_j = Tr K_{jj},    d = Σ_{j in B} δ_j.

If 1/2 ≤ t_i ≤ 9/5 on A and δ_j ≤ 1/32000 on B, every unit direction has quantum information bounded by

    I(K) ≤ η² (5N/9 − 17d/1000).

Equality in the weaker comparison I(K)≤η² 5N/9 occurs exactly for whole omissions on B and one balanced local omission per active site. The bound allows arbitrary intersite rotations satisfying the trace tests, with no assumed local vector in either plane. In particular every independent equality plane has an operator-norm neighborhood of radius 1/400 with no strict gain, uniformly in batch size. Indeed each formerly omitted orbital then has retained squared norm at most 1/400², and active traces change by at most 4/400. The directional result implies the comparison for J, without asserting that a shared classical record attains both quantum scores at finite N.

### Active functional
Write h=η²/2. Use the real state norm ||T||²=Tr ρ T* T on supported columns of the full product center. For a real linear functional use its Riesz representative in this space. A representative matching the tangent on even Hermitian retained tests bounds the quantum information by its squared norm, by completing the square. Number averaging suffices. The full directional tangent is a sum over sites.

For each active site subtract from its score the local donor dual of AP1827A with multiplier t_i/c_i, projected on Hermitian columns. This is legal because the subtracted functional vanishes on retained tests. Its pairing with the score before scaling is ht_i and squared norm at most hc_i. Distinct sites remain orthogonal by the wrong-branch rule in TRACE. Thus the representative Y for the active sum has squared norm at most

    2h Σ_A (1−t_i²/(2c_i)).

For t in the stated interval the guaranteed loss t²/(2c) is at least 1/6+(t−1)/8. Indeed c≤t²/2+1.72t+0.78 Tr Q² by TRACE for Q=(I−K)_{ii}. The maximum Tr Q² at trace t is t² up to one and 1+(t−1)² thereafter, by moving mass to the larger of two fractional eigenvalues until one reaches an endpoint. For t≤1, the resulting lower bound on [12t²−(1+3t)c]/t is (1−t)(3.84t−1.72). For t=1+s above one the lower bound on 12t²−(1+3t)c is s(4.12−1.28s−3.84s²), positive for 0<s≤4/5. All decimals are exact. At t=1 equality requires Tr Q²=1 and z=1/2, hence a balanced rank-one projection. Since Σ_A(t_i−1)=d,

    ||Y||² ≤ 2h(5N/9−d/8).

The part Y₁ changing any B-site charge has squared norm ≤ h(43/25)·16d. Indeed only transfers from active donors into B occur before Hermitian projection. Use the external cost of TRACE, t_i/c_i≤2/t_i≤4 and Σ_{i in A,j in B} ||K_{ji}||²_F≤d by idempotence. Projection only introduces reverse entries with the same sites. All remaining terms of Y are supported on A, with identity spectators.

### A two-derivative representative on B
At site j use ordered local pairs ab and ce, with vacuum 0. For Hermitian T the tangent is twice the real part, with a unit phase, of

    h Σ_s p_s ⟨0,s| a_e a_c T |ab,s⟩,

where s denotes spectator words with product probabilities p_s. Order the site first. Since a_e and a_c annihilate the input, replace a_e a_c T by the nested graded commutator {a_e,[a_c,T]}. For retained even T both vectors may be projected by K since missed annihilators graded-commute with the retained algebra. This expression with projected vectors defines a functional on all columns, using its real part as above.

The base matrix element functional without the two annihilators has norm at most √h by weighted Cauchy–Schwarz on inputs ab,s. Left multiplication by a(f) costs at most ||f||. Right multiplication costs at most √8 ||f|| in state norm. Indeed annihilation preserves support and the latter bound follows from the operator norm of ρ^(-1/2) a(f) ρ^(1/2) there. Each local dressed annihilator has norm at most 2||f_i|| since the single-to-vacuum and pair-to-single ratios of input to output weights are 2 and 4 on distinct charge sectors. The dressed terms are odd on separate sites, so their anticommutators with each other's adjoints vanish. Bounding the anticommutator of the sum with its adjoint by the sum of the two local product norms proves the claim. This also ensures all operations are well defined modulo null columns.

Split each projected orbital into its component at j and its exterior part. Their norms are at most δ_j and √δ_j respectively by positivity of K_{jj} and the projection identity. Each graded derivative costs less than 4 times the vector norm. Thus the three real representatives, grouped by number of external factors 2,1,0, have norms at most respectively

    32√h δ_j,    64√h δ_j^(3/2),    32√h δ_j².

### Orthogonality and interference
Use the raw representatives on all complex columns with the real inner product, without Hermitian projection on B. For k external factors the tested matrix entries of T have output minus input occupation −k at j and a total of k nonnegative increments elsewhere. This follows by moving each left annihilator to the bra as a creation and applying each right annihilator to the ket. The initial difference at j is −2. Thus for k>0 the negative site and k identify disjoint matrix positions, including for different donors. The k=0 representatives are local, even, and centered because the nested commutator kills identity. Hence they too are mutually orthogonal and orthogonal to the active-only terms. Only k=1 can overlap Y₁. This argument does not impose charge superselection on the decoder at individual sites.

Writing ε=max_B δ_j, the total B representative Z has

    ||Z||² ≤ h(1024+4096+1024) ε d,
    2|⟨Y,Z⟩| ≤ 2h·6·64 ε d,

using ε≤1 and 4√(43/25)<6. Consequently

    I(K) ≤ ||Y+Z||² ≤ 2h [5N/9 − (1/8−3456 ε)d].

At ε≤1/32000 the coefficient is at least 17/1000. If d=0, equality in the active estimate forces balanced rank-one missed blocks. Projection idempotence then forces every off-copy block to vanish. Conversely these independent triples attain the directional value by [FLAGS](FLAGS.md). This completes the proof.

## Boundary
The result excludes any infinitesimal improving rotation of these equality planes. It leaves open finite departures outside the trace region, including other allocations of the mode budget. Next optimize the active loss and inactive derivative estimates jointly over partitions, looking for a necessary finite redistribution for any global improvement.
