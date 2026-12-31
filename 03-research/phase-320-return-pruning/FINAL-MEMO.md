# CLOSED · Five private bits are necessary and sufficient

## Record check

[319-1](../phase-319-local-lift/FINAL-MEMO.md) reopens with both branches tested. [Search](bibliography/). Priority OPEN. The first exploratory dictionary omitted 15-children expanding to 31 or 32 when neither child was full. Its elimination was invalid. A separate containment heuristic also imposed an unjustified restriction for necessity. Both are discarded. The final check enumerates all such partitions and relaxes small siblings. Depth two was selected after inspecting depth one.

## RPR1 · PROVED · Complete full-node census

Use the fixed classical electron measurement, scores and free public history of ESC1 and FME1. Suppose arbitrarily deep trees exist at cap 16. Since each node has finitely many partitions, repeatedly choosing a branch of the space of finite strategies with unbounded extensions gives an infinite strategy. It contains a full node by SSK2.

LLT1 lifts every full node. Likewise any 15-node of shadow size ≤30 lifts, since disconnected components would cost at least 32 by the same table. These latter nodes normalize to degree three by SSK1. In either chart all tests below fit well within 18 further steps. In particular a connected child identified in two charts has identical normalized coordinates up to permutation, since its edge differences determine all points up to translation.

For full nodes use LAY1 profiles without gaps as in LLT1. For a quadruple of profiles the total first moment is 16k. Each projected shadow dominates its calculated lower profile u and has the same support as u. For a common shadow size n≤32 its moment lies between m(u) and m(u)+(length(u)−1)(n−sum(u)). The four must sum to n(k+1). The [check](checks/returns.py) tests every unordered quadruple and every possible n. Only degrees 3,4,5 survive.

Permute axes so the first has lexicographically least profile. Fill its layers from highest to lowest with all subsets of prescribed cardinality. After filling down through i, the partial shadow occupies only layers ≥i, so adding the minimum costs below i is safe for pruning. Keep only zero coordinate minima and quotient by all 24 axis permutations. This gives 137 shapes, 47 of degree three and 90 of degree four. The [receipt](experiments/returns.txt) gives counts by degree and shadow size.

## RPR2 · PROVED · No infinite strategy

For shadows of 31 or 32 a full child is compulsory. Enumerate all coordinate permutations and nonnegative translations of each candidate full shape to the output degree, requiring containment and complementary shadow ≤32. At size 32 require the other full child to survive too. Temporarily accept every size-30 shadow. Iteration leaves 25, 18, then 16 full shapes.

Maintain two sets of potentially viable normalized nodes, A for these full shapes and small for all SSK1 size-15 shapes of shadow ≤30. A true infinite strategy can only use members of the current sets in those classes. To update both sets simultaneously, test a split of each member as follows.

* Try every full child as above and test the complement recursively.
* Without a full child, shadow 30 requires 15+15 and 29 requires 15+14. The embedded C11 recursion assigns every output point to one side, breaking exchange symmetry only for equal sizes. It prunes only excessive cardinality or shadow size. Each mask bit denotes one distinct point, with checked width and output capacity. Both children are tested, including 15-nodes with larger shadows.
* On reaching either tracked class require membership. For smaller nodes with shadow ≤28 grant success. For untracked children at exhausted depth grant success. Otherwise apply the same split test with one less remaining depth. Every generated child has shadow ≤32. The first split plus at most two more splits and one shadow computation stay inside the local chart.

All relaxations favor survival. The membership cache is cleared on every synchronous update. With one additional level the pools stabilize at (1,9). With two they pass through (0,3), (0,1) and (0,0). Thus no full node in an infinite strategy is possible, a contradiction.

## RPR3 · PROVED · Resource consequence

By FME1 and ACT2 the minimum private dimension is in [17,19] for either classical or quantum memory after the fixed iid readout. Therefore exactly five binary storage elements suffice and are required, including for qubits under the same resource restrictions. This concerns preservation of the full two-parameter local Fisher matrix per copy with one immediate output bit per slot. It does not charge public transcript access, imply a finite-sample optimal risk or constrain coherent processing before readout.

## OPEN

The exact dimension inside this interval is unresolved. For experimental interpretation, quantify the finite-horizon information or risk price of four bits relative to the five-bit construction. The asymptotic obstruction alone supplies no useful shot-budget separation.
