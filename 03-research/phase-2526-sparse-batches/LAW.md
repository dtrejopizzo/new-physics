# How far does independent heralding remain rate optimal?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BD2523](../phase-2523-batch-depth/LAW.md), [UH2525](../phase-2525-universal-herald/LAW.md), [HP2524](../phase-2524-heralded-pair/LAW.md). We restrict the transfer identity to one unknown resource location without granting knowledge of its location to the receiver.

## SB2526A · CONDITIONAL · Model
Use b independent nominal eight-rail bundles of d=128 modes each, common efficiency 0<η≤.01 and independent twirls. Keep UH2525A's arbitrary joint passive Slater-assisted operations and one four-mode output. Require mean W on accepted records at least δ in (0,.30]. Write P for acceptance. Put p=Pr(N≥6), q=Pr(N≥4) for one captured total N. With at most 32 incident electrons, p≤binom(32,6)η⁶ and q≤binom(32,4)η⁴ by union bounds. Constants below may depend on δ and fixed bundle size, never coherent depth.

## SB2526B · PROVED · A finite occupancy inequality
For every integer k≥1, with L=binom(32,2), D=binom(d,2),
    δP ≤ binom(b,2)p² + bp Pr{Bin(b−1,q)≥k}
          + η/(1−η) √(L D k P b p).
Use the product mixture by local number labels. With no bundle of six or more, the conditional state is a mixture of determinants by BD2523B, so no positive contribution is possible. Two or more such bundles cost at most the first term by independence and ||W||=1. With exactly one, say j, discard from the upper-bound calculation those configurations having at least k other bundles with four or more. Charge their entire probability using the second term.

For each remaining label vector, resolve all spectators into normalized Slater inputs using BD2523B. They are supplied to the original joint map as fixed occupied modes in suitable bases, which makes each refined branch a UH2525B map on j alone. No setting or acceptance decision is changed. Apply bilinear transfer on the unnormalized n-sector at j, n≥6, summing Cauchy over all locations, number labels, spectator mixtures, pure components, accepted branches and orbital pairs. Spectator probabilities multiply both squared sums. The four-output sum is at most D b p by completeness for each fixed spectator input.

For the vacuum sum use UH2525C locally, replacing the pair-deleted sector by at most L[η/(1−η)]² times the unnormalized (n−2)-sector. The same physical branch acts on that replacement. Summing back over spectator mixtures gives precisely the original success-and-vacuum probability contribution at this lowered label vector, before the constant multiplier. For any fixed lowered vector the original location must now contain at least four electrons, and at most k−1 other locations can contain at least four. Thus there are at most k preimages, since restoring a location adds exactly two. This proves the vacuum sum is at most L[η/(1−η)]² k P. Charging all b possible locations here instead would lose the sparse regime. The argument would fail with a freely disclosed premeasurement number label controlling the network.

## SB2526C · PROVED · Growing-depth law
Using 2xy≤x²+y² to absorb half of δP gives
    P ≤ [b(b−1)p²+2bp Pr{Bin(b−1,q)≥k}]/δ
        + L D k bp η²/[δ²(1−η)²].
If b≤η^(−4+ε) for any fixed 0<ε<4, choose k=ceil(2/ε). The tail is at most (bq)^k/k! = O_ε(η²) by counting k-subsets, and b²η¹²≤bη⁸. Therefore P=O_ε(bη⁸). Repeating HP2524 independently and retaining the first success gives probability 1−(1−P₁)^b with P₁≥2w²·10⁻⁴η⁸, w=1/6. Independence preserves the witness on first success. Since 1−exp(−x)≥x/(1+x), the matching lower bound is Ω(min(1,bη⁸)) for all b. Thus the optimal success is Θ_ε(bη⁸) throughout this polynomial range. No claim about the optimal constant follows.

For arbitrary b take k=ceil(2e bq+2 log₂(1/η)). Then the tail is ≤(e bq/k)^k≤η² by k!≥(k/e)^k from integrating log. Hence
    P ≤ O(min(1,bη⁸[1+log(1/η)]+b²η¹²)).
In particular if b grows as η^(−α) with 4<α<6, this bound is O(η^(12−2α)), compared with the raw resource occurrence bound O(η^(6−α)). It need not be sharp. At b comparable to η⁻⁴ the tail also permits k of order log(1/η)/log log(1/η): for bounded bq and t=log(1/η) large, k=ceil(5t/log t) gives log(k/(e bq))≥(log t)/2, enough for the same tail. No exchange of a fixed-b limit and an unbounded receiver supremum is used.

## SB2526D · NO-GO · Scope
In the matched range a joint passive processor cannot improve the success exponent over independent attempts, even with arbitrary finite Slater auxiliaries. At b comparable to η⁻⁶ the upper bound permits constant success, whereas the independent lower construction only supplies order η². Resolving that interval requires more than bounding the probability of two active locations. This constraint concerns W extraction and does not compare phase information from a direct readout.

## SB2526E · NUMERICAL · Controls
[Checks](checks/control.py) enumerate the lowering map using the categories below four, four, five and six through eight, including collisions. They also check the binomial split on finite independent laws. [Output](experiments/control.txt). Priority open.
