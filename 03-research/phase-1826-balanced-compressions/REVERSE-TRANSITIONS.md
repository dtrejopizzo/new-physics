# Reciprocal transitions in the balanced pooling problem

## Record check
[Design](DESIGN.md), [screen](bibliography/), [single-donor bound](BALANCED-BOUND.md), [physical control](PHYSICAL-TRACE.md). Reopen BM1826D and G by accounting for both directions of each inter-copy transition. The interval and basis checks below are exact. Priority OPEN.

## BM1826H · NO-GO · A loss split alone does not settle the stress test

First test a modified certificate on the five active copies of BM1826D. Move uniform loss from 4/5 to a preliminary transmission η followed by a vacuum splitter of transmission (4/5)/η on every retained mode. Give the same output as before, since vacuum attenuation commutes with passive mixing. Write r=η/(1−η). In BM1826A replace β by 1+r/2−η²/4. The opposite-branch coefficient α is the sum over vacant recipient words of weight times (1+q)²/(1+q/r), where the ratios q=r/2,r,0 have weights (1−η)², η(1−η)/2 and the remainder of 1−η/2. An exploratory calculation used the entire vacancy probability for the zero-ratio term, double counting the first two classes. The replay subtracts both weights and recovers BM1826D at η=4/5.

For clarity, take a local missed-block eigenvector u of eigenvalue λ<1. To make a missed vector having local component u, choose the off-copy part proportional to the off-copy projection of u under R. Its squared norm at multiplier a is a²λ(1−λ). The remaining retained projection has squared norm (1−aλ)²(1−λ). It can be canceled with vacuum coefficients of squared norm equal to that quantity divided by η/(4/5)−1, by the splitter relation. Vacuum recipient cost is one. Minimizing the sum with off-copy cost m gives reciprocal penalty

    [λ/m + η/(4/5)−1] / (1−λ),

with m=α for C and β for D,V. Use the limiting expression at zero extra loss. The off-copy and retained Gram matrices are diagonal in the local eigenbasis, so the construction applies separately to the lowering groups. Use local single and vacuum weights 1/r and 2/r² relative to the intact weight. Convert the directional averages back by (η/(4/5))². At the ten tested preliminary transmissions 0.80,0.82,…,0.98 this particular relaxation remains above 2/3 on each active block, hence above 5/9 after averaging in the omitted copy. No exclusion of other dilations follows.

## BM1826I · PROVED · Two-sided penalty with one fractional plane per site

Return to η=4/5 and the balanced class of BM1826B. Suppose each local compression has at most one distinct fractional eigenvalue on a single two-dimensional branch combination, with the complementary pair at 0 or 1. Fully projective sites are allowed. More precisely in the ordered notation x≥y require y=0 or x=1 or a projection. For each nonprojective site call its fractional plane plus, changing the sign of a branch when necessary. Choose branch bases that identify plus with matched symmetric orbitals. A change of determinant phase rotates the local score axes. The real and imaginary tests below refer to these local coordinates. For a global direction take their corresponding real linear combination separately on each donor. Summing over two global orthogonal directions restores the sum of the local costs.

For any local eigenvalue zero or one, the corresponding off-copy column vanishes by R²=R. Thus all off-copy blocks map plus to plus, without assuming scalar or real mixing matrices between copies. Apply BM1826A using the same local tests except on the imaginary score of a fractional plus direction. There one may replace the off-copy D cost by 43/25 and V by 199/150. C is unchanged.

To prove this, label an ordinary lowering transition on a donor by the orbital removed, using the signed annihilation matrix element as basis. D removes from the intact pair containing that orbital, V from the corresponding single. Recipient creation carries the ordinary creation sign. In that orbital matrix notation an off-copy term for D or V has a plus recipient and a plus donor index for the real score, a plus recipient and a minus donor index for the imaginary score. Indeed the optimal test is proportional to the corresponding component of the commutator in BM1826B. For D the two same-branch amplitudes in the real score are equal after dividing out the annihilation sign. In the imaginary score they are opposite by branch exchange. For V the same assertion follows by applying the single block to the two input branches. These statements also hold for the optimizers with changed scalar penalties because the restricted quadratic problem still respects simultaneous index rotations and branch exchange. If the penalty differs between real and imaginary trial families, optimize on these symmetry subspaces only. Any such chosen dual tests give valid bounds without assuming global optimality.

For fixed donor type and recipient charge type, the weighted direct overlap is a scalar multiple of the Frobenius pairing of these coefficient matrices. A reverse overlap instead pairs the matrix with the adjoint of the opposite ordered matrix. This follows by reversing the two changed occupations: the removed and added orbital exchange roles, and the signed hopping operator reverses to its adjoint. The scalar depends only on the two charge types since weights within each type agree. Spectator signs cancel. A plus-recipient, minus-donor term therefore has zero reverse overlap with every term: the opposite recipient is plus. Its direct overlap with a real-score term also vanishes. C has no reverse by PW1825A. The other terms retain their old unprojected upper bound. These statements concern Hermitian projection of the off-copy terms only. Same-copy penalties are unchanged.

For a D donor the output/input weight ratio of the whole transition is q/4 and for V it is q/2. The vacant recipient weights for q=0,2,4 are .48,.04,.08. With no reverse overlap, Hermitian projection therefore costs

    D    .48 + .04·9/(1+2/4) + .08·25/(1+4/4) = 43/25,
    V    .48 + .04·9/(1+2/2) + .08·25/(1+4/2) = 199/150.

At x=1 with fractional y we need no improved estimate on that donor: use the original parity-respecting BM1826A tests with its own fractional plane called plus. Its off-copy terms still have plus recipients. Its imaginary terms can keep the larger old bound. Projective donors have no off-copy cost. This is why the argument survives heterogeneous blocks.

## BM1826J · NUMERICAL · Uniform exclusion

For y=0 use the two BM1826B forms with the improved imaginary coefficients from I. The [replay](checks/reverse.py) covers 0≤x≤1 by 45 closed rational intervals. On each interval compare the decreasing upper bound at the left endpoint to (5/9)(2−x) at the right endpoint. Monotonicity holds because each nonnegative commutator square is multiplied by x/(1−x). At x=1 use the constrained endpoint or the projective bound. The x=1 edge for all y was already covered by BM1826C. The two-site occupation check tests 512 ordered direct and reverse overlaps with real basis amplitudes, which suffice for complex coefficients by linear expansion. [Transcript](experiments/reverse.txt).

Consequently J≤5/9 for every batch in this class, since total retained trace is 2N. For the six-copy plane the new ceiling is 8752728266515/15852744962418, less than 5/9, consistent with the much smaller physical trace in BM1826F. Unlike enumeration of short banks, the argument has no batch-size limit.

## Remaining question

OPEN. With two fractional planes on a site the opposite recipient can now have a minus component. Its reverse overlap need not vanish. The rectangle from BM1826C cannot simply be deleted using this edge calculation. Next price those reverse overlaps jointly, allowing arbitrary phases and unequal spectra on the two sites. No claim of general optimality or device advantage follows.
