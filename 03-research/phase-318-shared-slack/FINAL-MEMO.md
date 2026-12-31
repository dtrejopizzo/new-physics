# CLOSED · Fifteen states cannot preserve the electronic Fisher rate

## Record check

[317-1](../phase-317-layer-obstruction/FINAL-MEMO.md) reopens by tracking actual sibling sets. [Search](bibliography/). Priority OPEN. The extra recursive filter was introduced after the one-sided iteration stabilized. Direct enumeration of all child subsets was slow and was replaced by testing translates.

## SSK1 · PROVED · Exhaustive normalized parents

Use LAY1, including its collision exclusion to depth 25. Write U for expansion by the four unit vectors. Subtracting coordinate minima commutes with expansion up to translation and preserves the routing question. Call the common remaining coordinate total k.

A 15-point node with a round left at cap 15 has shadow size at most 30. For each coordinate the [check](checks/slack.py) generates the 17 positive layer compositions allowed by this budget. No internal gap is possible since even inserting a single zero exceeds budget and deleting other gaps cannot increase cost. The maximum first moment is 15, hence 15k≤60, and k≥3 by counting. At k=4 every profile must equal (5,6,3,1). Thus four different points have a coordinate three, one per axis. The other eleven have maximum at most two and carry all three occurrences of two per coordinate. Enumerating these choices and checking zero counts and expansion leaves none. At k=3 the check takes every 15-subset of the 20 points. Exactly 528 have shadow 30 and 36 have shadow 29. These are all possibilities with one round left.

## SSK2 · PROVED · Two-sided elimination

Every such shadow needs at least one 15-child. If that child has a round left it must be one of the normalized parents translated by one unit vector, since its total before normalization is four. Retain a parent only if such a translated survivor fits and the complement expands to at most 30. This leaves 96 possibilities with two rounds left and 24 with three. A further identical pass stabilizes at 24. These counts are necessary filters only.

Now test each of the 24 with five rounds left. At the first two splits every child still has at least three rounds left. Whenever the shadow exceeds 30 reject, and at 28 or less grant automatic success. Otherwise a 15-child is compulsory. Enumerate every translate of the 24 by a nonnegative vector of the required total, check containment and recurse on both normalized parts. At recursion depth zero require only shadow size at most 30. This relaxation cannot discard a genuine strategy. The [receipt](experiments/slack.txt) shows that all 24 fail.

Consequently cap 15 through depth 22 would imply cap 14 through depth 17, contradicting LAY2. By FME1 and ACT2 the fixed electronic measurement requires dimension in [16,19] for classical or quantum private memory with free public bit history. The conclusion concerns asymptotic Fisher rate for the two parameters under the iid assumptions of ESC1.

## SSK3 · PROVED · Boundary of this argument

At 16 the profile minimum is 30. Removing the entire edge between the first two axes from the degree-three simplex realizes this minimum. Its shadow consists of all degree-four points off the same edge, hence 35−5=30. An equal split avoids any compulsory 16-child. This example proves only the failure of that forcing step.

## OPEN

Can the 15+15 escape be sustained at cap 16? Test both children under the larger shadow allowance of 32 before inferring a memory threshold.
