# CLOSED · What a one-arm transcript retains

## Record check

[341-1](../phase-341-sparse-audit/FINAL-MEMO.md) reopens at fixed setting marginal with unrestricted hidden dependence. [Search](bibliography/). Priority OPEN. [SDP1–4](../phase-337-setting-dependence/FINAL-MEMO.md) include the known full CHSH cost. The observation channel and the sparse lift are essential qualifications here.

## SLI1 · PROVED · A common equalizer for hit and win

Let Z have any of the eight deterministic SATG1 designs or uniform BIC5. Write μ for its law, H=(−1)^(xy)st and (d,Hd) for a balanced target. A classical hidden variable Λ fixes a local answer table (private coins can be appended independently). Allow arbitrary joint laws of Z and Λ with marginal μ. No conditional independence between generators is imposed. There is no communication between arms before commitment. The central reply can use both records and Z afterwards. Use nats and write D(r||p) for binary relative entropy.

Take either the target hit or raw win event E with independent local ceiling p=3/8 or 3/4 respectively. For prescribed probability r≥p the minimum I(Z;Λ) is D(r||p) and the minimum worst conditional TV distance of Z given Λ from μ is r−p. Indeed under the product of marginals the event probability is at most p by SATG1 and SCL1. Grouping by E gives the information bound by the log-sum inequality and monotonicity in the second argument below r. Integrating the tablewise TV bound gives the other inequality.

For simultaneous attainment choose uniformly among eight axis tables A₀,A₁,B₀,B₁ winning three of four CHSH blocks and answer U=sA_x,V=tB_y. Each table wins mass 3/4 because blocks are equiprobable. By target balance each hits mass 3/8. Conversely at every setting the eight tables give each winning word three times and each losing word once ([check](checks/leak.py)). Thus each column also has event mass p. Multiply product probabilities by r/p on E and (1−r)/(1−p) elsewhere. Both marginals survive, each conditional setting law has the stated TV and the likelihood ratio depends only on E. This proves both equalities including endpoints by continuity. The win tilt realizes the entire isotropic law with winning words each of probability r/2 and losing words each (1−r)/2 at every supported setting.

## SLI2 · PROVED · Exact transcript prices

Fix that isotropic law with win probability w in [3/4,1]. Compare its honest transcript (yes exactly on the target) with local simulations allowing dishonest replies. Retain settings, reply, audit flag, arm identity and retrieved sign. Require exact equality in distribution. Audits use fresh private coins after reply, reliably reading the committed sign on a uniformly random arm. The reply is binary with no abstention. No truncation for demand in this comparison.

* Audit only yes with positive probability. The cost is D(w/2||3/8) and TV radius w/2−3/8. No audited mismatch is ever seen in the reference. A yes on a nonhit would have positive detection probability, so the actual hit rate must be at least w/2. SLI1 gives the lower bounds. The hit tilt at w/2 with truthful replies matches every observed word since no records are retrieved on no.
* Audit both replies with positive probabilities. The cost is D(w||3/4) and TV radius w−3/4, exactly the full isotropic behavior prices. To prove necessity, encode reply R as +1 for yes and −1 for no. On a sampled arm form X=R d U on the left or R H d V on the right. Its arm average is R d (U+HV)/2. This vanishes on a loss and is at most one on a win, with equality on every honest win. Thus the mean before audit thinning is at most the raw win rate, and equals w in the reference. It is observable by weighting sampled X by the reciprocal audit probability given the reply (zero contribution off audit). SLI1 gives necessity. The full win tilt suffices. This proof also applies to known positive sampling probabilities depending on setting and reply.

The information gap is strict for w>3/4. Independently keeping half of wins as hits sends Bernoulli w and 3/4 to w/2 and 3/8. The discarded wins and original losses have distinct likelihood ratios and are merged, giving strict log-sum contraction. This comparison concerns a classical simulation of a particular observation law. It does not identify microscopic interactions or assume a measured thermal source is isotropic.

## SLI3 · PROVED · Finite sensitivity and a block extension

With common audit probability q, classical leakage budget I and b the largest r in [3/4,1] satisfying D(r||3/4)≤I, the transcript TV distance to the reference is at least q(w−b)₊/2. Use the event audited and X=+1, whose probabilities are q(1+w)/2 and at most q(1+b)/2. Conversely a truthful hit-tilted simulator at the cheaper price agrees everywhere except possibly audited no, so TV is at most q(1−w/2). The bounds concern different budgets. Exact identifiability at arbitrarily small positive q need not give useful finite power.

For n independent setting draws marginally, a seed Λ correlated with the whole string and causal local tables determined by Λ and past settings (include all independent simulation coins in the seed), the minimum total information for either exact independent transcript is n times its one-round value. Indeed the chain rule gives Σ I(Z_i;Λ | Z_past) = Σ I(Z_i;Λ,Z_past) by marginal independence. The latter hidden variable fixes each current table, so the same one-round lower bounds apply termwise. Independent tilted simulations attain equality. Audit randomness stays external and private until after each reply. This does not cover a cap censoring later transcripts or a causal factorization constraint on hidden dependence.

## OPEN

Can two-sided single-arm auditing recover a useful finite-power advantage at the 3350 retrieval cap with thermal correlations and honest reply errors? Price the audit allocation before claiming an experimental improvement.
