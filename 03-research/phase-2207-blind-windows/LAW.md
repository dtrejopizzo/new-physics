# Simultaneous controls under exogenous drift
## Record check
[Design](DESIGN.md), [screen](bibliography/), [prior pooling](../phase-2206-lane-pooling/LAW.md), [error allocation](../phase-2202-sequential-budget/LAW.md). Internal reconstruction, priority open.

## BW2207A · CONDITIONAL · Blind physical assignment
Keep LP2206's paired pointers, trusted rotations, nondemolition targets, capture and independent pre-read assumptions. Replace stationary vote laws by an exogenous table: each lane in each early or late window has a ternary truth-relative response +1, 0 or −1 for a constant input. Multiply by the true sign to obtain the product report. Condition on the entire table, which can have arbitrary temporal and spatial dependence but is independent of assignments, source, jumps and masks. The same response must apply to a known control, dummy or signal of either sign. An unstable target may spoil its own block but cannot change control reports. These are physical blinding and isolation requirements, not consequences of random labels.

## BW2207B · NO-GO · Whole-cycle checks
If K out of T cycles are secretly reserved for qualification, some slot has audit probability at most K/T by averaging. In a perfect stable-null run, reverse all early spectator votes in just that slot (or all early votes). A rule accepting clean audits and always rejecting on a retained visible mismatch then has false rejection probability at least (1−K/T)R, assuming independent retention. With K/T=.05 and R=.95 this is .9025. This targets the unmodified trigger with audit-only cycles. Charging for unobserved faults or abandoning single-mismatch triggers changes the problem.

## BW2207C · PROVED · Within-window certificate
Randomly permute L physical product lanes separately for every window. Reserve four n-lane blocks for two spectators and two X targets early and two spectators and two dummies late. Replace skipped targets with dummies. Use m=L−4n known controls. If more than l controls are wrong, erase all reports for that window. Blanks do not count as wrong. Otherwise report each block sign at absolute margin at least j. Condition on the unordered union of controls and a specified block. If k of its n+m lanes are wrong, a conclusive wrong report on a constant target requires at least j wrong in the block and at most l wrong among controls. Its probability is bounded by

    H(k) = sum over i≥max(j,k−l) of choose(n,i) choose(m,k−i) / choose(n+m,k).

The maximum occurs at k=j+l. Couple successive wrong sets by adding one uniformly selected position. Until j+l only the block threshold matters and is increasing. Thereafter only the control ceiling matters and is decreasing. This is sharp for that conditional counting event. Blank remaining lanes attain it for a ternary wrong decision in the conditioned union. Set v=H(j+l). No population-quality assumption enters.

## BW2207D · PROVED · Uniform size
Set α=.05−4Nv−δ as in SQ2202G with δ=2.2×10⁻⁹. A visible mismatch requires at least one wrong report under the ideal null, costing at most 4Nv. Early X reports and late parity inputs, including their control erasures, are independent of the retention masks because allocations never change with skips. Conditional on the selected sign vector, apply SQ2202G's minority randomization unchanged. Its rejection probability is α by construction. Adding capture variation gives size at most .05 for every exogenous table, including a complete outage. This guarantee alone says nothing about detection power.

## BW2207E · PROVED · Power under sparse unrestricted failures
For power require at least N−B good pairs, each with both windows containing at least G=ceil(.84L) correct and at most W=floor(.01L) wrong entries. Require W≤l. Their controls always pass. A block with at least j+W correct votes reports correctly. Thus a constant good bank fails with probability at most

    u = sum over i<j+W of choose(G,i) choose(L−G,n−i) / choose(L,n).

Increasing the number correct can only help by nested sampling. Put U=u+.01 for pre-read X erasure. Remaining pairs may have arbitrary entries. At a pure endpoint charge any switch on these B pairs, even if detected. With c=5/N, b=.01, g=.98, R=.95 and f=.05 define

    s=Rgc exp(−c)(1−2u),   J=(1−s)^(N−B−1).

A retained single gap switch on a good pair with both bracketing reports correct supplies the decisive event. Conditional on the table, independent permutations and independent source-pair experiments give probability at most J of no such event elsewhere. The modified exceptional allowance is

    [Bc + 5(2b + g(2Ru + f(2u+2U)))] J.

The first term is a union bound on affected bad pairs, the rest charges good edge switches and missing reports as in SQ2202G. Wrong constant reports anywhere cost at most 6NvJ by C, including bad pairs. Replace the minority attenuation factor by (1−α/f)J since a hidden minority without another trigger requires no decisive event. The no-jump baseline, multiple-jump and large-count charges are unchanged. Indeed among at least .99N good pairs, each supplies an untouched usable record with probability at least 1−c−2u−2U>.75 independently conditional on the table. Hoeffding gives probability at most exp(−2(.99×.75−.5)²N) below 10⁻¹² of fewer than N/2 such records. Fewer than N/4 switches then cannot reverse the majority. All bounds survive mixing over allowed tables.

## BW2207F · CONDITIONAL · Implementation cost
Use N=100000 signal pairs at the same c as the visible control. Both windows always launch L data-side and L reference pointers including all dummies and controls. Thus 4LN physical pointers and 2mN known product controls are priced in parallel, with no initial training assumed. This counts pair cycles, not all preparations as shots. Switching, writing and required read latency must fit D_phys/100 per window with prior capture and survival conditions. The assumed good fraction is a deterministic window condition, not implied by an average efficiency or the observed control pass rate. No physical implementation or aggregate power certificate is claimed.

## BW2207G · NO-GO · Allocation leakage
If an apparatus learns which lanes serve the first early spectator before fixing its response, it can reverse exactly that block and leave all controls correct. Every retained pair triggers on a constant ideal null. Hidden permutations must therefore protect the physical control role, including timing and loading. An input-sensitive common fault is outside the theorem.

## BW2207H · NUMERICAL · Design comparison
[Exact calculation](checks/control.py), [output](experiments/control.txt). Post-design integer choices (L,n,j,l,B)=(160,26,16,1,100), (192,30,18,2,300), (256,40,23,5,500) give power lower bounds .992092, .992256 and .992199 versus matched visible upper .991808. The replay maximizes H over every feasible k independently of the peak proof. These sufficient points have different drift allowances and do not establish optimality. More simultaneous hardware buys protection against an isolated failure that whole-cycle audits miss. The small parity advantage is not a macroscopic reconstruction result.
