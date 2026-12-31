# CLOSED · Simultaneous information under balanced passive pooling

## Answer and scope

**BM1826K · PROVED · Coupled penalty.** The two directions of an inter-copy transition admit one positive quadratic majorant, even if both local branch combinations mix. Its derivation below does not require balanced blocks.

**BM1826L · NUMERICAL · Certified consequence.** Under the balanced condition below, the normalized directional Fisher trace average J is at most 277/500 = .554 for every batch. Hence no plane in this class improves on the unrestricted independent-plane benchmark 5/9. This is an upper bound, not a claim of attainment. The benchmark itself uses rank-three local planes outside the balanced class.

Use the [1824 experiment](../phase-1824-shared-rigidity/FINAL-MEMO.md) at the center of the continuous disk of two-electron coherences on disjoint positive-band chiral packets, equal vacuum aperture transmission η=4/5. N copies undergo fixed passive mixing with empty extensions before retaining 2N modes. Grant any collective decoder. J is the sum of the two directional quantum informations divided by 2Nη². A shared classical Fisher matrix has smaller or equal trace by directional comparison, and its least eigenvalue is at most half its trace. These statements are local and do not assume global minimax equivalence.

Take a rank 2N missed signal projection R as in [1825](../phase-1825-pooling-window/FINAL-MEMO.md). Each four-dimensional diagonal copy block Q must have equal scalar diagonal branch blocks and a cross block proportional to a unitary, with arbitrary proportionality and basis per site. Its two eigenvalues x≥y each occur twice. The condition is on these compressions, not on the off-copy matrices. The result also covers recorded mixtures of such designs.

## Record check

[Design](DESIGN.md), [screen](bibliography/). The [initial relaxation](BALANCED-BOUND.md) failed on a realizable plane. Its [physical trace](PHYSICAL-TRACE.md) was below the benchmark. [Reverse transitions](REVERSE-TRANSITIONS.md) treated one fractional plane. This reopens BM1826I–J because both planes may now be fractional. The final coefficient was chosen after checking the original target. Priority OPEN.

## Joint cost of reverse transitions

Retain the local dual of PW1825B. Let h=η²/2. In each donor use the local lowering basis of BM1826I. The D coordinate removes an orbital from its supported intact pair, V removes it from a single, with the actual signed annihilation entries. Normalize these two maps to equal squared norm h by multiplying the V basis by two. Thus the V coordinate of a test is half its raw amplitude. C denotes the opposite-branch removal, also of squared norm h. In the following off-copy costs divide by h.

For ordered donor and recipient sites and orbital indices i,j let u=(u_D,u_V) be the complex coefficients multiplying the normalized transitions out of i into j after contracting the test with the off-copy projection columns. Write v for the reverse coefficients out of j into i. Pairing only with Hermitian score residuals combines opposite matrix entries. Indeed for occupation words X,Y of weights p,q the squared cost of the real functional from entries a on X to Y and b on Y to X is

    |p a + q conjugate(b)|²/(p+q).

This follows by optimizing the conjugate pair of test entries in the weighted norm. Ignore zero denominators. For a fixed change the donor and recipient orbitals are determined. A spectator string has the same weight factor in both orientations. The signs for ordinary hops reverse by adjunction, so the mixed term has positive sign in the signed basis. C never has a reverse and costs α=43/25 by PW1825A.

For the two ordinary orientations the total is

    u* B u + v* B v + 2 Re(uᵀ K v),
    B = diag(43/25,199/150),    K = [[1,2/5],[2/5,9/50]].

The direct terms are precisely those in BM1826I. To verify K let the donor input probabilities for D,V be h,h/4 and the recipient vacancy probabilities for the reversed type D,V be h/4,h/8. Let r_D=4, r_V=2 and n_D=1, n_V=2. For type i to type j set p equal to the product of the donor and vacancy probabilities, q=p r_j/r_i. Then the cross coefficient is

    p q n_i n_j (1+r_j)(1+r_i) / ((p+q)h).

The factors 1+r come from the two orders in the commutator dual. Unsupported recipient outputs have no reverse. Substitution gives the displayed entries, including the mixed D,V term.

Since det K=1/50 and the diagonal is positive, the squared norm of u−conjugate(v) in K is nonnegative. The combined cost is therefore bounded by the sum of individual costs with matrix

    M=B+K=[[68/25,2/5],[2/5,113/75]].

The same bound holds in complex bases without a shared phase convention. No factor of two is added when summing over ordered pairs. In particular this approach needs no asymmetric weights. It preserves the relative sign of D and V within a donor, which independent scalar penalties discarded.

When recipient coefficients are summed, the Gram matrix of the off-copy columns is Q−Q². Since the same M acts on every orbital and D,V are the two charge restrictions of the same annihilator, unitary basis changes within the branches rotate their orbital labels together. Thus PW1825B applies with α on C and M on the normalized D,V pair. For clarity, the penalty is formed by applying the orbital factor of Q−Q² to the test list first, then summing the M forms over its output rows and the removed orbital labels. Same-copy adjoints are unchanged. This proves the majorant for arbitrary contractions occurring in the physical projection.

## Reduction and interval certificate

Complete the squares as in BM1826A. For each missed-block eigenmode with eigenvalue q the directional variational objective subtracts q/(1−q) times the commutator energy in the inverse cost, with the zero-commutator constraint at q=1. The coupled form is invariant under simultaneous SU(2), branch exchange and conjugation. In balanced coordinates the local two-axis sum is unchanged by the branch basis rotations because the optimum is a quadratic form on the real score space. Use the even and odd variables of BM1826B. For s=+1,−1 and q=x,y replace the same-branch and vacuum squares there by

    (l,z) M⁻¹ (l,z)ᵀ,    l=d−a−s c,    z=(f−d−s e)/2.

The opposite term stays (e−s b−c)²/α. In the imaginary score a=d=f=0. The relative sign matters: on the first branch the same-branch derivative is −i s c and the vacuum derivative is −i s e before V normalization, with the opposite branch sign reversed in both. The positive base diagonal, two linear systems and elimination rule are given in [the program](checks/coupled.py).

For their mean F, the exact [transcript](experiments/coupled.txt) certifies

    F(x,y) ≤ (277/500)(2−x−y).

At x,y≥4/5 the pure C test of BM1826C still works as it has no D or V component. Else monotonicity of both optimized forms allows an upper value at the lower corner and a lower affine target at the upper corner. Closed squares including unit endpoints are therefore covered without an inverse at q=1. The ordered triangle is exhausted by 1082 rational comparisons, four corner cells and sixteen cells above the diagonal covered by symmetry. The replay also checks 9216 ordered direct and reverse Gram comparisons on the occupation basis, including all three transition types and both choices of donor. Since Σ(2−x−y)=N, summing proves the stated bound. A trial target .553 failed the chosen subdivision-depth test. This is not evidence of an attainable excess over .553.

## Limits and next dependency

The answer closes the balanced question, including arbitrary numbers of copies and intermediate mixing. It excludes neither unequal diagonal branch blocks nor unequal cross singular values. A direct sum with independent rank-three and rank-zero blocks cannot improve 5/9 by [1819 A](../phase-1819-shared-disk/FINAL-MEMO.md) and additivity. Next test the coupled local majorant for general four-mode contractions, beginning at perturbations of rank-one missed projections where the independent bound is tight. The general shared frontier, hardware and priority audits remain open.
