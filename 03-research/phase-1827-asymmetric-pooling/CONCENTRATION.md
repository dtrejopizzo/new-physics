# Local partner concentration and correction of directional claims
## Record check
2026-12-30. [Design](DESIGN.md), [screen](bibliography/). Reopen [FLAGS](FLAGS.md), [MIXED](MIXED.md) and [IMBALANCE](IMBALANCE.md) because a diagonal partner test reaches vacuum. Compare the known rank-two benchmark in [SD1819A](../phase-1819-shared-disk/FINAL-MEMO.md). The [exact check](checks/concentration.py) reproduces the [arithmetic](experiments/concentration.txt).

## AP1827Y · NO-GO · Directional counterexample
After the balanced omission the center is the product in FLAGS. Conditional on the flag, the partner vacuum and two singles have probabilities 1/5,2/5,2/5. The directional score is λ times a Pauli swap H with Eλ=0 and Eλ²=2/3. Keep the flag and the positive eigenmode of the real swap, discarding the negative one. Conditional on the flag, occupation has probability 2/5 and derivative (2/5)λ. The other axis has zero derivative after this trace. The reduced state and first tangent are diagonal. The two quantum informations are therefore

    (2/3)(2/5)²(5/2+5/3)=4/9,    0.

Repeat independently at half budget. The first normalized direction is 25/36, above 5/9. The normalized two-axis mean is only 25/72. This is the independent rank-two effect already priced by SD1819A.

**RETRACTED 2026-12-30** AP1827D, E and F as unrestricted directional statements. The erroneous step drops the first local dual term when creation from vacuum is followed by annihilation of that same partner. On a unit diagonal partner entry the Hermitian dual has values λ on the corresponding single and −2λ on vacuum, with squared cost 3g instead of g, g=4/15. In MIXED the quoted local bound omits this term. IMBALANCE inherits the error even at zero imbalance. The later [two-axis repair](TRACE-REPAIR.md) covers balanced omissions and a smaller imbalance interval. The previous two-site audit did not check the missing local inequality.

## AP1827Z · PROVED · Two-axis repair for arbitrary partner pooling
In the setting of AP1827D, after one balanced omission per active copy keep all flags and discard any rank r partner plane P. The average of the two directional quantum informations divided by η² is at most

    5n/6 − (3/10)r.

Here n counts active sites, and wholly omitted sites contribute zero. Thus at 3n−r=2N there is no advantage over J=5/9. This proof concerns the mean, without any directional isotropy assumption.

### Proof
Diagonalize each local partner compression independently. Its eigenvalues are p,q. Write t=p+q, m=(p²+q²)/t, z=(p−q)²/t, skipping t=0. Then 0≤z≤m≤1. In this basis H has real diagonal d,−d and off-diagonal modulus √(1−d²). For the two original axes the mean of d² is at most 1/2 by orthogonal projection of the local unit Bloch vector on two orthogonal axes.

Use the residual commutators of FLAGS with the missed vectors P applied to the two basis orbitals. Split each donor test [λH,a_i] linearly into its diagonal and off-diagonal parts in this basis, with independent real weights for these parts at each site. The full score commutator paired with each part gives respectively gt d² and gt(1−d²) after summing the two rows, by the occupation weights and diagonality of the compression. These pairings are unchanged on subtracting a retained estimator.

In units g the local diagonal part costs d²[p²+q²+2(p−q)²], including the vacuum square. The off-diagonal part costs (1−d²)(p+q)²/2 by projecting the two opposite single entries on Hermitian matrices with equal weights. They have disjoint positions. For external transfers the FLAGS computation is unchanged: recipient empty and occupied costs give 13/10. Different donor sites have zero reverse cross term by the independent centered flag factors. Within a donor the Gram of the exterior coefficient rows is diag(p−p²,q−q²) by idempotence. Thus even when a diagonal and an off-diagonal test remove the same orbital, their summed exterior overlap vanishes. The empty and occupied recipient costs are independent of the receiving partner index. Local terms are centered and orthogonal to transfers.

Consequently the two costs including external entries are bounded by gt times d² A and (1−d²) B respectively, where

    A=1.3−0.3m+2z,    B=1.3−0.3m−z/2.

Both are positive. Weight each test by the reciprocal of its coefficient A or B. Cauchy–Schwarz gives a loss at least the sum over sites of gt[d²/A+(1−d²)/B]. Since A≥B, averaging gives at least gt times

    (1/A+1/B)/2 ≥ [1/(1.3+1.7z)+1/(1.3−0.8z)]/2 ≥ 18/25.

After clearing positive denominators the last comparison reduces to 104/625−981z/1250+1224z²/625≥0, with negative discriminant. Sum t=r and use g(18/25)/η²=3/10. The initial two-axis average is 5n/6 in these units.

### Surviving directional restriction and dependency audit
When each local partner compression is diagonal in the original b,e basis, choose that basis, so d=0 for both axes and every equatorial direction. Then B≤1.3 and the original 25/78 directional loss holds. This covers the common b sum in [AP1827K](COUPLED-BLOCKS.md). The triple score itself and the rank-one cost of [PAIR-TRACES](PAIR-TRACES.md) use no disputed local partner bound. [RECIPIENT](RECIPIENT.md), [CROSS](CROSS.md) and [GRAPH](GRAPH.md) used the commutator norm 4 on local partner rows and separate external corrections. Their costs do not require dropping the vacuum term. The uniform neighborhood proofs use the original four-mode donor and the intact triple value, not AP1827D–F's directional extension.

## AP1827AA · PROVED · Concentration allowed for diagonal graph blocks
In [GRAPH](GRAPH.md) replace the cap on P by diagonality of every two-by-two partner compression in b,e, without any trace cap. With its notation each direction obeys

    I ≤ η² 2N·5/18 − (16/675)p
        + [√(11D)+(8/3)√(g l)+η√(Σ_B W(δ_j))]².

Indeed the original four-mode local test annihilates the opposite partner after creating a partner. It gives no vacuum term here: the supported words never contain both partners, and creation into support followed by removal of the opposite partner vanishes. The other term is the signed swap on single partner occupations multiplied by λ. Before Hermitian projection its squared norm is g per squared diagonal coefficient, by tracing the flag and the orthogonal omitted mode. The two coefficients have disjoint input partner indices. The total local plus external cost is at most (26/75)p since g≤26/75 and the squared external mass is p minus the sum of local squared entries. At each endpoint the incident ordered mass is 2[p_i(1−p_i)+q_i(1−q_i)]≤1 for local eigenvalues p_i,q_i. Hence the squared repair cost for H in CROSS is at most 64(7/40)D. With the unchanged first subtraction the combined cost is at most 11D by the triangle inequality. The remaining terms follow as in GRAPH. In particular this handles the fully concentrated example at the end of GRAPH with zero lift error.
