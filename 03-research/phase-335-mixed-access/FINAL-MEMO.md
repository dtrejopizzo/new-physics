# CLOSED · Mixed local access and sparse one-bit retrieval

## Record check

[334-1](../phase-334-local-cover/FINAL-MEMO.md) reopens with a coupling that changes at most one bit and a different central reply. [Search](bibliography/). Priority OPEN. Audit probabilities and factors were selected by exploring inverse moments before observations. No optimality claim.

## MAC1 · PROVED · A directional converse

Use LCV1's physical raw measurements and LCV2's unrestricted classical central simulator with shared past between trials. Let A,B count distinct trials queried only on the first or only on the second side, and P those queried on both, including sequential second requests. Queries may depend on earlier results. Put

    β=(1+1/√2)/2,   u∈[0,1−β].

For rejection J and any causal alternative in this measurement class,

    size ≥ E_alt[1_J (1−u)^A (β+u)^B β^P].

To construct the local null, condition on the simulated past. Start mathematically with a simulated physical output pair. Independently leave it unchanged with probability β, flip the first sign alone with probability u, or flip the second alone with probability 1−β−u. The modified conditional law is local. Indeed in the joint singles sector these flips commute with the local sign relabelings. The correlators shrink by 2β−1=1/√2, bringing every CHSH facet within two by LCV1. Marginals remain consistent and the interval proof there gives a local table. The other charge sectors were already local and shared random flips preserve locality.

Operationally sample this local table first. After the settings and outputs are available centrally, sample the simulated pair and flip variable by the reverse conditional law of the preceding construction. Zero-probability cells are irrelevant. Generate the alternative reply and next simulated history from the simulated data alone. In simulated-first order the independent flip marks are invisible to the alternative transcript. Conditional on that path all queried bits agree with the displayed probability product. On agreement the adaptive audit follows the same path. This proves the inequality without requiring physical access to future settings or conditioning the local tables on the current settings.

At u=(1−β)/2 put γ=(1+β)/2. For size ≤10⁻⁹ and power ≥.99, Jensen gives

    E[(A+B) log(1/γ)+P log(1/β) | J] ≥ log(.99×10⁹).

Taking u at each endpoint separately gives the analogous lower bound for (A+P)log(1/β) and (B+P)log(1/β) in conditional expectation. Thus a pure one-bit strategy needs a hard cap of at least 273 retrieved bits and must allow at least 131 queries on each individual side. The [check](checks/mixed.py) uses rational brackets. For mixed plans also retain the separate LCV2 bound with its α applied once per distinct queried trial: matching the whole pair suffices even when only one bit is read. In particular the weaker 131 number does not supersede 161 for pair-only retrieval. These bounds concern raw local records with no extra trusted side channel.

## MAC2 · PROVED · One random bit audits a ternary claim

Use SAR1's 50000 clocked trials and notation W for the raw win. Before an audit draw, the untrusted processor declares either a loss or one of the two winning pairs for the current settings. Malformed or missing claims count as a loss. On a loss assign factor b. On a winning claim audit with probability q, choosing one of the two local records uniformly and privately after commitment. Give factor c on a retrieved mismatch, otherwise a. Use

    a=1+x,   b=1−3x,   c=a−8x/q>0.

If W=0, each winning claim differs in exactly one bit. Its expected factor is (1−q/2)a+(q/2)c=b. If W=1 the expected factor is at most a. By BPT2 both conditional nulls give raw win probability at most .75 and hence conditional expected factor at most one. Reject only if the final product reaches 10⁹ and all requested records were supplied within the cap. As in SAR1 size is at most 10⁻⁹. The processor may know the settings. Honest accuracy is not required for size.

The central response alphabet has three values instead of two, implementable with two binary symbols per trial. A trustworthy copy of either side must remain available until the choice. Only one bit is retrieved on an audit, with no later request on the same trial. This is a peak local retrieval constraint, not an overall communication improvement over SAR1.

## MAC3 · CONDITIONAL · Correlated thermal power and honest errors

Assume the thermal source, gates, settings and no persistent quantum controller of SAR2. Conditional on history, settings and raw bits, suppose the correct declaration (loss or the actual winning pair) fails with probability at most r=.01. On a raw win let the probability of the opposite winning pair be at most δ≤r. A pair with one bit wrong is a loss. The two limits are separate physical assumptions.

With f(v)=(1−v)/a+v/c, the expected reciprocal factor on a win is at most

    w=(1−r)/a+(r−δ)/b+δ f(q).

On a loss it is at most l=(1−r)/b+r f(q/2). The check verifies f(q)>f(q/2)>1/b and l>w. This accounts for double errors on wins, which are caught on either arm. Apply SAR2's positive reciprocal-effect induction with these w,l. On the good subspace the mean raw win probability exceeds .805, so the compressed miss bound is m=10⁹(.805w+.195l)^50000. Include the coherence allowance 1.01m+101b₀ with b₀ the SAR2 thermal defect bound. Add the excess-demand bound (1+q(z−1))^50000/z^cap for z>1 from independent potential audit draws. The [receipt](experiments/mixed.txt) uses an exponential series upper bound for the power of the reciprocal moment.

| δ | q | x | z | trusted bit cap | miss upper bound |
|---|---|---|---|---|---|
| .0001 | .063 | .0061 | 1.13 | 3550 | 102 per trillion |
| .01 | .21 | .01 | 1.10 | 11500 | 70 per trillion |

The first plan retrieves at most 3150 bits in expectation and the second at most 10500. The latter needs no special double-error guarantee beyond r. Neither risk bound is an experimental result. Error assumptions differ from SAR2's binary parity link. One cannot interpret the smaller cap as a free reduction in trust.

## OPEN

Is the extra reply symbol necessary for sparse single-bit auditing? Determine what a binary processor reply can certify at the same local cap when only one side may be queried per trial.
