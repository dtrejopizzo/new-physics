# CLOSED · A 13 to 57 state bracket for the two-parameter electron receiver

## Record check

[314-1](../phase-314-finite-memory/FINAL-MEMO.md) reopens with the actual four scores of [SCM2](../phase-312-score-memory/FINAL-MEMO.md). Use its symmetric .1 independent readout flips, iid copies, slope zero and intercept 1/2. The measurement is fixed throughout, not optimized over other designs. [Search](bibliography/). Priority OPEN.

## ESC1 · PROVED · No short additive collisions

Use the JSL1 plane populations a,b and split .97≤r≤1, covering both r=.97 and the balanced r=1. Set S=a+rb and T=rab. Write the slope and intercept scores as (0,−X),(k,Y),(−k,Y),(0,Z) for 00,10,01,11 respectively, with k>0. Differentiating the SCM2 probabilities gives

    X=(144S−256T)/(81−72S+64T),
    Y=(64S−256T)/(9+32S−64T),
    Z=(16S+256T)/(1+8S+64T).

By the DMO1 envelopes the bounds for a are A(1−.08/3)/(2π) and A/(2π), and those for b are B(1/3−.048/5)/(2π) and B/(6π), with A=65/66 and B=67/840. The [rational check](checks/cost.py) covers the resulting rectangle for a and rb by 400 subrectangles. Bounding positive numerators and denominators independently gives

    .689976 < (X+Y)/(X+Z) < .698212.

An initial unsplit interval was too wide. The refined bounds suffice without deciding irrationality.

If two words of the same length have equal score sums, the differences of their counts of 10 and 01 must be the same integer j by the slope coordinate. Subtracting the 00 baseline in the other coordinate forces 2j(Y+X) plus the 11 count difference times (Z+X) to vanish. Nonzero j therefore requires a rational ratio with denominator 2|j| at most the length. No such denominator occurs through length eleven by the displayed interval. Thus the first eleven levels of FME1 are exactly the lattice problem with increments E={0,e₁,e₂,e₃} counting the three nonbaseline words.

## ESC2 · PROVED · An eleven-round impossibility

For finite nonempty S in the integer three-dimensional lattice, the minimum of |S+E| for sizes 1 through 12 is respectively

    4,7,9,10,13,15,16,18,19,20,23,25.

To verify, compress every line parallel to one axis into the initial nonnegative segment of the same size. In each output line the contributing sets are the local fiber and its unit shift, plus the two predecessor fibers. Their union has size at least the largest of the local nonempty size plus one and the two predecessor sizes (empty local term contributes zero). Compression attains that maximum. Compress all three axes once, since initial-segment closure in an earlier axis is preserved by the nested fiber lengths. The result is a coordinate downset. Starting at the origin the check adds one eligible immediate successor at a time. This enumerates every downset by deleting maximal points in reverse. [Receipt](experiments/cost.txt).

At size ten only the downset 2E=E+E attains 20. Equality before compression also forces a translate of 2E. Indeed undo one compression of an equality case whose image is such a translate. Each nonempty compressed fiber has length 3, 2 or 1. Its output length equals its length plus one since each existing predecessor is exactly one longer. Equality forces the original fiber to be contiguous, and each predecessor segment must coincide with the union of that fiber and its shift. Thus all starts agree by connectivity. Undoing axes successively proves rigidity.

Suppose dimension 12 succeeded for eleven rounds. Nodes at depth ten have size at most eleven since size twelve expands to 25. At depth nine and earlier the cap is ten since eleven expands to 23. Conversely following the larger child from the root gives successive sizes at least 2,4,5,7,8,9,10 by the table (larger sets contain subsets of those sizes). Thus a depth-seven node has size ten. It and both its children must attain equality since depths eight and nine have cap ten. This partitions a translate of 3E into two translates of 2E. After translating back, the only possible translation vectors lie in E by nonnegativity and total coordinate sum. Any two such translates intersect at the sum of their translation vectors. Contradiction. FME3 therefore forces positive directional rate loss also for every quantum register of dimension at most twelve.

## ESC3 · PROVED · A cyclic encoder for any four outcomes

Track the three nonbaseline counts modulo delayed carries. Start at (0,0,0). In current cyclic coordinate order add the incoming increment to get (x,y,z), emit floor(z/3) and rotate the residual to (z mod 3,x,y). The receiver knows the order and adds three times each emitted bit to the corresponding reconstructed count. Induction gives the exact counts as the public reconstruction plus the private residual. The fourth count follows from the clock.

After each update the residual lies in [0,2]×[0,3]×[0,4] on the integer grid. Thus before reduction z≤5 and one bit suffices. The last two residual coordinates cannot both attain 3 and 4, since this would require two increments in one slot. This leaves 60−3=57 states. The check independently enumerates 33 reachable public residual sets and finds maximum size 57 for this rule. A preliminary heuristic search for other cuts was not used in the certificate.

At every horizon the cumulative vector score is determined up to a bounded error, a fixed linear combination of these residual counts with the score differences from baseline. Its conditional covariance therefore costs O(1) information in total by SCM1. This proves full rate without flushes. The construction is independent of the probabilities and preserves the count vector to bounded error even outside the parameter range of ESC1.

## OPEN

The minimum classical state count and quantum dimension coincide by FME1. They lie between 13 and 57 inclusive for this fixed measurement, requiring four to six binary storage elements, with a free public clock. This does not determine whether 16 or 32 states suffice. Higher-depth obstructions may require resolving longer additive relations. No conclusion about coherent access before readout follows.
