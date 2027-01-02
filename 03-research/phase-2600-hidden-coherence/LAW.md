# Unknown timing and the cost of locating a phase reference
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SS2599](../phase-2599-sparse-standards/LAW.md), [HR1616A](../phase-1616-hidden-resets/FINAL-MEMO.md). Reopen 2599-1. Unlike the bounded-curvature window analysis, estimate a unit character by normalizing a real attenuation and separately model a hidden recurrence.

## HC2600A · CONDITIONAL · Two experiments
Use SS2599A with K=0, T shots, equal selectors, full collective capture and W=η³a⁴. Target z=β₂ under squared chord loss, allowing unknown d=β₁−β₂. The converse may fix d. Use the slot 2 versus 0 score in all upper bounds. With c,q as in CP2596, c²/q is comparable to W. No information about reset locations is supplied beyond each experiment's design below.

## HC2600B · PROVED · Dense coherence
Let 1≥u=cos Δ>0. Suppose a partition into contiguous segments of length at least L exists, each lying on an arc of width Δ. Assume T≥L≥32/u. Then the minimax order is

    min(1, 1/[T W min(1,L W)]).

Take disjoint artificial windows of length b=floor(uL/8) and ignore the remainder. At most T/L windows have an interior cut, a fraction ≤2b/L≤u/4. In each use the CP2596C ordered-pair estimator. Even in a contaminated window its expectation divided by c² exp(iz) is real by reversal and ≥−1. Hence the pooled radial factor is ≥u−(1+u)u/4≥u/2. The variance bound of CP2596C never required a clean arc, only independence conditional on the path and bounded means. Pooling and normalizing gives the stated upper order since b−1 is comparable to L for fixed u. For the converse choose floor(T/L) segments of length L, appending the remainder to the last. Reveal the partition and apply SS2599C with lengths below 2L. Thus precisely locating these boundaries is unnecessary for the rate.

## HC2600C · PROVED · Hidden pair law
Instead take independent known groups of slots. Within each group exactly one unordered pair e={i,j} is drawn with public probabilities p_e independently of the receiver. Its two origins are equal and uniform. All other origins are independent uniform, independent also of that pair's common origin. Nonadjacent edges permit a recurrence. Restriction to adjacent edges is a hidden contiguous length-two segment among singletons. Put S=Σ_groups Σ_edges p_e². The minimax risk over angles, averaging this prescribed origin process, has order

    min(1, 1/(W² S)).

For achievability use the independent fair settings and complex variables A,D of CP2596C. Sum p_{ij} A_i conjugate(D_j) for i<j over groups. Its mean is c² S exp(iz) since only the active edge survives. Conditional on the active edge, each inactive vertex has zero marginal mean and is independent of the rest. In the second absolute moment of a group only equal edges or two edges sharing a vertex with their two remaining endpoints exactly the active pair can contribute. Each expectation has modulus ≤64q² by conditional Cauchy-Schwarz and per-slot second moments 8q even given origins. For a fixed active pair each edge has at most one such distinct partner. By twice-product ≤ sum of squares the group second moment is ≤128q² Σ p_e². Independence across groups and circle projection prove the upper bound.

For the converse use the full simulator SS2599B. Compare to a base law with all independent uniform origins. Condition on prior groups, known d and the policy. Given the history, the base observation has no z dependence since x=y and the origin is uniform. The conditional density ratio for a fixed origin φ is 1+g_i(φ), identically one on no angular draw. On a draw it is F divided by its uniform-origin average. It is bounded below by a fixed positive constant, and |g_i|, |∂z g_i|≤C a² by SS2599B. Both functions have zero spatial average and zero conditional base expectation at each fixed φ, also for adaptive choices because the action at a fixed history is held fixed. Conditional second moments are ≤C W by the triple flag. All averages over φ below are normalized.

At fixed transcript the likelihood ratio of a group is

    R = 1 + Σ_{i<j} p_{ij} ∫ g_i(φ) g_j(φ) dφ.

Indeed each fixed-edge ratio integrates a product of two conditional ratios, since all other kernels are unchanged, including randomized policy kernels. Thus R is bounded below uniformly by the squared single-ratio lower bound. Group its derivative by later endpoint j. These terms are base martingale differences since g_j and its derivative are conditionally centered. At fixed φ the earlier sum Σ_{i<j} p_{ij} g_i has base second moment at most C W Σ_{i<j} p_{ij}² by the same orthogonality, likewise for its derivative. Multiply each earlier sum by the complementary later factor, condition on the past and use the later second-moment bound. Jensen for the φ integral then bounds E_base[(∂z R)²] by C W² Σ p_e². Dividing inside the expectation by R bounds the actual conditional Fisher information. Sum by conditional score orthogonality over groups, then use the two-angle test of SR2598C. This includes policies learning the likely active edge during each group. The overlapping-edge extension was added during proof.

## HC2600D · NUMERICAL · Timing price
With G groups of L equiprobable candidate edges each, S=G/L. Revealing the edge gives S=G. For G=4096 and L=16 the effective sums are 256 and 4096. The factor 16 compares information scales, not exact measured errors.

## HC2600E · NO-GO · Mere existence of near matches
For fixed Δ>0 promise only at least one adjacent pair within arc width Δ per group of 2L shots, all other locations unrestricted. Under independent uniform origins the chance any group fails is ≤G(1−Δ/π)^L by disjoint pairs. Condition this prior on satisfying the promise. Its output for any policy is within that failure probability in total variation of the unconditioned output, which at fixed d is z independent. If the bound is ≤1/4, opposite z values have distance ≤1/2, giving constant minimax risk by testing. Thus even growing G does not suffice for the weaker deterministic promise if L grows fast enough. This does not contradict C, which specifies the entire stochastic mechanism.

## HC2600F · NUMERICAL · Replay
[Checks](checks/control.py) verify the averaging and incidence bounds on a complete four-slot graph, the window bound and dilution example. No priority claim.
