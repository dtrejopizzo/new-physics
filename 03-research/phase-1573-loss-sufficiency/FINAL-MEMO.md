# CLOSED · A discontinuity in the price of calibration
## Record check
[Screen](bibliography/). DERIVED. Reopen [1572](../phase-1572-adaptive-frontier/FINAL-MEMO.md) with a single common unknown efficiency η, independent losses and no dark counts. The interval, grid and polynomial certificate were chosen in analysis. Keep the nominal uniform split port, balanced four-pair mixer and perfect phase convention. One query reads one destructive detector bit, including a miss. Every potential click has independent survival η. Commuting output measurements allow sampling all losses before querying. No thermal or physical gate claim.

## LS1573A · PROVED · The angular tangent and the support
For supplied direction u put x=u·z. The detected word y has probability

    p_y(η) + H x η⁴ d_y,

where p_y(η) is the thinned 1572 baseline, H=.0025 and d_y is the product of the four pair differences divided by 16. Indeed the signed single-pair contrast between 10 and 01 thins to η times itself since the two missed events at 00 cancel. Tensor the four contrasts. At 0<η<1 the support is the downward closure of the original support. Every valid word has all single-bit neighbors there: dropping one click is possible and raising one creates a double on a site which can belong to the companion, with the other companion site singly occupied. All signal subsets have positive baseline probability.

Call a tree sufficient if a parameter-independent kernel recovers the full law from its labelled transcript. For finite words it must have constant likelihood ratios inside each positive-probability leaf: apply strict convexity of the squared likelihood ratio relative to a fixed interior law. Conditional expectation on the transcript contracts its second moment, and simulation back forces equality. This applies almost surely to random seeds, using a countable dense parameter set and continuity. Conversely such leaves admit parameter-independent conditional completion.

At known interior η a leaf may stop exactly if no valid completion remains or the word is complete. A nontrivial cylinder containing a valid word also contains an invalid neighbor. Their disk likelihood ratios differ. If η is unknown on any nontrivial interval, every sufficient leaf must instead identify the entire detected word up to impossible completions. Indeed any two-or-more feasible completions include a nested pair differing by one bit by downward closure. At x=0 each probability is a polynomial with leading positive term of order η raised to its click count near zero. Different orders preclude proportionality on any interval, however narrow. Exact sufficiency for all parameters therefore permits only logical inference of unread bits. This concerns joint statistical equivalence, not an assertion that every disk loss requires every nuisance detail.

## LS1573B · PROVED · When calibration loss affects disk inference
For the simple pair-order stop of 1572 let p be total valid probability and a=Hη⁴. All valid words of each parity have equal mass by local orientation symmetry. Their two sign probabilities are (p±ax)/2. Invalid probabilities are independent of x. The disk-direction score is thus preserved exactly by this stop. For scalar x and unknown η the cross information is

    I_xη = a x (p a'−a p')/(p²−a²x²).

This follows by summing the two sign contributions. The ratio p/η⁴ is strictly decreasing: each pre-loss word with all pairs nonempty contributes its baseline mass times [2(1−η)]^j for j double pairs, and positive-mass terms with j>0 exist. Thus the cross term vanishes at x=0 and is nonzero elsewhere in the interior. Efficiency is locally identifiable even after stopping because the first bit has mean η times its known positive baseline.

The stop decreases I_ηη strictly for every interior η. For example, conditional on a detected double in the first pair the stop retains no more bits. This event requires a true double and both detections. The conditional probability of a later click on a fixed possible rail is then η times a positive constant independent of η and x. Its conditional Fisher contribution is strictly positive. Since the x score is retained, the cross term is unchanged. The efficient scalar information I_xx−I_xη²/I_ηη is exactly preserved at center but strictly smaller at x≠0. This comparison uses one specified orientation, or the radial component with a second orthogonal axis and a state along the first axis. It does not assert an optimal nuisance-adjusted matrix away from center.

## LS1573C · NUMERICAL · Optimal trees
At a node with observed mask M and positive bits y, charge its unconditional baseline probability for another read and minimize the sum of child costs over unread bits. Stop for free exactly under A, including null nodes. For the joint rule it suffices to test if y with one unread bit added has positive thinned baseline. This backward recursion is exhaustive by induction. Baseline cost is a lower bound at the center and attainable uniformly in x by randomizing a within-pair label swap, retaining its identity and undoing it in reconstruction. The baseline is invariant and the signed part reverses. Pointwise joint minima allow design at a target η but require sufficiency over the entire interval.

[Exact results](experiments/local.txt), rounded expected probes:

| η | known optimum | joint pointwise optimum |
|---|---:|---:|
| .50 | 2.91804 | 7.95566 |
| .90 | 3.31873 | 7.68790 |
| .99 | 3.18119 | 7.57038 |
| .9999 | 3.15868 | 7.55579 |

Low known-η costs reflect a less informative full experiment. The comparison is always to the corresponding lossy record.

## LS1573D · PROVED · One fixed policy for the whole interval
Freeze the joint minimizing tree at .90 with lowest-index tie breaks on reachable nodes. Let c_j be its expected depth at center when exactly j of eight detectors are uniformly enabled. The [rational recursion](checks/local.py) verifies c₀≥…≥c₈ and the signed depth moment equals zero. With independent losses cost is E[c_J] for J binomial(8,η), nonincreasing by common-uniform coupling. The signed depth contribution stays zero by A. Support pruning remains valid at η=1. Thus a single policy achieves the minimax joint cost on [.90,1],

    492025655395673 / 64000000000000.

The lower bound follows at .90. The price of any uncertainty does not converge to the noiseless known-law cost as the interval shrinks to one. For every interior η a sufficient tree must read all eight bits on a no-click word and must obey the same joint pruning constraints. At the endpoint the minimum under those constraints is the limit of the finite-tree minimum by continuity. In particular the first two queries can never suffice to infer the remaining bits on the all-zero prefix. A stronger uniform obstruction follows because if no double has yet been observed then any one unread bit can be added to the observed ones (at most one double is created, always in the downward support). Therefore at least one double must be observed to save any query. The [endpoint check](checks/) gives 483560873/64000000 for this minimum. The frozen tree attains it, so the limiting minimax cost is about 7.55564 versus 3.15845 when perfect efficiency is known. Next seek approximate equivalence at finite calibration precision. Priority and all four gates OPEN.
