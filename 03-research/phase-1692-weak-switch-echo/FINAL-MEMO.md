# CLOSED · Logarithmic recovery without fixed monitoring
## Record check
[Coverage](bibliography/). Reopen [1691 D](../phase-1691-monitored-excursions/FINAL-MEMO.md) at vanishing monitoring. The angle-weighted bound was selected during analysis. Priority OPEN.

## WE1692A · PROVED · Conditional link
Keep the 1691 model but allow arbitrary fixed real rotation angles θ₀,θ₁. Write c_i=cos(2θ_i), s_i=sin(2θ_i), Δ=θ₁−θ₀. Run an X echo after gaps two and four, independently conjugating each four-gap group by a fair choice of memory I or X and forgetting it. Use idle interior slots. By the relative rotation calculation of [1686 C](../phase-1686-reflection-equivalence/FINAL-MEMO.md), exchanging the paths averages the relative matrix with its transpose, making the result scalar on the bath. Conditional on the band path the reduced memory multiplier for each group is
    V=c_i c_j+(1−δ)² s_i s_j,   i=b₂, j=b₄
with local gap indices. Populations are fixed. This adjoint identity applies to every joint input, so it composes even when the spin is retained.

At δ=0 the multiplier depends only on the XOR of the last two switches in the group. These use disjoint independent innovations and give the exact repeated channel with multiplier
    1−4p(1−p) sin²Δ.
At general δ do not assume independence. For any preceding history the expected deficit is at most
    H=4p sin²Δ + 2δ max_i s_i²,
since different endpoint bits have conditional probability 2p(1−p) and the change from δ=0 has absolute value at most 2δ max_i s_i². As |V|≤1, telescoping shows the expected product over any fixed next k groups is at least 1−kH. This holds also when a trial length is chosen by a fresh independent seed. [Checks](experiments/local.txt) test two successive groups.

## WE1692B · PROVED · Uniform weak cost
If nH≤C log n for fixed C, the optimal reading order is Θ(log n). A known upper bound C suffices. Let D be the largest power of two with D²≤n/(A log n), where A is a sufficiently large constant depending on C. Use active slots every four gaps. In each trial use the scale-D interaction of [1673 A](../phase-1673-recycled-rate/FINAL-MEMO.md) on Df active inputs for 1≤f≤D. Prepare a fresh balanced memory. Read a uniformly randomized quadrature with complex coding 2 or 2i times its sign. Ignore departing data for this coordinate. The conditional mean given previous trials and f is a positive multiple of exp(i fφ_D). Indeed the intrinsic modulus is uniformly bounded below by 1673 A and the remaining expected multiplier is at least 1−D²H≥1/2 by A. The bath may depend on previous trials. The switch innovations and fresh electronic inputs do not.

For completeness take ceil(B log n) independent uniform frequency choices. Score the grid in [−.2,.2] of mesh ≤κ/D as in [1687 D](../phase-1687-asymmetric-dwell/FINAL-MEMO.md). For each point at distance ≥.1/D from truth the uniform-frequency mean of one minus the phase cosine exceeds an absolute constant: for distances up to 4/D use D/4 through D/2, and above that use the geometric sum bound 1/(D|sin(distance/2)|)≤1/1.96 on the mean cosine. Hence the nearest point beats every such point by a fixed conditional expected margin for κ small. Bounded martingale concentration and a union bound over O(D/κ) grid points give localization within .1/D except with probability ≤n⁻² for sufficiently large absolute B.

Repeat ceil(B log n) times at f=D. The predictable means all have the same direction and modulus bounded below. The mean squared difference of the average observation from the average predictable mean is O(1/log n) by orthogonality of martingale increments. On a fixed small error disk angular loss is bounded by a constant times squared error, and outside use Markov. Lift nearest the coarse estimate and clip as in 1687 D. On coarse success the squared phase cost is O(1/(D² log n)) in expectation: errors above one radian cost at most a constant times 1/D² and have probability O(1/log n). Coarse failure costs O(n⁻²). The inverse slope is bounded by two. Take A large after B so 2 ceil(B log n)(4D²+1) fits half the slots. Use the remaining slots for Y and proportional independent gain pilots as in 1673. This proves O(1/n) summed risk. The silent-line bit lower bound of 1672 A applies regardless of monitoring.

## WE1692C · PROVED · Separation at matched switching
For 0 and π/4 at np=log n, all δ=O(log n/n) therefore require and permit Θ(log n) readings. For δ bounded away from zero the same experiment requires Θ(log² n/log log n) by 1691. Thus the two monitoring regimes are separated under the same hard reading metric. This does not identify a critical monitoring probability. Next resolve the intermediate δ window or compare with a physical dephasing model. No hardware or priority clearance. All gates OPEN.
