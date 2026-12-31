# CLOSED · Local lifting at arbitrary time

## Record check

[318-1](../phase-318-shared-slack/FINAL-MEMO.md) reopens for balanced children. [Search](bibliography/). Priority OPEN. The return-time argument was added after observing surviving partitions. The initial population-count call was unavailable on Python 3.9 and was replaced by counting ones in binary strings.

## LLT1 · PROVED · Full nodes lift even after long words

Work in the fixed four-score model of ESC1. Join two distinct partial scores when adding one letter to each can make them equal. Label an oriented edge by the corresponding difference of count units giving the target minus source. The label is unique by collision exclusion for length two. Every simple cycle among at most 16 points has zero count displacement since its two lists of letters have equal score and length ≤16 (LAY1). Thus each connected component lifts via path sums to integer four-vectors of constant total, uniquely up to translation. Its shadow has exactly the same cardinality upstairs and downstairs since every coincidence defines an edge or is trivial, and distinct components have disjoint shadows.

Use the minimum lower bounds of ESC2, LAY1 and SSK1 for sizes 1–15 and LAY1's layer method at 16. The [check](checks/lift.py) verifies subadditivity of the table and a minimum of 33 for any disconnected set of 16. Hence any full node with a round left at cap 16 is connected. Subtract coordinate minima. As in SSK1, deleting gaps and testing all single insertions rules out gaps. The maximum layer moment is 30, so the normalized total k satisfies 16k≤120, hence k≤7. In particular every descendant calculation for the next 18 levels is faithful in this same lattice chart by LAY1 through length 25. This is local and requires no global irrationality.

## LLT2 · PROVED · Balanced escape classification

Two children smaller than 16 require shadow size exactly 30 by the table. The only layer profiles costing at most 30 are (6,6,3,1) and (9,5,2), of moments 15 and 9. The sum of four moments is 16k, with k≥3 by cardinality and k≤3 by the moment bound. Enumerating all 16-subsets of the degree-three simplex gives exactly its six edge deletions. These are equivalent by coordinate permutations.

For one representative, order its 30 shadow points lexicographically and fix the first on the left to quotient child exchange. Recursively place each remaining point on either side, discarding only sizes above 15 or shadows above 32, both monotone. Bit masks represent individual degree-five points. The [receipt](experiments/lift.txt) counts 383 unordered splits passing this two-round test. Grouped by unordered shadow sizes these are

    29/32   4
    30/30   6
    30/32  34
    31/31  12
    31/32 102
    32/32 225

Only six avoid forcing some 16-node at the next split. Passing these tests is insufficient for indefinite routing.

## LLT3 · PROVED · Bounded return to a finite set of full shapes

In any infinite viable tree a full node occurs by depth 22 by SSK2. From any full node the larger child has size at least 15. If it has size 15 and no full descendant within five more rounds, its entire five-round subtree has cap 15, impossible by SSK2 applied locally via LLT1. Thus some full descendant occurs within six rounds. This is an existential path statement, not a guarantee on every transcript.

Consequently a necessary finite test is a directed cycle among normalized full shapes of degrees 3 through 7. Draw an edge for a depth 1–6 full descendant with all intermediate path nodes below 16 after the starting node, requiring at each path split that the sibling have size ≤16 and shadow ≤32. Choose a nearest full descendant repeatedly to prove necessity by finiteness. Sibling viability beyond that first test remains unpriced, so a cycle would not prove sufficiency.

## OPEN

Test full-shape returns with recursive sibling constraints. The dimension bracket remains [16,19].
