# Physical trace of the common plus receiver

## Record check
[Design](DESIGN.md), [screen](bibliography/), [BM1826D](BALANCED-BOUND.md). Reopen the six-copy test by retaining the actual output state, including all inter-copy constraints. The shorter banks are consistency controls chosen after the target. Priority OPEN.

## BM1826E · PROVED · Exact compression recurrence

Use the center of [1819](../phase-1819-shared-disk/FINAL-MEMO.md) at η=4/5. For n active copies retain both minus modes on each copy and the two normalized common plus sums. At n=5 discard a sixth copy completely, so the retained rank is 12 of 24. A partial trace over that independent copy contributes neither signal nor tangent.

Order the two plus modes before the two minus modes on each copy. The original branch orbitals are (plus ± minus)/√2 in each rail. In masks 3,9,6,12 (increasing occupied indices in each wedge) the two determinants have coefficient vectors (1,1,−1,1)/2 and (1,−1,1,1)/2. Multiply their equal mixture and the two transverse half-cross terms by 16/25, the probability of both surviving. Store the imaginary derivative divided by i, with the sign convention of the code. Vacuum has weight 1/25 and each single 2/25, with zero derivatives. This gives exactly the site table in units of 1/25.

In the recursion use the arithmetic mean orbital b of k plus modes of the same rail, of squared norm 1/k. For a new plus orbital a put g=(kb+a)/(k+1), d=b−a. These are orthogonal with squared norms 1/(k+1) and (k+1)/k. Expand

    b=g+d/(k+1),   a=g−kd/(k+1).

The difference mode will be traced. Prior discarded modes remain orthogonal to the enlarged retained space so may be traced immediately. Move the new plus operators across the old minus operators independently on ket and bra, paying the parity of each crossing. Expand the four plus inputs by wedge multiplication in the order difference rails then mean rails. Keep equal difference occupations on both sides. Each occupied difference contributes 1/[k(k+1)] after combining the two denominators with its squared norm. The integer recursion clears two such denominators each step and removes the common gcd. Tensor products obey the product rule for the two first derivatives. This gives the physical channel, without assigning an independent classical outcome to a mixed mode.

## BM1826F · NUMERICAL · Exact rational Fisher certificate

[Program](checks/physical.py) and [transcript](experiments/physical.txt). In the final orthonormal basis let D be diagonal with entries n^(−j/2) for j occupied mean orbitals. The state and derivative are D R D /d and D T D /d for integer tables and common denominator d (restore i on the second derivative). Solve for a score D S D in the same coordinates,

    R D² S + S D² R = 2 T.

No irrational numbers remain. The code scales both sides by d n². Simultaneous permutation of minus sites permutes words with wedge signs, while the common plus modes stay fixed. Sorting the ket-bra site pairs produces signed orbits, with odd stabilizers forcing zero entries. Starting on derivative support, close under the two matrix products, solve by rational elimination with free variables zero and check the residual. The final check does not assume that the orbit reduction was complete. It expands the solution by all n! permutations, computes both products over the full word basis including zero-target entries, and requires zero integer residual. Reverse traversal uses symmetry of R to replace the source column weight by the appropriate destination weight. The quotient is exact since the stored coefficient already contains the original column factor. The full matrices have dimension 4096 for the target.

The symmetric logarithmic derivative information is the Frobenius pairing of the derivative with the score. With the imaginary factor removed from both, this is Σ T_ij S_ij D_i² D_j²/d. A solution may be Hermitianized without changing this real pairing. Any difference of two solutions is supported on the kernel-kernel block by diagonalizing the positive state, and has zero pairing. Complex conjugation fixes the center and flips just the second tangent, so the off-diagonal real information is zero.

The resulting absolute directional informations are in [2.277437803,2.277437804) and [1.301168255,1.301168256). Dividing their sum by 2·6·(4/5)² gives

    0.465964330 ≤ J < 0.465964331 < 5/9.

This is the normalized directional trace average, an upper bound on the weaker axis of any shared measurement. It need not be the performance of a single finite decoder. [SR1824C](../phase-1824-shared-rigidity/FINAL-MEMO.md) explains the asymptotic meaning with repeated conjugate and rotated partners. The same calculation checks normalization and traceless tangents for n=1 through 5 and returns 16/25 for each one-copy direction.

## BM1826G · NO-GO · Common sums through five active copies

For each n=1 through 5 the summed Fisher information divided by 2η² per retained mode is strictly below 5/18. For n=2 the largest such ratio among these banks is between .252257654 and .252257655. Independent direct sums of these banks, unused copies and optimal independent local planes therefore cannot beat 5/9 at half budget, even with arbitrary joint decoding, by additivity of the directional quantum informations and SD1819A. This excludes the proposed six-copy witness. It does not exclude other balanced planes or arbitrary larger correlated networks.

Next test how the discarded plus subspace couples two donor blocks at once. The relaxation in BM1826D loses those consistency conditions. The phase remains OPEN.
