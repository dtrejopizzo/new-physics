# CLOSED · Destructive monitoring with false doubles
## Record check
[Screen](bibliography/). DERIVED. Reopen [1554](../phase-1554-heralded-port/FINAL-MEMO.md) without the coherent meter. Permutation feedback, allocations, efficiency partitions and the second experiment are post-design. Keep its four balanced chiral splitters, unknown t=.100±.001, b=.890±.001 (bath intensity), fixed unknown reference efficiency .9≤η≤1, independent losses, no dark counts, decoder tolerances and ideal passive gates. Keep iid preparations and matched delays. The reference is counted destructively before signal injection. Delay the bath long enough for classical feedback. No charge meter, non-destructive count or preselected source copy is used. Time and loss of that delay beyond the specified port model remain unpriced.

## DR1555A · PROVED · The posterior and the two experiments
Each occupied rail goes to the bath or reference with equal probabilities after tracing the counted reference and lost outputs. Different occupancy alternatives have orthogonal reference-plus-loss records, including on a missed click. Thus conditional on the click set the bath is a diagonal product. A clicked rail certainly has empty bath input. Each unclicked rail independently has bath occupation probability p=1/(2−η) in [10/11,1]. The observed count K has law Binomial(4,η/2). Given K alone, the populated bath subset is uniform conditional on its size j, with j distributed as Binomial(4−K,p). This marginal is passive-unitary invariant.

Both receivers use the same admission rule in each comparison. The first admits the disk only on K=2. The second admits it for every K. Neither receiver sees missed counts or the true bath charge. Both receive all signal charge sectors and K. The larger algebra also sees the click positions and may choose a passive permutation of the independent disk input accordingly. The smaller one can adapt any passive input rotation to K and earlier records and use arbitrary collective signal decoding. As in [1553 C](../phase-1553-bath-pattern/FINAL-MEMO.md), isotropy conditional on K moves these smaller-algebra rotations to the output. This statement would fail for rotations informed by the click positions. Granting the smaller receiver the same positions removes the record restriction.

## DR1555B · PROVED · Matched admission minimax bounds
On a science double, permute the signal so that in its logical frame the two unclicked rails are 1 and 3, a split pair. Undo the permutation for readout. Use these two rails as one logical rail pair and the remaining two as the other, with the [1554 B](../phase-1554-heralded-port/FINAL-MEMO.md) decoder. This does not require the unknown bath bits. The conditional mixture includes both true occupations, either single and neither. Every component has the same complementary coherence t²z/4. Let M_j bound the AB mass plus .01 times the two erroneous logical-word masses for j actual occupied unclicked rails, using the 1554 box enumeration. Either singleton gives the same sum by symmetry. Thus the science second moment is at most

    S = M₂ + (20/121) max(0,M₁−M₂) + (1/121) max(0,M₀−M₂).

This covers false doubles without estimating η. Their fraction among doubles can reach 21/121.

Use the first 9000 doubles as pilots, assigning the two clicked rails to A. Both bath inputs there are empty. Their signal count estimates t with second moment at most t+t²/2, since both output electrons there require the A input and its probability is 1/4. Use the next 26000 doubles for science equally split across disk coordinates. Double probability is at least 6(.45)²(.55)²>.367 by monotonicity up to .5. The probability of fewer than 35000 doubles in 100000 attempts is below exp(−57)<10⁻⁹ by 1554 C. Return zero on shortage. Each attempted slot consumes four reference-generator electrons. Both classes admit on average at most 37500 disk copies and can use all doubles. Conditional on the count sequence the pilot and science records are independent.

Use the transmission clip, midpoint visibility m=.9851 and disk projection of 1554 C. For completeness the twice-mean science vector has conditional mean t²v z, .9702≤v≤1, and total variance ≤16S/26000. Pilot RMS ≤.0035. Therefore the full worst risk is at most

    16S/(26000·.099⁴ m²) + [(.0149+2·.101·.0035/.099²)/m]² + 10⁻⁹.

At nominal t,b, let S_j be the AB mass at uniform bath charge j. On K=2 the smaller algebra has AB mass at least (10/11)² S₂. Hence by the circular prior bound of 1553 C, averaging independent admissions as in 1554 D, its risk is at least

    1/[1+37500 t⁴/(4(10/11)² S₂)].

These inequalities use the same number of attempts and the same count rule. They are not bounds for a comparator allowed to admit every shot while the resolved receiver only admits doubles.

## DR1555C · PROVED · All-slot local comparison
Now admit all 100000 disk copies. At K=2 use the same permutation. Otherwise use no feedback, a fixed pair grouping and ignore positions. Use a fair quadrature coin and the 1554 decoder on every slot. Let π_k denote the count law, and average over j with Binomial(4−k,p). Write A_k for the conditional average of S_j at nominal t,b. Let B_k be the corresponding average of M_j for doubles, and otherwise of the box bounds on AB plus .01 times the logical cross mass averaged uniformly at charge j.

At z=0, compare classical Fisher trace for the two coordinates. For the smaller algebra even oracle collective measurements have trace at most N t⁴ Σ π_k/A_k divided by two. Indeed for either coordinate the conditional symmetric logarithmic derivative in the AB block is the corresponding Pauli matrix times t²/(2 A_k). The block mass is A_k. Add the two product bounds of 1553 C after conditioning on counts. Other sectors carry no disk dependence.

For the resolved strategy let X be the signed decoder outcome. At center the conditional mean is zero for every nuisance and its derivative in the selected coordinate is t²v/2. The conditional variance is at most B_k. The functions X times indicators of count and selected quadrature are mutually orthogonal and orthogonal to all differentiable nuisance scores since their expectations vanish identically at center. Projecting coordinate scores onto these functions gives efficient Fisher trace at least

    N t⁴ (.9702)² Σ π_k/B_k divided by four.

This is a local score inequality at nominal intensities with parameter-independent decoder errors. It does not require knowing η to implement the measurement. It does not prove that an estimator attains that bound with unknown visibility, nor a full-disk risk separation for all-slot admission. The fixed-budget global risk result uses B instead.

## DR1555D · NUMERICAL · Outward enclosures
[Output](experiments/local.txt) gives S≤.014401, resolved risk ≤.102870 and oracle lower bound ≥.193728. This exceeds a 46 percent guaranteed reduction for the common double-click admission rule. For all slots the local Fisher trace ratio exceeds 1.0086 over .9≤η≤1 and 1.0844 over .99≤η≤1. To enclose each efficiency interval of width .0001 the [code](checks/local.py) bounds each positive factor in π_k and the conditional binomial masses separately at its extremum. The initial investigation with a unit bound on wrong logical mass was inconclusive. Enumerating the actual cross words tightened the estimate.

## Decision
The charge herald has been eliminated in this effective model. The global gain uses feedback and common admission. The stronger all-slot question still requires a calibrated finite-risk theorem. Test whether a readout-only protocol can avoid the conditional source permutation and price delayed propagation, dark counts and loss. Priority and all four gates OPEN.
