# CLOSED · A binary witness and a separate local-realist control

## Record check

[680-1](../phase-680-waiting-basis/FINAL-MEMO.md) found a separable imitation of a variance curve. Use [679](../phase-679-renewal-source/FINAL-MEMO.md) and distinguish the setting assumptions of [620](../phase-620-bell-information-cost/FINAL-MEMO.md). [Search limits](bibliography/README.md). The split budget, herald control and operating point were selected during analysis. [Checks](checks/witness.py), [receipt](experiments/witness.txt) certify rational tail exponents, not observations. No novelty claim for Pauli fidelity or CHSH.

## RWT1 · PROVED · Exact adjacent-state boundary

Use the one-label aligned eight-mode source with maximally mixed marginal, start and close probabilities s,h, survival w and independent waiting dephasing visibility v on the odd site. Before conditioning on any previous detector records the stationary adjacent pair is

    ρ = λ [v Φ+(1−v)D]+(1−λ)I/64,    λ=sh²w/(s+h),

where Φ projects onto Σ_i |ii⟩/√8 and D is the uniform diagonal mixture of |ii⟩. The start occurs at stationary rate sh/(s+h) and must close at the next slot without reset. Distinct link endpoints have product marginals. The imitation replaces Φ by D.

Uniformly choose one of 63 traceless Hermitian Pauli strings P and measure P and its transpose, one binary outcome on each site. Their product Y has expectation

    (64 Tr(ρ Φ)−1)/63 = λ(1+8v)/9.

Indeed the complete orthogonal Pauli sum Σ P⊗P^T including identity is 64Φ by the matrix-unit expansion. Seven nonidentity strings are diagonal and the other 56 probe coherence. Every separable pair has fidelity at most 1/8 by Cauchy–Schwarz on product vectors and convexity. Thus its mean is at most 1/9.

Within this model the violation condition λ(1+8v)>1 is necessary and sufficient for entanglement. For the converse average the product projectors onto z⊗conjugate(z) for independent uniform fourth-root phases z_j of modulus 1/√8. Only phase-balanced terms survive, giving (I+8Φ−8D)/64. Take weight 8λv of this separable mixture, weight 1−λ−8λv of I/64 and weight λ of D. They are nonnegative below or at the boundary and reproduce ρ exactly. No such converse is asserted outside the family.

In the trusted sector with exactly one fermion in each of two disjoint banks this also excludes convex mixtures of quasifree states on the banks. A positive mixture supported in that sector forces each component there almost surely by the zero expectation of its complement projector. Fixed local charges kill interbank two-point terms and anomalous contractions. Wick factorization then gives product expectations of every pair of local matrix units a_i†a_j and b_k†b_l. These span the sector algebra, forcing a product density. Leakage or postselection before checking this premise requires a separate analysis.

## RWT2 · PROVED · Finite test with renewal dependence

Use s=h=.8, w=.98, v=.96 as hypothetical values. Test m=24000 disjoint consecutive pairs and reject the conditional separable null at average Y≥.16. Settings are fresh, independent of the input and recorded past. The null requires separability of each tested pair conditional on previous data, as for a global mixture of site products. Separability of unconditional two-site marginals alone need not imply that property. Under the null the upper-tail bound is exp(−m(.16−1/9)²/2). This shared-setting test assumes trusted local measurements. A classical box told the common setting could fake it.

For clarity the concentration rule used here is that centered conditional increments of range length l have conditional exponential moment at most exp(t²l²/8). The second derivative of the log moment is a tilted variance bounded by l²/4 by centering at the range midpoint. Integrate twice, iterate and optimize the exponential Markov bound.

Here is a count bound valid from either initial controller state. Before each pair let X be one for empty and zero for pending. After two steps E[X'−1/2|X]=.36(X−1/2) by the symmetric transition matrix. Let H indicate an internal start and close, additionally requiring survival with probability z if specified. Its conditional expectation is aX with a=.64z. Put d=a/.64. Then H−a/2+d(X'−X) has conditional mean zero and range length at most 1+d. Telescoping bounds the probability of fewer than mx successes, when m(a/2−x)>d, by

    exp(−2[m(a/2−x)−d]²/[m(1+d)²]).

For z=w and x=1/4 the exponent exceeds 49. Conditional on the full link and reset pattern (not the measurement results), the source is a product of surviving links and singleton states. Each tested pair touches at most two other tested pairs through external links. Color this dependency graph with three colors by greedy coloring. Scores within a color are independent because their underlying link factors are disjoint, including after tracing unused ends. Settings are independent across pairs. Only surviving internal links contribute nonzero conditional mean, (1+8v)/9. With ≥m/4 such links the mean gap above .16 is at least g=(1+8v)/36−.16. Applying Hölder with exponents three to the three color exponential moments gives a centered total moment bound exp(3mt²/2), hence miss probability at most exp(−mg²/6) on these patterns. Its exponent exceeds 26. The unconditional miss bound adds the link shortfall probability. A hidden ongoing link at the start can be traced on its outside end. No detector feedback into the source is allowed under the alternative.

## RWT3 · CONDITIONAL · Independent settings and a heralded Bell control

Use the next 26000 pairs. Require a trusted real-time herald of start followed by immediate close, regardless of survival. This is extra controller information unavailable in RWT2. Route the two electrons to distinct stations and delay both choices until the herald, retaining the first electron with the stated visibility. Use the first 7000 heralds, counting insufficient heralds as failure to certify. The count argument at z=1 bounds this failure by exp(−33). No outcome-dependent rejection or detection postselection is allowed.

On a herald the two-site density is RWT1 with λ=w. On the first logical qubit of each eight-mode register measure Alice's Z or X and Bob's (Z±vX)/√(1+v²), indexed by independent fair bits x,y. Ignore the two spectator qubits. The Bell vector factors into three Bell pairs. Thus ZZ has mean w, XX has mean wv and mixed terms vanish. The probability of product (−1)^(xy) is 1/2+w√(1+v²)/4. The angle uses the specified alternative visibility. It is fixed before the run.

Reject a local hidden-variable model if the win fraction is ≥.795. For a deterministic local table the product of the four possible output products is positive while the required product is negative. At most three settings win. This persists under mixtures and arbitrary past history with fresh independent settings, pre-choice heralding and no interstation communication during the trial. The false-positive probability is ≤exp(−2·7000·.045²), even with adaptive stopping from herald shortfall by padding missing trials with losses. Under the specified independent reset model each selected internal link uses distinct source factors and survival coins, conditional on the controller transitions without survival marks. The win lower-tail exponent exceeds 26. The test is not a loophole-free experiment. The assumed spacetime isolation, herald, timing, setting independence and unit detection are essential.

## RWT4 · CONDITIONAL · Budget and scope

The two stages consume 48000+52000=100000 emitted electrons. There is one binary measurement per used electron, with extra settings, herald metadata, two stations and delayed routing in stage two. This is not the earlier single-line binary telemetry model. No spare emissions are allocated to calibration. At the stated point all six tail exponents exceed 25. Since e>2.7 and 2.7^25>10^10, each term is below 10^(−10). By union bounds both tests succeed under the alternative except with probability below 4·10^(−10), and under the intersection of the two nulls the probability of either false rejection is below 2·10^(−10). These are prospective conditional guarantees. The first test alone has the entire separability boundary in expectation; the chosen finite threshold only gives the displayed power at the specified operating point.

## OPEN

Eliminate the herald assumption or prove its cost necessary. Include no-click assignments, background charge contamination and rate calibration. No release, empirical claim or independent priority clearance.
