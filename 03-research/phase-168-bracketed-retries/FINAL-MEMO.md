# CLOSED · Short groups with two sign anchors

## Record check

[Herald](../phase-167-heralded-sign/FINAL-MEMO.md), [risk comparator](../phase-138-finite-memory-gap/FINAL-MEMO.md), [prior leads](bibliography/), [exact arithmetic](checks/). Route 167-1 reopens with loss and a fixed horizon. Priority OPEN.

## BRR1 · PROVED · Acquiring data without a spacing assumption

Use 50000 fresh pairs with the CD1 source interface, common rail twirl, known zero baseline differential phase and at most J unannounced sign changes on the distinguished first rail of packet two after the pilot mixer. Signs on the first trial are unrestricted. No training block is needed in this model. Assume ideal storage and gates and independent uniform vacuum attenuation with transmission λ on each mode, constant but only bounded below by l. Both members of a signal pair are unknown. Joint replacement by independent known calibration inputs is allowed as in DSC3. The sign schedule is fixed before the run.

Repeat HSM1 until a sign is heralded. Collect b successful signal pairs, then repeat the pilot until the next sign is heralded. Continue until k such data groups and k+1 anchors have been obtained. Signal success means four particles counted in total. For successful signals use the PRI2 exchange product with a fresh fair real or imaginary axis as in RDI1. Success probabilities p=λ²/2 and q=λ⁴ for pilots and data follow from HSM1 and fixed charge with uniform vacuum attenuation. Indeed the no-loss operator is scalar on fixed charge, so conditional signal states are ideal. This rule needs no advance charge flag. On timeout return the disk center. Each trial, failed or successful, costs both source slots.

The total required length is the sum of k+1 and bk independent geometric waiting times with parameters p and q. For z=21/20 the probability of timeout is bounded by

    z^(−50000) M(l²/2)^(k+1) M(l⁴)^(bk),     M(x)=xz/[1−(1−x)z].

This follows by summing the geometric series on positive lengths, stochastic monotonicity and Markov's inequality. The bound is below one per million in every row below.

## BRR2 · PROVED · Sign correction and gain uncertainty

Condition on successful trial locations and the exogenous signs. This leaves successful signal scores independent since success is independent of axis and the sampling rule ignores their signs. For a successful data pair at time i use vector 12 Z e_axis. Its mean is s_i h and second moment 24 by PRI1–2. Multiply each vector by the average of the two bracketing signs. Average over all bk successes including zeros. The conditional covariance trace is at most 24/(bk).

A group with no changes contributes unit gain. Different endpoints give zero gain, losing one unit against at least one change. Equal endpoints with intervening changes lose at most two units against at least two changes. Consecutive anchor intervals share an endpoint but no transition. Thus the conditional mean is c h with 1−J/k≤c≤1. Divide by 1−u where u=J/(2k), then project onto the disk. Conditional variance and squared bias add, so including timeouts the worst risk is at most

    (24/(bk)+u²)/(1−u)² + 10^(−6).

| Minimum transmission l | b | k | Certified J | Risk ceiling in millionths |
|---|---:|---:|---:|---:|
| 1 | 5 | 7030 | 175 | 860 |
| 0.99 | 5 | 6790 | 155 | 858 |
| 0.98 | 5 | 6540 | 135 | 860 |
| 0.95 | 7 | 4520 | 80 | 853 |

All bounds are below FMG1's 870 millionths. Its ideal constant-sign submodel remains admissible and known joint pilots add no parameter score. These are sufficient budgets, not optimal counts. Constant control phases, a single known fluctuating orbital, independent loss and delayed classical processing are stronger restrictions than in the vector training problem. No result here asserts that real electronic capture has zero background occupation.
