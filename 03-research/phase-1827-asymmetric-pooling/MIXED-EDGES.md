# Arbitrary heterogeneous matched compressions

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AR](GRADED.md) by changing the correction space on edges crossing the cut. The first proposal to charge low recipients from their uncorrected slack was abandoned after screening. The cut, asymmetric matrix padding, fee and zero reference fraction were chosen after inspection. Smaller diagonal paddings failed the dominance test and an earlier symmetric-edge padding failed subdivision. These are search failures only. [Exact replay](checks/mixed_edges.py), [transcript](experiments/mixed_edges.txt).

## AP1827AV · PROVED · One corrected endpoint
Keep the two local plus groups of [UNEQUAL](UNEQUAL.md). Call a site high if at least one weight is at least l=237/250. Designate one such group its flag and the other its partner. Both groups on every remaining low site are ordinary. Correct a transfer only if neither end is a flag and at least one end is a high partner. Use the [REGULAR](REGULAR.md) correction rows only at high ends of that transfer. Thus a partner-to-ordinary transfer uses one corrected endpoint regardless of donor direction.

### Orthogonality audit
Use group counts separately on every site. For a low endpoint relabel its assigned group as the second group for this edge only. Its other group has zero count change. Before lift, edge representatives retain the specified two group changes and hence different group edges are orthogonal. Within a group edge the individual transferred orbitals are fixed by their occupation changes in the row filter, including at a low endpoint. This also separates the odd test norms for a given correcting site before lift. Permuting the two indices within both branches preserves the center. Signed annihilation absorbs the basis signs, and independent branch phases rotate the two score axes as in REGULAR.

In [ROUTING](ROUTING.md) regard both ordinary groups as nonflags. Each lifted error has a missing flag charge at the correcting site i and either another flag charge elsewhere or a nonflag creation at k≠i, up to reversal. In the former case the original nonflag transfer persists, ruling out overlap with a single hop. In the latter the transfer plus creation can reduce to one creation only by cancelling the negative endpoint. Cancellation at i is excluded and cancellation at the other end leaves creation at i, where there is no local cross hop. This works also with two possible ordinary groups at that end. A surviving flag charge identifies at most two possible correcting sites including reversal. Thus the grouped squared cost from [AQ](GRADED.md) is at most 20(1−l)/l per squared test norm, with no dependence on the low weights.

### Common partner majorant
Write A=M₀. Use price 20(1−l)/l for both types of correction. For a single corrected end order the six rows with the high donor first and denote the regularized Gram divided by h by

    S = [ H  J ]
        [ J* L ].

The replay restricts the correction loop to the first endpoint. Set

    H' = H + J(A−L)⁻¹J*,
    B = H' + diag(90,120,1)/10000.

Exact positive pivots certify A−L, B−H', A−B and both B−(G±K) positive definite, where G,K are the two-end blocks of REGULAR at the same price. Hence diag(B,A) dominates S by Schur complementation. The symmetric and antisymmetric decomposition gives diag(B,B) on high partner edges. Every uncorrected edge uses diag(A,A) by the original reciprocal estimate. The costs are therefore A on flags and ordinary groups, and B on high partners except on the fraction entering flags, which costs A.

## AP1827AW · PROVED · No weight restriction
At the disk center and efficiency 4/5, take any batch N with retained rank 2N. Allow wholly omitted sites. On each remaining site suppose only that the missed compression has the matched form of AP1827AF, with arbitrary weights in [0,1], arbitrary local branch bases and arbitrary feasible intersite blocks. Then the normalized two-axis mean obeys

    J_mean ≤ 5/9 − (sum of squared off-site flag-to-flag entries
                    + sum of squared ordinary-to-flag entries)/(16N).

Here each flag column is counted once and the second sum counts only one orientation. In particular a gain requires leaving the matched class.

Proof. Low sites use the uncorrected AF gap. The replay clears both determinants as in AG and proves the degree (7,7) comparison on [0,l]² by 19 Bernstein leaves. For high sites use [TRAFFIC](TRAFFIC.md) with M₁=B, r=0 and fee 1/16. With X=x(1−x), Y=y(1−y), let bY be that partner column's squared mass entering high flags. The fixed dual cost is F₀+bc. The replay certifies

    (5/18)(4−x−y) − F₀ − bc + (bY−X)/16 ≥ 0

at both endpoints on [l,1] × [0,1] using the same cleared degrees (14,15), with 10 and 4 leaves respectively. The limiting constraints and affinity are those of AN. Summing X over flags counts exactly their off-site column masses by idempotence. Subtracting the bY sum removes precisely the high partner part by Hermiticity. The remaining two sums are displayed above. The retained traces sum to 2N, proving the result. No low-site slack is spent on corrections.

The unrestricted question remains OPEN. For example a rank-one local omission entirely inside a single branch cannot be written as a matched plus omission, since every nonzero matched compression has equal branch traces. The next comparison must handle branch imbalance or genuinely nonaligned eigenspaces.
