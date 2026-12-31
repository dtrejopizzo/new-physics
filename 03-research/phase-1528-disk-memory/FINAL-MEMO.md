# CLOSED · A sharp memory rate for the continuous disk
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1527-4. Radius dependence, rare-test converse and finite tail margins are post-design. Keep [1526](../phase-1526-memory-reuse/FINAL-MEMO.md) with r=2, τ=π/4 and one register of dimension d. Each slot uses a fresh [1471](../phase-1471-joint-disk/FINAL-MEMO.md) private mixed input with the SAME unknown z, |z|≤R≤1. No purification, pre-noise measurement, source bypass or intertrial communication to the noise. A receiver may choose arbitrary private passive orbital encodings per copy and retain their classical labels. Require one device, blind to these labels, with pairwise trace distance ≤ε_N between joint output records for any two z under every such product schedule. Allow arbitrary collective terminal readout. The lower bound needs only predetermined private random settings and the collected parity statistics. The upper bound holds even before collection. Logs are base two; the rate is log₂(d)/N, with free external randomness independent of inputs. No cost for block-preserving operations is inferred.

## DM1528A · PROVED · Least small-sector weight
The two one-dimensional small sectors B in 1527 are the complementary words L (both L sites occupied) and bS. Large sectors A contain the four split words. For any determinant measured after passive encoding let a,b' denote the moduli of its overlaps with the two original complementary words. Then a+b'≤1: the two overlaps are products of cosines and sines of the two principal angles, so apply Cauchy–Schwarz. Its probability is at least

    1/8 + (a²+b'²)/8 − R a b'/2.

For R≤1/2 this is ≥1/8. For R≥1/2 use a²+b'²≥2ab' and ab'≤1/4. Summing the two small words gives the minimum

    β(R)=1/4 for R≤1/2, and 3/8−R/4 for R≥1/2.

At z=R the split-word assignment attains the first value. The balanced encoder of 1524 D with negative polarity attains the second. Each spectator occupation has probability 1/2 by the maximally mixed one-body density. In both minimizing settings the two conditional B probabilities coincide.

## DM1528B · PROVED · Achievability with a reversible index update
Use the pre- and post-averages F of 1525, independently each slot. For fixed D charge and memory index j≥0, pair A word i in {0,1} at j with B at 2j+i. Rotate disjoint pairs through π/4. Every B index has a unique predecessor. Sector projection by the final F leaves the memory index classical on each branch starting at zero. The B output probability is exactly 1/2 regardless of initial sector and j, and F uniformizes the internal word. Thus with unlimited index the full output state is independent of z, since spectator weights are fixed and F removes other coherences. In particular it is fresh even conditional on the preceding output history and private setting. The index need not be independent of z.

Let the increment X equal +1 on A→B, −1 on B→A and zero otherwise. Conditional on the past and the current encoder, E X=1/2−Pr(B input)≤v=1/2−β(R). The bit length of the index, starting at zero, is bounded by the walk reflected at zero with increments X: appending a bit increases length by at most one and integer division by two removes one unless already zero. With d=2^h retain only pairs contained in the register. Couple to the infinite process until an attempted exit. The probability is bounded by

    δ ≤ N(N+1)/2 exp(−(h−Nv)²/(2N)),  h>Nv.

Indeed reflected height is the largest nonnegative suffix sum. For each interval of length l the conditional exponential moment of X−v is at most exp(t²/2) for t≥0 by the bounded-variable inequality on [−1,1]. Optimize Markov's inequality and union bound over intervals. Matched trajectories give identical output states, so pairwise trace distance is ≤2δ. This also holds after collection. With h=ceil(Nv+N^(2/3)) this tends to zero at asymptotic rate v. At R=1 and N=100000 choose h=40500: the bound on pairwise distance is below 3·10^−10. This is a sufficient capacity, not a finite-N optimum.

## DM1528C · PROVED · A converse against history-dependent learning
Fix R>0. Independently in each slot, with probability 1−α use the minimizing setting for +R. With probability α>0 probe the real coordinate by a balanced encoder with fair polarity. Apply private F to every input. Let X_out be the collected signed parity, zero outside charge two. Fix the external noise schedule and take the memory marginal before trial i under each hypothesis ±R, averaging all past inputs. These marginals may be completely different. Conditional on the spectator bit k and a uniform input within A or B, let t_A,t_B be the respective switching probabilities for the current marginal. Both are ≤1/2 by [1524 A](../phase-1524-transfer-budget/FINAL-MEMO.md). Thus g_k=1−t_A−t_B≥0. Let g_i^± average these slopes over k and schedules for each hypothesis.

The score equal to the probe indicator times polarity times X_out has expectation ±2H R α g_i^± by 1524 D, H=1/25. Polarity removes the history-dependent intercept because current settings are private and independent. Taking the mean over slots gives a statistic in [−1,1]. Trace distance ≤ε_N therefore implies

    mean_i g_i^+ ≤ ε_N/(H R α),

because the two nonnegative slopes add. No estimate assumes that the earlier memory states coincide. Randomized settings with retained tags are valid even if the guarantee is first stated for deterministic product schedules, by convex averaging.

For clarity, the corresponding entropy bound uses the +R marginal only, separately per external schedule. For a uniform electronic input of dimension n in one sector, the incoming joint entropy is log n+S(ω) for memory marginal ω. Purify it and condition analytically on the outgoing switch flag of probability t. The transition effect is ≤I/2. By the binary decomposition argument in [1527 C](../phase-1527-compressed-erasure/FINAL-MEMO.md), the flag's information about the purification is ≤h₂(t)−2t≤1−2t. The conditional joint entropy thus averages at least log n+S(ω)−(1−2t). Discarding the electron costs at most the mean log outgoing dimension. Ignoring the virtual flag only increases the entropy of the memory by concavity. Hence the entropy increase on A input is ≥t_A−(1−2t_A)=1/2−3(1/2−t_A). On B it is ≥−t_B−(1−2t_B)=−1/2−(1/2−t_B).

Private F makes the averaged electronic input a mixture of these uniform sector inputs independent of the current memory, also conditional on the schedule. Concavity thus gives entropy increase ≥1/2−Pr(B input)−3g_i^+ after schedule averaging. Since Pr(B input)≤β(R)+α, summing gives

    [log d−S(ρ_initial)]/N ≥ v−α−3 ε_N/(H R α).

First take N to infinity at vanishing error and fixed α, then α to zero. This proves necessity of rate v. The bound becomes weak at small finite R or fixed positive error. For R=0 the task is vacuous and dimension one suffices.

## DM1528D · PROVED · Rate and scope
Combining B and C, the sharp asymptotic rate for this restricted erasure requirement is 1/4 bit per use for 0<R≤1/2 and 1/8+R/4 for 1/2≤R≤1. At R=1 it is 3/8, below the half-bit rate for uniform simulation on arbitrary inputs in 1527. This is a distinction between input families under a fixed action cap. It depends on private encoding, allowed many-body rotations, the constant maximally mixed one-body marginal, and vanishing joint error. It is not a thermodynamic work bound. No claim is made for intermediate actions, nonpassive encoding or general quantum fields.

## Decision
Next determine whether the spectator-conditioned entropy argument is sharp for intermediate transfer action, where a transfer need not saturate and the no-transfer branch can carry extra information. Priority, implementation and all gates OPEN.
