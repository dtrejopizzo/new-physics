# Numerical record of charged trials

The following files are exact standard output from the [local checks](../checks/). They are predictions in the [priced model](../DESIGN.md). Counts in this folder are probabilities or integer thresholds. No laboratory counts were collected.

1. [Grouping search](screen.txt) and [extension](extend.txt) record deterministic binary64 starts, scores and rounded trials. In the final integer arrays each coefficient and third transmission has scale 10^6. The extra last entry is the optimized visibility times 10^7, used only as a diagnostic.
2. [Interval certificate](mixed.txt) lists the retained and rejected prices, thresholds and full charge probabilities in descending binary order. Coordinates are w, x, z, y. Quantities are dimensionless on the aperture. See [CM2–CM3](../MIXED.md) for the earlier errors and price decision.
3. [Time diagnostic](temporal.txt) prints increasing binary order for source-off counts and w, x, y, z for grouped rows. It includes the cost failure at 0.504819. See [CI1](../INDEPENDENT.md).

## Supplemental diagnostics before the final certificate

To reproduce the side test of the earlier two-counter relaxation in a disposable copy of [outer.py](../../phase-012-joint-register/checks/outer.py), retain the definitions before the JT4 comment. Replace both occurrences of 779*Q//1000 by 7782*Q//10000 and 118*Q//1000 by 1176*Q//10000. Call verify(value, angular=True) in order for 13220000, 13210000, 13200000, 13180000, 13150000 and 13100000. None of these finite screens excluded its trial. The original archived bound is unchanged.

```text
undecided 13220000 17029 [58831896, 58831994, 11401113, 11401202, 7838437, 7838490, 43327100, 43327176]
undecided 13210000 22234 [58918424, 58918522, 11401113, 11401202, 7841250, 7841303, 43323363, 43323439]
undecided 13200000 20350 [60163303, 60163401, 11397344, 11397434, 7326571, 7326624, 43281250, 43281326]
undecided 13180000 14833 [60572503, 60572601, 11401560, 11401650, 7195546, 7195599, 43264464, 43264540]
undecided 13150000 7909 [61161157, 61161255, 11401650, 11401740, 6985000, 6985053, 43244628, 43244704]
undecided 13100000 7397 [61285468, 61285566, 11395639, 11395729, 6997500, 6997553, 43281250, 43281326]
```

For the fixed-PULSES transmission screen on a copy of [extend.py](../checks/extend.py), stop before the final multi-dimension loop. Set N to 21. Use the three integer PULSES rows in [mixed.py](../checks/mixed.py), flattened and divided by a million, then append i/1000 for integer i from 488 through 505. With each such vector w call eval3(w,(3,2),True). For each returned coefficient (a,b,c,d) evaluate a times target[0] plus the minimum radius times (b times target[1] plus c times target[2]). Columns below give i, radius and largest integrated load. The power constraint was checked separately. Neither supplemental diagnostic is required by the proof or part of the automated replay.

```text
488 0.130369 1.030692928276407
489 0.130642 1.0283807495690351
490 0.1309154 1.0260773665081695
491 0.131189 1.0237827246681348
492 0.131463 1.021496770067769
493 0.1317373 1.019219449165961
494 0.1320119 1.0169507088572107
495 0.1322869 1.0146904964672434
496 0.1325622 1.0124387597486952
497 0.1328378 1.010195446876839
498 0.1331138 1.0079605064453558
499 0.1333901 1.0057338874621768
500 0.1336667 1.0035155393453485
501 0.1339437 1.0013054119189777
502 0.134221 0.9991034554091988
503 0.1344986 0.9969096204402024
504 0.1347765 0.9947238580303142
505 0.1350029 0.9926474208296843
```
