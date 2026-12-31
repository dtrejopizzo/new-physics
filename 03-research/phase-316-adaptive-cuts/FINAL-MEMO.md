# CLOSED · Nineteen private states for four letters

## Record check

[315-1](../phase-315-four-scores/FINAL-MEMO.md) reopens with adaptive cuts instead of periodic carries. [Search](bibliography/). Priority OPEN. The graph pruning step was added after seeing greedy closure at 24. Exploratory changes of the half-cut radius to 0,1,3,4 gave maxima 25,24,25,25 respectively. A packed-integer prototype used different tie ordering and is superseded by the tuple check.

## ACT1 · PROVED · Finite invariant family

Keep the four counts as a public translation plus a publicly permuted private vector in a public set S. Initially S contains only zero. Form U by adding each of the four unit vectors to every member of S. A cut sorts U lexicographically in one of 24 axis orders and emits the bit selecting prefix or suffix. In each part subtract its coordinate minima and stably sort the resulting columns by their sorted entries (retain original axis order on ties). Keep the resulting rows as an unordered set. All translations and permutations are recoverable from the public parent and bit. Indeed if counts were b+Px and the updated vector is y, normalization z=R(y-m) gives counts b+Pm+PR⁻¹z. Incoming letter j adds P⁻¹e_j before cutting.

The [check](checks/cuts.py) first builds a dictionary by breadth-first expansion. Among nonempty cuts within two positions of either rounded midpoint minimize lexicographically the larger child shadow size, total shadow size and larger cardinality. Shadow means expansion by one letter. Break ties by axis permutation then prefix length in ascending order. The [receipt](experiments/cuts.txt) lists first-visit depth, fresh sets and maximum fresh size. Exhaustion gives 1313 sets of maximum size 24 and maximum coordinate 5.

Now allow every nonempty lexicographic cut with both normalized children in the dictionary and sizes at most 23. For cap d≤23 delete sets larger than d and repeatedly delete any set lacking a cut with both children surviving. The limit contains precisely the indefinitely routable sets within these rules. A surviving cut can be iterated forever, while induction on deletion round excludes every removed set from any closed strategy. At 19 the limit contains 576 sets including the root. Use the first surviving cut in the same enumeration at each step. Store the lexicographic row index in 19 private states. The public set, permutation and translation can be recomputed from the bit history as allowed by FME1.

## ACT2 · PROVED · Information cost

For four fixed vector scores of maximum Euclidean norm B the cumulative score differs from its publicly translated estimate by at most 20B in norm. The transcript score is the conditional mean by differentiation of finite sums. Hence the missing Fisher matrix is the expected conditional covariance, bounded above by 400B² times identity by comparison with that estimate. Dividing by horizon proves full rate, without implying exact recovery at finite sample size. Together with ESC2 the electronic minimum lies in [13,19].

## ACT3 · NO-GO · Restricted dictionary

The pool is empty at 18 and below for these cuts and normalization. This excludes neither other shapes nor other partitions.

## OPEN

Can 16 states suffice outside this dictionary? Five private bits suffice, with public history free. The bit budget excludes implementation costs of public lookup and gives no detector bandwidth guarantee.
