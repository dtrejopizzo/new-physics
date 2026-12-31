# CLOSED · Conditional setting dependence and loss of diagnostic information

## Record check

[336-1](../phase-336-binary-claim/FINAL-MEMO.md) reopens with nonuniform setting laws. [Search](bibliography/). Priority OPEN. The information comparison was added after the variation calculation. The full CHSH benchmark is known by SDP4 in the linked bibliography. We distinguish a single designated event from reproduction of a whole behavior.

## SDP1 · PROVED · Exact classical cost for the designated event

Let Z=(x,y,s,t) be the 16 settings of BIC5, uniform marginally. Let Λ label a local response table, absorbing private coins independent of Z given the initial hidden information. A hit means U=t and V=(−1)^(xy)s. Under an independent uniform draw each table hits at most six settings. Hence if every conditional setting distribution given Λ lies within total variation ε of uniform, the hit probability is at most min(1,3/8+ε). The same argument works conditional on prior history.

For hit frequency h≥3/8, mutual information in nats obeys

    I(Z;Λ) ≥ D_B(h || 3/8),
    D_B(h || p)=h log(h/p)+(1−h) log((1−h)/(1−p)).

Indeed relative entropy between the joint distribution and product of marginals decreases on grouping into hit and miss by convexity of x log x. The independent hit rate is at most 3/8, and the derivative in p is (p−h)/(p(1−p)). Use continuity at endpoints with infinite values allowed.

Both bounds are attained together. The [check](checks/bias.py) enumerates 24 maximal tables, each hitting six settings and each setting hit by nine tables. Choose a uniform table, then distribute h uniformly over its hits and 1−h uniformly over misses. The marginal on settings is uniform, and even conditional on each setting the hit rate is h. The conditional variation is h−3/8 and the divergence equals the displayed binary cost. This is a joint-law construction with unrestricted conditional setting laws, not a factorization into independent generators. The setting histogram cannot certify the conditional assumption.

## SDP2 · PROVED · Comparison with the full ideal Bell law

For the ideal isotropic CHSH behavior with unbiased marginals and win probability w=(1+1/√2)/2 at each setting, the same grouping proof gives D_B(w || 3/4) as lower bound for exact simulation. It is attainable: use the eight local axis tables winning three of four axis pairs. Draw one uniformly and put mass w/3 on each winning axis pair and 1−w on the losing pair. Draw the two ray signs independently and relabel both outputs. Each axis pair sees each winning output word three times and each losing word once across the tables, giving the exact required law. The construction also works at w between 3/4 and one.

The [receipt](experiments/bias.txt) encloses the full cost near .03207459 nats, while the designated event alone at h=w/2 costs about .00562689 nats. It uses the odd power series for log x with argument (x−1)/(x+1), summing 30 terms and bounding the tail geometrically. These are dependence costs for different distributional targets. The cheaper construction need not reproduce the two local marginals or the detailed audit record. Its cost is not a sufficiency threshold for defeating the entire protocol.

## SDP3 · CONDITIONAL · Perturbed fixed-target certificate

Retain BIC6, including fresh independent audit coins. Under either null condition on history and any classical preparation label. Require the conditional setting law within ε of uniform, with local response tables or the trusted convex Gaussian state fixed given that information. For the latter, any event probability averaged over settings shifts by at most ε since each conditional probability lies in [0,1]. The uniform hit probability is below 3/8 by BIC5 and BPT2. Divide every evidence factor by scale=1+(a−b)ε. The conditional factor expectation is then at most one, so size remains ≤10⁻⁹. Fair marginals alone do not suffice.

For power the same radius applies at every history to a classical setting generator independent of the loaded quantum registers conditional on history. It may adapt to prior observations. Keep the same honest conditional error limits. Let hit, opposite, l denote the three reciprocal upper weights in the check, in increasing order. Each setting gives a positive operator between hit times identity and l times identity for the weighted outcome sum. Thus changing its mixing law raises the average in operator order by at most ε(l−hit)I, by testing against every state. The inverse factors also acquire the multiplier scale. Replace each diagonal m in BIC3 by scale times [m+ε(l−hit)]. The checked product inequalities still hold. Demand probability rises by at most qε. Apply the same geometric moment and overflow proof, using log(1+y)≤y and log(1+y)≥y−y²/2 for y≥0 (by differentiation).

With 50000 trials, cap 3350 and the fixed binary design, ε=.001 gives a miss bound below .000155281, and ε=.002 gives below .009789378. The ε=.003 certificate degrades to .617392120. These ceilings do not establish a sharp noise threshold. The model does not cover direct communication of the opposite setting after the choice or arbitrary quantum side information.

## OPEN

Can trusted biased generators be handled by a design that uses their known probabilities instead of charging worst-case conditional dependence? Separate the information in the detailed audit transcript from the scalar hit rate.
