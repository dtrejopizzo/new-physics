# Equal aggregate count caps, different access depth
## Record check
[Design](DESIGN.md), [screen](bibliography/), [all three-count trees](../phase-2923-sequential-counts/LAW.md), [calibration](../phase-2921-phase-budget/LAW.md), [thermal reset](../phase-2919-finite-pair-risk/LAW.md). Reopen 2923-7. Count a queried binary port even if it is empty. The cap was selected using an analytic mean bound.

## RB2924A · CONDITIONAL · Contract
Keep PB2921A with the same physical ranges. Both strategies have at most 100000 attempted emissions and 290000 queried occupations in total, including calibration. Four memory outputs must be available for the candidate. A classical controller can query orthogonal output ports one at a time, skip outputs without changing the others and reset the bank. The comparator may have the same four physical ports but query at most three per attempt as in SC2923A. Storage time between queries and reset energy are not priced. This is a count comparison, not equality of all hardware resources.

## RB2924B · PROVED · Random first-click rule
Choose independent fair port orders within the two arms after the analyzer rotation. Query arm one until its first click or exhaustion. If empty, reject without querying arm two. Otherwise repeat on arm two. Accept if both arms clicked and use the product of first-click signs. Counts commute, so a full string can be sampled conceptually before revealing any bits. On a double the random order has zero signed mean. Conditional on the full string the expected signed product, zero on rejection, is exactly the product of the original signed differences. This rule changes the acceptance event; using the old acceptance probability would be incorrect.

## RB2924C · PROVED · Unknown scale
First work in the ideal aperture frame. Write h=q(1−c)λ as in FR2919C. With one incident particle per arm the probability of any observed click on an arm is b=1−(1−η−h)(1−h). With vacuum it is b₀=1−(1−h)². Independent reset noise and thinning in the rotated basis give acceptance A=p b²+(1−p)b₀². This is constant across axes, phases and tasks. Since η≤b≤η+2h and b₀≤2h, A≥.225 and the conditional mean visibility pη²/A has the same lower bound g as PB2921D. By B the signed expectation before conditioning is unchanged. Hence the entire stopped calibration and target analysis applies to the new marks. Discard timing and unused observations for estimation.

## RB2924D · PROVED · Query cost
The order-averaged cost of arm one is 2−pη/2−h. Conditional on emission and on needing arm two, its mean cost is 2−η/2−h: a random first port has half the mean total count, independent of spin orientation. Under vacuum it is 2−h. Thus the total conditional mean is bounded by

    2−pη/2−h+p b(2−η/2−h)+(1−p)b₀(2−h)
    ≤ 2+pη(3−η)/2+4h ≤ 2.8808.

This holds given all earlier attempts. The count range is [2,4]. Run the unconstrained procedure conceptually. Iterating the conditional Hoeffding bound for that range gives overflow probability at cap M at most exp(−N(M/N−2.8808)²/2) for M/N>2.8808. In the actual algorithm check before each query. If another query would exceed the cap, stop and return zero. The added risk is at most R² times that probability since the zero decision costs at most R². Apply the original 2Ne TV correction once to the final capped experiment. No independence between stopping and estimation error is required.

## RB2924E · NUMERICAL · Hard budget
[Exact controls](checks/control.py) check all port strings and both orders in both arms. [Output](experiments/control.txt) bounds ideal overflow by 10 parts per billion. Including the aperture correction, four-port risk is below .000200524479. The SC2923 floor above .000201123571 still holds for the comparator because granting it up to 300000 readings only enlarges its choices. If η is additionally capped at .52 with the same lower endpoint, 267000 queries suffice by the same computation. These comparisons do not estimate actual experimental reliability.

## RB2924F · NO-GO · What cannot be claimed
Under only the aggregate cap, with no difference in access per attempt, the comparison class contains the proposed procedure. There is no strict advantage over that entire class. The proved difference is between a maximum of three queries on each independently reset pair and the option to spend a fourth on selected pairs. It is not powered by more total queries in the comparison, and cannot be attributed to the number of stored modes alone.

## RB2924G · OPEN · Next dependency
The emitter needs to produce a stable pair with unknown phase, matched reference states, finite energy width and fresh vacuum intervals. Check an explicit preparation and dissemination mechanism and the tolerance to departures from these assumptions before an operational hardware claim.
