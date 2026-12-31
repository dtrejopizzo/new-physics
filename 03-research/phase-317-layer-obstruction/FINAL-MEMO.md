# CLOSED · Fourteen states fail for every routing rule

## Record check

[316-1](../phase-316-adaptive-cuts/FINAL-MEMO.md) reopens by a necessary condition independent of the encoder. [Search](bibliography/). Priority OPEN. The joint moment test was added after single-coordinate pruning stalled.

## LAY1 · PROVED · Projection test

Use four nonnegative counts at fixed total depth, adding any unit vector. The [check](checks/layers.py) extends the even-denominator exclusion of [ESC1](../phase-315-four-scores/FINAL-MEMO.md) through 25. Thus these counts faithfully represent distinct score sums through every depth used here.

Fix one count. A layer of size n>0 expands within that layer by three letters, equivalent to adding the origin and two coordinate units on a plane. Its output size is at least

    f(n)=n+1+ceil((sqrt(8n+1)-1)/2),   f(0)=0.

Indeed compress both axes as in ESC2. For decreasing positive row lengths l₁,…,l_h the excess b equals 1 plus the sum over i=2,…,h of max(1,l_{i−1}−l_i), plus l_h. Thus b≥i+l_i by telescoping the tail, so n≤b(b−1)/2. The integer square root formula in the check implements this inversion.

For consecutive occupied layers of sizes a the expanded profile dominates u_i=max(f(a_i),a_{i−1}) including the terminal layer and using exterior zeros. Deleting gaps can only decrease total lower cost, strictly at each gap since separate contributions become a maximum. The recursion gen lists every positive composition with cost ≤2n by charging each term then the terminal carry. For n=10,13,14 minimum cost equals 2n. Hence a size-n node under a cap n on both children has no gaps, exact profile u and two size-n children.

Start with the cost-feasible profiles (one remaining round). For each additional round require a coordinatewise split of u into two surviving profiles after deleting zeros. Allowing internal zero deletion only relaxes necessity. The [receipt](experiments/layers.txt) gives n, initial count, minimum cost then successive survivor counts. At 10 and 13 two rounds are impossible. At 14 four rounds leave only

    (5,5,3,1), (5,6,3), (6,6,2), (9,4,1).

Subtract the four coordinate minima at the parent. Every point has the same remaining total k≥3 since total two or less allows at most ten points. Writing m(a)=Σ i a_i from index zero, the four moments must sum to 14k. Each minimum stays unchanged upon expansion, so the four expanded moments must sum to 28(k+1). Enumeration of all unordered quadruples with repetition gives zero solutions. Thus four rounds are impossible under cap 14 from size 14. At 15 and 16 the relaxed test retains profiles with slack and gives no conclusion.

## LAY2 · PROVED · Horizon accounting

Suppose cap 14 works through depth 17. Then through depth 13 all nodes have size ≤13 by LAY1. Through depth 11 they have size ≤12 by the same test at 13. This contradicts the eleven-round obstruction ESC2. By [FME1](../phase-314-finite-memory/FINAL-MEMO.md) this applies also to quantum memory after the fixed iid classical measurement with free public history and one immediate bit. Together with ACT2 the minimum dimension lies in [15,19].

## OPEN

Test 15 and 16 with slack shared across the four projections. A surviving profile alone supplies no encoder. No change to the raw electron measurement or physical bandwidth is assumed.
