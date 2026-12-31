# CLOSED · Store a population as well as a coherence

## Record check

[Logical reduction](../phase-137-sequential-disk/FINAL-MEMO.md), [drift model](../phase-142-predictable-memory/FINAL-MEMO.md), [sources](bibliography/). The encoding restriction in SQM3 is changed. Priority OPEN.

## PAM1 · PROVED · Exact central trace after unitary encoding

Use SQM1 at h=0 and fixed transmission, with match probability p and scale k. After reading the first sector label, encode the surviving qubit by any unitary U, store once through population-preserving dephasing Λ of known coherence γ, and permit any joint POVM with the second input. Allow classical mixtures of such encoders. No intermediate filtering instrument, extra coherent path or preshared entanglement is used.

On a match the center is I/4. Up to conjugation the perturbation is k/4 times h A⊗|1〉〈0| plus its adjoint, A=Λ(U|0〉〈1|U*). Refine the effects to rank one of weights b and unit vectors x⊗|1〉+y⊗|0〉. Each contributes b k² |x*Ay|² to the two-coordinate Fisher trace. For nonzero x,y,

    |x*Ay|² (1/||x||²+1/||y||²) ≤ ||Ay||²+||A*x||².

The parenthesis is at least four and zero components contribute nothing. Completeness sums the two outer products separately to identity, hence the trace including flags is at most p k² tr(A*A)/2. This covers arbitrary effects by refinement and conditional score averaging, also with integrals in place of sums.

The squared diagonal mass of U|0〉〈1|U* is 2q(1−q)≤1/2 with q=|U₀₀|². Total squared mass is one. Therefore the upper bound is

    p k² (1+|γ|²)/4.

Take U Hadamard, correct the known phase and undo U. The effective channel is a random logical bit flip of probability (1−|γ|)/2. Measure the odd and even logical sectors separately on a match. Both have probability 1/2. The odd logical coherence is weighted by a₊=(1+|γ|)/2 and the even by a₋=(1−|γ|)/2, with a known reversal of orientation in one basis. Resolve the ± superpositions in each sector along the same target axis n, ordering the even basis by the image of the odd basis under the flip. The conditional sign means are k a₊ n·h and k a₋ n·h. Their central Fisher trace is the upper bound. Randomizing axes with labels and thinning yields every positive semidefinite matrix with trace at most that bound. No absolute phase standard for the sources is required, but the logical operations are trusted.

Thus every nonzero known coherence improves on the central classical trace. At zero coherence this is exactly the classical limit. The direct encoding in SQM3 discarded this protected component.

## PAM2 · PROVED · Sharp robust central test

Let the unknown multiplier be drawn from a compact set S in the complex unit disk, allowing hidden mixtures independent of the current control choice. Let d be the distance from zero to its convex hull. Consider the worst central squared slope divided by null variance of a fixed real statistic along a specified unit direction. Null centering and variance must hold for every multiplier. This is a local sensitivity benchmark, not a claim of unbiased inversion under unknown gain.

A least-norm hull point is realized by a hidden mixture, so PAM1 and score Cauchy–Schwarz upper bound the guarantee by p k²(1+d²)/4. For d>0 align that point with the positive real axis. Every allowed multiplier then has real part g≥d by differentiating squared distance along the segment from the minimizer. For d=0 use any axis. Random X conjugation of the aligned physical channel yields real g. Use PAM1 with fixed sign weights (1±d)/2 in the two sectors and zero off match. The null variance is p(1+d²)/4 and the slope is p k(1+dg)/4. This proves equality, including d=0. All operations are fixed independently of the realized multiplier. Predictable selection from S also gives the same per-trial null bound with private fresh randomization.

For known modulus r and phases in a symmetric arc of half width α∈[0,π], d=r max(0,cos α) by the endpoint chord up to π/2 and the antipodal pair thereafter. For completely unknown phases even unit modulus need not guarantee a gain. If zero is in the hull, independent mixing to zero makes storage a population measurement followed by preparation. Then any first instrument followed by that single memory channel and classical communication produces separable effects, so this negative conclusion extends beyond the unitary encoder class.

## Boundary

The robust statistic can have unknown slope away from the null. The next test is a finite-risk estimator that uses both sectors and calibrates that slope without assuming perfect knowledge of the stored phase.
