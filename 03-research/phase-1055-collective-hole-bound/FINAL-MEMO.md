# CLOSED · Adaptive rank, hidden annihilators and an occupation tail

## Record check

[Design](DESIGN.md), [search](bibliography/), [certificate](checks/holes.py), [receipt](experiments/holes.txt). Reopen [1054](../phase-1054-optimal-silent-skip/FINAL-MEMO.md) route 1 with collective choices. The earlier single-pair slice argument is replaced by an approximate equality estimate. Priority OPEN.

## CHB1055A · PROVED · Absolute Fisher deficit for adaptive access

Use N projected triples with 0<d<1 and signed arm generator as in [1052](../phase-1052-mixed-bank-frontier/FINAL-MEMO.md). All results here concern nominal classical Fisher information at zero, with no assertion of thermal Fisher continuity. Grant the planes and all fixed spectators as in [1050](../phase-1050-adaptive-partner-access/FINAL-MEMO.md). Slice out the independent spectator. Consider finite adaptive classical trees with arbitrary retained quantum memory. Each leaf effect belongs to the CAR of the modes accessed along that path. No coherent superposition of query addresses. Twirl effects under total charge, preserving the full probability functions and the path subalgebras. Effects and their square roots are then even, so they commute with every annihilator on an unqueried direction.

Fix an M-dimensional subspace U of the partner index space. Assume every leaf leaves at least r≥1 orthogonal directions of U untouched, possibly different at each leaf. That is, U intersects the orthogonal complement of the leaf query span in dimension at least r. Let X be binomial with parameters M,d. Then for transcript information J,

    Δ = 3Nd/4 − J ≥ C(d) E[(r−X)₊]/r,
    C(d) = (3/8) q / (1+√(q/2))²,    q=d/(1−d).

In particular the bound needs no common hidden direction. The occupation variable concerns a mathematical trace, not a preliminary measurement.

### Proof

Write ρ for the product state. For unit index h write a(j′_h) for the annihilator of the partner mode and c_h for the orbital of OSS1054A extended linearly across slots. Z is the sign involution on indices. Take L to be the number-conserving symmetric score obtained by second quantizing the one-body map taking c_x to i√3 b_(Zx)/2 and its Hermitian adjoint on the b bank, zero elsewhere. This extension may have a kernel-to-kernel block on Fock space, irrelevant to the score equation. Indeed the support is the exterior algebra of the s,a banks with independent occupation d. On it the derivative map is exactly twice i times the off-support generator as in OSS1054A. The squared expectation is 3Nd/4 since the b bank is empty and distinct output b modes are orthogonal.

Put A=a(j′_h). The CAR identity [a(f),dΓ(l)]=a(l f) for Hermitian one-body l follows on each creation-annihilation monomial (annihilation antilinear). Since j′_h=(a_h−b_h)/√2, on the support the commutator [A,L] equals a phase times √(3/8) a(c_(Zh)). Here a_h denotes the occupied orbital, not the annihilation operation. The term annihilating a b orbital vanishes. For any unit occupied-bank orbital x,

    a(x) ρ a(x)* = q ρ (I−n(x)),     A ρ A* ≤ (q/2) ρ.

The first identity follows in an occupation basis containing x, since the remaining occupations are independent and the state invariant under occupied-bank rotations. The second follows from the empty b bank.

For leaf effect E with real score l (zero at null leaves), let D=√E (L−l). The squared Hilbert–Schmidt norm δ_E of D√ρ sums over leaves to Δ by expanding the score equation. If h is hidden at this leaf, then

    √E [A,L] √ρ = A D √ρ − D A √ρ.

The norm is at most (1+√(q/2))√δ_E by contraction and the order inequality. Squaring and using the exact occupied-bank identity yields

    δ_E ≥ C(d) Tr E ρ (I−n(c_(Zh))).

Choose r orthonormal hidden directions separately at each leaf and average. The sum of their hole projections is bounded below by (r−Xop)₊, where Xop counts all c orbitals in ZU. Indeed extend the r vectors to a basis of U and diagonalize all these occupation numbers together. All count operators here commute with ρ, so the inequality survives multiplication by ρ and tracing against E. The common lower operator permits summing effects to identity despite adaptive selection. Xop has the stated binomial law. This proves the claim.

## CHB1055B · PROVED · Finite obstruction and asymptotic thresholds

At d=4/5, C(d)>1/4 since 3+2√2<6. For arbitrary collective directions take M=N, r=N−k with a hard path cap k<N. Even r=1 costs at least C(d)(1−d)^N. Thus the exact finite projected minimum for attaining the full nominal score is N, since opening everything and measuring L suffices. This is a uniform positive deficit for each fixed N, potentially exponentially small. A randomized mixture independent of the parameter cannot evade it by conditioning on the random seed.

For growing N the stronger floor C(d)(1−Md/r) follows by dropping the positive part. Thus an absolute deficit tending to zero requires liminf k/N ≥ 1−d, or 20 percent at the specified transmission. For the architecture first opening all symmetric partners on N/2 opposite-label pairs, choose U to be the antisymmetric bank, M=N/2 and r=N−k. Even arbitrary subsequent collective rotations and selection require liminf k/N ≥ 1−d/2. For example N=100000 gives a deficit above 1/36 at k=10000 unrestricted or k=55000 with mandatory symmetric access.

Conversely for the symmetric-first architecture any fixed fraction above 1−d/2 suffices for absolute deficit tending to zero. Choose fixed weak-filter parameter e as in OSS1054B leaving strict slack. The uncapped score is exact. On overflow merge all outcomes into one flag. The removed Fisher contribution is bounded by (N/√e)² times an exponentially small binomial tail as in APC1053D. This tends to zero even without dividing by N. Hence the infimum asymptotic fraction in this architecture is exactly 60 percent at d=4/5. This infimum statement does not decide the exact rounded boundary schedule.

## Limits

For unrestricted adaptive partner access the corresponding infimum is bracketed by 20 and 60 percent. The lower bound concerns absolute loss, not loss divided by N. Neither it nor the finite obstruction proves a positive fractional loss at large N. The thermal finite-risk separation of 1054 remains a separate statement. Next examine whether forced opening of the symmetric bank can be avoided by first processing the planes alone.
