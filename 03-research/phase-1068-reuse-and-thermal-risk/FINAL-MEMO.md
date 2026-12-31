# CLOSED · Metered recycling and a continuous thermal decision

## Record check

[Design](DESIGN.md), [search](bibliography/), [constant check](checks/reuse.py), [receipt](experiments/reuse.txt). Reopen [1067](../phase-1067-entangled-supply-stability/FINAL-MEMO.md) route 2. The new risk comparison is existential at adjustable bandwidth. It does not apply the projected deficit directly to thermal Fisher information. Priority OPEN.

## RTR1068A · PROVED · A branch resource bound

Use the projected experiment of ECS1067A, allowing also single-mode Lüders counts with subsequent reuse. Count one return each time a measured occupied mode is retained for further operations. Empty results can be supplied by vacuum. An occupied result fixes that orbital in a one-dimensional pure factor, independent of the remaining system conditional on the history. Order it first in the fermionic factorization, discard it and insert one fresh occupied mode at the same position. This gives exactly the same conditional state and record. Fermionic permutations are passive and all operations preserve charge. This argument fails for an unresolved projection onto a union of strings.

For any integer L≥1, denote by G the event of missing at least one partner with initial auxiliary charge plus occupied returns at most L. Resolve the auxiliary supply into pure fixed-charge components as in ECS1067D. Charge is a latent variable, not extra data required by the protocol. There exists ε>0 depending only on N,d,L and the chosen τ>0 such that

    Pr(G) ≤ τ W₀ + Δ/ε,

where Δ is the full common-phase score deficit, and W₀ is the ECS1067B bound with M=3N+L. Indeed in component j≤L reserve L−j filled modes. Simulate each branch destructively until it would exceed the reserve. At that boundary retain the original subtree for purposes of calculating scores. It is a valid refinement of the simulated prefix effect by the state replacement identity, applied to arbitrary signal inputs. Equivalently pull the effects back to the signal with all supplied modes fixed. The prefix tests in ECS1067C concern only the compressed effects and the actual descendant residual sums. They require no row representation for the descendants after the cutoff. Along any branch in G every occupied child tested before a vacancy is a physical binary count even if a later return would overflow. The antichain pruning, exposure recursion and terminal contradiction therefore apply unchanged to G. Components above the cutoff contribute zero to G. Average the bound, using convexity of classical Fisher information. This avoids the invalid inference that rare tails necessarily have small Fisher information.

Consequently at fixed N,d, positive missing probability s and bounded mean total charge cost H, take L≥max(1,2H/s), τ=s/(4W₀). Markov gives Δ≥εs/4. This also bounds protocols with unlimited zero-cost vacancies. It does not bound unmetered occupied recycling.

## RTR1068B · CONDITIONAL · Physical decision and quantifiers

For each fixed finite passive budget H≥0 there exists a finite carrier index and a finite prior concentration for which the following strict comparison holds. Use two slots of [1043](../phase-1043-thermal-partner-separation/FINAL-MEMO.md), with the same smooth window, thermal chiral line and source rotations, varying the integer sideband index B above 32. Use the selected triples only, with d=4/5 vacuum transmission. No extra correlated output spectators or loss ports are granted. Partner rank is charged by span as in 1061. Allow finite passive trees with the supplies and returns above, now constrained in thermal prior mean by H. Both receiver classes have thermal prior mean rank at most 1.70. The interacting receiver uses the ideal coherent instrument of [1061](../phase-1061-joint-classical-phase-record/FINAL-MEMO.md), with no bound imposed on its interaction cost. This is a comparison of operation classes at equal access cap, not equal hardware cost.

Let arm phases be u+v and u−v. On the two circles use independent densities proportional to exp(κ cos t), t in [−π,π]. Estimate (sin u,sin v) in summed mean square error with both outputs clipped to [−1,1]. This periodic target does not resolve antipodal ambiguities globally. Neither coordinate is disclosed.

For the selected thermal experiment uniform trace distance from the projected one is at most

    η(B) = 2 sqrt((32/B)^64 + exp(−π² B)).

Indeed split the sidebands at half the carrier distance, use the 32nd derivative estimate of TPS1043A, and sum over four occupation tests before projecting the input vector. The phase rotations and instruments contract distance. Thus any required positive tolerance can be reached with finite B in this ideal source model.

## RTR1068C · PROVED · A uniform prior-averaged score loss

Take L≥max(1,20H), τ=1/(25W₀), and ε from RTR1068A, reduced to at most one. Put δ=ε/20. In the thermal experiment the probability of rank below two is at least 1−1.70/2=0.15. Overflow of the charge cost above L has probability at most 0.05. Transfer only the bounded event G, including latent charge labels and returns, to the projected experiment. For η≤0.01 its prior probability is at least 0.09. At each phase point the common score bound applies by absorbing the fixed memory rotations into the passive receiver. This is pointwise analysis, not a parameter-dependent protocol. Integrate RTR1068A to get an average common deficit at least δ. The differential information is at most the full J=6/5. None of these arguments transfers an unbounded resource expectation between states.

## RTR1068D · PROVED · Strict two-coordinate thermal risk gap

For any fixed estimator write A_t=κ times its reported coordinate. Relative to reporting zero define gain in units κ^−2. For each coordinate periodic integration by parts gives

    gain_t = E[2κ sin(t) A_t − A_t²] = E[2 ∂_t E(A_t | u,v) − E(A_t² | u,v)].

The rightmost outer expectation is over the prior. The integrand is bounded above by the corresponding classical Fisher information by completing the square against the likelihood score. Null leaves have zero derivative. The identity also holds with independent seed mixtures by conditioning. Therefore summed projected passive gain is at most 2J−δ.

Use the two fixed scores U,V of JCP1061A as A_u,A_v. For κ≥16 no clipping is needed. Put r²=u²+v² using principal angles. The second directional derivative along this ray of the partial derivative of each score mean is bounded by 24r²: one commutator of diameter two, two of diameter at most 2r, and score norm at most three. For its second moment the bound is 36r². Both functions are even under simultaneous sign reversal. Their origin values are J. Thus the summed gain integrand is at least 2J−84r². This uses only derivatives of the interacting receiver, not of an optimized estimator.

Integration by parts gives E sin² t=E cos t/κ≤1/κ. On the central half circle t²≤π² sin² t/4. The outside probability is at most 3 exp(−κ/2) by using the central third circle in the normalizer. Hence E r²≤8/κ for κ≥16. The stop probability is at least 0.36−2r² as in JCP1061B, so at κ≥1000 and η≤0.01 its thermal mean exceeds 0.30.

Choose κ≥4000/δ and then B so η≤δ/(64κ²). The projected gain advantage exceeds δ−1000/κ. The summed clipped loss ranges from zero to eight, so transferring both risks costs at most 16η. With the sharper Taylor constant 84·8=672 the thermal advantage is strictly greater than δ/(2κ²). No Fisher continuity or uniform bound on passive tree size enters.

The constants can require impractically narrow priors and enormous bandwidth. This proves existence for each fixed resource budget, not a single apparatus separating all budgets. It does not certify a macroscopic gain, an advantage on an unknown full-band packet, or a universal ceiling. The outstanding resource question is whether the necessary divergence of occupied returns is also sufficient.
