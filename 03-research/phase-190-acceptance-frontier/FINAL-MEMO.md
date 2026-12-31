# CLOSED · A delivery floor can reward uninformative outputs

## Record check

[Perfect completeness and notation](../phase-189-optimal-rejection/FINAL-MEMO.md), [sources](bibliography/). Route 189-1 reopens by requiring minimum delivery. Priority OPEN.

## ACF1 · PROVED · Exact flagged frontier

Keep the ORJ1 model, q=2^(n−1), d=2^k, 2≤d≤q. Require probability at least a in [0,1] of output in the logical sector for every joint channel and every input. This constraint measures delivery, with wrong outputs charged by the distance to ideal erasure. Put

    u = 1−1/d²,    v = 1/(q²−1),    p₀ = (qd−1)/(q²−1).

The minimum worst distance is exactly

    u (max{a,p₀}+v).

Indeed ORJ1 already forces u(p₀+v). For its same adversary F, let p_F be delivery probability on the logical Bell experiment. Under B the accepted output is product with a maximally mixed reference, so the delivered-but-orthogonal event has probability u times delivery. The decomposition B=P/q²+(1−1/q²)F and perfect transmission on P therefore give event probability u(p_F+v) on F. Since p_F≥a and no ideal erasure ever passes this test, the second lower bound follows.

Use the ORJ1 random code. The physical Pauli after the private channel reduction has three cases.

1. Identity and global parity pass perfectly.
2. A fault anticommuting with global parity has negative parity syndrome, hence is recognized. Deliver the maximally mixed logical state with probability a and otherwise erase.
3. A commuting nontrivial quotient vector has zero syndrome with probability p₀, by counting the 2^(2(n−1)−r)−1=qd−1 nonzero vectors in the orthogonal space in ORJ1. Accept this syndrome as before. When parity is positive but another syndrome is nonzero, deliver the maximally mixed logical state with probability (max{a,p₀}−p₀)/(1−p₀), otherwise erase. When p₀=1 this extra case is absent.

The decoder needs only syndromes, not the fault label. For a fixed error in case 3 the original accepted nontrivial logical component has weight β=u(p₀+v). Extra delivery of weight max{a,p₀}−p₀ costs at most u times that weight: complete logical mixing is the uniform average of d² Pauli conjugations, one of them identity. The same argument bounds case 2 by a u. Comparing each branch with ideal erasure at its own pass probability and averaging proves the matching upper bound. This construction intentionally charges a maximally mixed output as delivered. It is a sharp diagnostic of the metric, not a prescription to report such outputs as recovered data.

## ACF2 · PROVED · Conditional obstruction

Suppose delivery probability is positive on every channel and input. Assess worst half trace distance of the normalized delivered state from the ideal logical input including the reference. On F and the Bell input the conditional error is at least u(1+v/p_F)≥u(1+v). This holds even for input-dependent success. It is achieved in the minimax sense by ACF1 at a=1, since the upper proof there compares to identity. Thus arbitrary faults leave no minimax conditional benefit from discarding if all channels must have some acceptance. In particular for a logical qubit the floor tends to 3/4 as n grows. This does not apply when some channels are excluded by independent experimental evidence.

The distinction is operational: a small accepted-map distance may coexist with nearly useless outputs conditional on passage under severe faults. Next require availability only on a physically justified class and distinguish evidence for that class from same-block postselection.
