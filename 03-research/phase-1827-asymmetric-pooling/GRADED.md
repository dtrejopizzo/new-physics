# A graded derivative estimate joins the strips

## Record check
See [design](DESIGN.md) and [screen](bibliography/). Reopen [AP1827AP](TRAFFIC.md) by changing the operator estimate behind every price. The previous negative result for the old trial stands. The first trial at reference fraction zero failed the subdivision test at the second endpoint on [0.94,0.97]. This is inconclusive. The final fraction 1/6 was selected after inspection.

## AP1827AQ · PROVED · State-norm derivative
Use exactly the product center of [EQUALITY](EQUALITY.md). For an arbitrary one-particle vector f the graded derivative on columns has operator norm at most √5 times ||f||.

Indeed identify the state Hilbert space of columns with Hilbert-Schmidt maps from the support to full Fock space by T ↦ Tρ^(1/2). Write P for the parity superoperator (conjugation by fermion parity on the two spaces), L for left multiplication by a(f), and R for right multiplication by B=ρ^(−1/2)a(f)ρ^(1/2) on support. Annihilation preserves support. The derivative is L−RP. Both L and R anticommute with P and commute with each other's adjoints. Consequently the anticommutator of the derivative with its adjoint is exactly

    {L,L*} + {R,R*} = ||f||² I + right multiplication by {B,B*}.

On one site write f_i=g⊕h in the two branch planes. The dressed map lowers singles to vacuum by √2 times the annihilation row and lowers the two intact pairs to singles by twice their contractions with g,h respectively. The two latter vectors have disjoint branch supports and each is orthogonal to f_i by antisymmetry (annihilating twice gives zero). Thus on singles the anticommutator is the sum of three rank-one positives with orthogonal ranges and norms 2||f_i||², 4||g||², 4||h||². On vacuum it is 2||f_i||² and on pairs it is diagonal with entries 4||g||² and 4||h||². These formulas include zero vectors. Distinct dressed site operators anticommute with each other's adjoints by product dressing and local parity. Summation bounds {B,B*} by 4||f||² I. Dropping a positive square proves the estimate. Restriction to even Hermitian tests cannot increase the norm.

## AP1827AR · PROVED · One price throughout
In [AP1827AN](TRAFFIC.md) allow all active x_i independently in [0.94,1], all feasible y_i in [0,1], and arbitrary routing with the same matched local plus hypothesis. Then the normalized central two-axis mean at efficiency 4/5 and retained rank 2N satisfies

    J ≤ 5/9 − Σ_{i≠j}|A_ij|²/(25N).

In [ROUTING](ROUTING.md) the endpoint error is a commutator on even tests. Its squared cost factor is now 5 times the squared lift length 2(1−x_i)/x_i times the endpoint multiplicity two. Orthogonality is unchanged. Hence in [REGULAR](REGULAR.md) use ρ=20(1−l)/l with l=47/50 for every edge. This step precedes the reciprocal majorization, so the Gram and both sign checks must be recomputed.

The [replay](checks/graded.py) does so and repeats the cleared polynomial identity of AP1827AN with r=1/6, fee 1/25. Degrees and boundary limits are unchanged since the matrices are constant positive definite throughout. It proves nonnegativity on the entire rectangle with seven Bernstein leaves at b=0 and one at b=1, see [output](experiments/graded.txt). The summed accounting identity gives the claim even across the former cuts. This leaves low flags mixed with high flags and arbitrary local eigenspaces unresolved. The derivative lemma uses the support and weights of this center, so extending it to an interacting background requires a separate dressed anticommutator estimate.
