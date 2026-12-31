# CLOSED · A hard cap on retrieval, not on local trust

## Record check

[332-1](../phase-332-private-parity/FINAL-MEMO.md) reopens with selective post-response audits. [Search](bibliography/). Priority OPEN. The factors and cap were chosen by exploring inverse moments before any observations. Only the displayed design is certified. No optimality claim.

## SAR1 · PROVED · A bounded retrieval protocol

Retain PCH1's binary local records, H, P, reply R and private choices. Write W=1 if HP=1 and C=1 if HR=1. W is a mathematical variable even when never retrieved. R must be fixed before the current audit draw. For 50000 clocked trials use the following positive factors.

* C=0: use b=.982, no retrieval.
* C=1: privately audit with probability q=.03, independently of the current history and records. On an audited W=0 use c=.206. Otherwise use a=1.006.

Multiply the factors, starting at one. Reject the null only at the end if the product reaches at least 10^9. If another audit would exceed 1800, stop without rejection. Missing requested records likewise preclude rejection. The power guarantee assumes faithful availability up to the cap. Unretrieved apparent wins retain their full factor. No subsample is treated as representative by assumption.

Under either PCH1 conditional null the chance of W=1 given the prior history is at most .75. Conditional on all local records and the reply, the expected factor is at most a for W=1, and at most b for W=0 because (1−q)a+qc=b. Thus the product is a nonnegative supermartingale since .75a+.25b=1. Markov bounds false rejection by 10^−9 even with arbitrary central setting access, past audits and adversarial replies. Stopping without rejection can only remove rejections. For these factors, the conditional bound is tight against a local saturating table followed by always claiming a win. The argument does not need independent sea windows.

## SAR2 · CONDITIONAL · Power on the interacting thermal line

Keep OET4's finite-temperature loading, charge detuning, independent private settings, conditional gate model and PCH3's honest reply condition. Given history, choices and local bits, R differs from P with probability at most r=.01. Electronics may retain classical history, with no other channel to future registers. Use the uncapped process for analysis and extend it hypothetically after budget exhaustion using honest replies. A negative result on excess demand will be charged separately.

The expectation of the reciprocal factor given W=1 is at most

    w=(1−r)/a+r/b.

For W=0 it is at most

    l=(1−r)/b+r[(1−q)/a+q/c],

because the bracket exceeds 1/b. We have l>w. Let E be the true local W success effect at a fixed prior history. Summing the refined outcome effects with their conditional reciprocal weights therefore gives an operator at most lI−(l−w)E. By OET3 without electronic error (γ=1, ε=0), E dominates the fixed diagonal effect D=(I+p₊Pᵤ−p₋Pᵥ)/2. This domination concerns W before the reply. Thus the reciprocal moment operator is at most L=lI−(l−w)D independently of history.

For completeness, restrict to the diagonal good occupation event only **after** bounding the failure effect. The product reciprocal moment effect is bounded above by the tensor product of the L factors: induct backwards, bounding every history-dependent suffix by the same positive product, then sum over the current local outcomes with nonnegative weights. This uses only even local effects, fresh ancillas and classical feedback as in OET2. Markov in operator order bounds the failure effect F by 10^9 times that tensor product. Also F≤I.

On the diagonal subspace with both thermal defect counts at most 2250 the average eigenvalue of the D factors exceeds .805 by the [check](checks/retrieval.py). Arithmetic-geometric mean bounds the compressed F by mI there, with m=10^9[.805w+.195l]^50000. The complementary population is at most b₀=2(1+.3p)^50000/1.3^2250 for p=.0325+17/9000 by OET4. The loaded state need not commute with the good projection. For a purification split it into good and bad components before applying √F. The triangle inequality yields failure probability at most (√m+√b₀)². In particular the sum m+b₀ alone is not a valid bound without a cross-term argument.

Generate one potential audit coin per trial. Actual demand is bounded pathwise by the number of positive coins. Its excess tail is at most (1+.2q)^50000/1.2^1800 by exponential Markov. Add this tail to the preceding bound, using 1.01m+101b₀ to include the cross term. The total is below 306 per trillion. An initial arithmetic subtotal ignored coherence and was superseded before certification. See the [receipt](experiments/retrieval.txt) for rational ceilings. These guarantees concern the given thermal alternative, not arbitrary devices with bad replies.

## SAR3 · PROVED · Retrieval accounting and a converse

There are at most 3600 local bits retrieved and at most 3000 in expectation (two times nq). This replaces 50000 expected retrieved bits in PCH1. Two faithful local records must still be held until the current decision. In a synchronous implementation they may then be discarded. This assumes time for reply commitment and audit before reuse. It does not reduce the 100000 underlying local readings or 50000 replies. Product evaluation can use integer counts of the three factors and exact cross multiplication.

For any protocol with access only to settings, public data, replies and at most k queried local pairs, consider a local null producing independent fair bits on the two sides at each trial. Its central processor ignores them and simulates an alternative's causal distribution of local pairs and replies given the settings, keeping its simulated history. This is allowed under the unrestricted joint null. Couple to an actual alternative run using the same simulation draws and auditor randomness. Conditional on that simulated path, each distinct queried pair matches the simulated pair with probability 1/4 independently. On all matches the auditor sees the same path, including adaptive decisions. Hence false rejection is at least 4^(−k) times power for this null. In particular zero queries cannot separate the models. At size 10^−9 and power above .99 at least 15 pair queries are necessary. This weak converse assumes no extra trusted side channel, and leaves a large gap.

## OPEN

Determine the optimal tradeoff between trusted retrieval and false rejection at fixed power. Check whether asymmetric local access or an audit of only one arm can close the gap.
