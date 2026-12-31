# CLOSED · Three-way exclusions in the sparse local game

## Record check

[355-1](../phase-355-paired-tails/FINAL-MEMO.md) reopens with both arms. [Search](bibliography/). Priority OPEN. The threshold choices were tuned by deterministic scans. Use the same JGT1 Gaussian enlargement and the SATG1 row design. The extra inequality below comes from the joint local game, not a sum of two penalties on the same observation.

## JCF1 · PROVED · All three categories conflict on a saturated face

Represent each setting by an edge with integer weight 16μ. In each right column there is one heavy edge of weight two and two light edges of weight one. Split the heavy mass into two units, pairing one with each light edge. Both units retain the same observation and assigned response. There are eight pairs of total common weight 1/2. The right targets are opposite within each pair. Thus two hits or two opposite wins are impossible for every deterministic table.

Moreover on the maximal local face **two losses are impossible** in each pair. The [check](checks/joint.py) enumerates all 2⁸ left and right sign assignments. The three integer payoffs before edge weighting are 0,11,18. The maximum weighted total is 174. For all 40 maximizing tables and every heavy-light pair the two payoffs sum to a strictly positive value. The checker verifies the hit mass is half the win mass on every table and the next total is 145. Thus outside the maximizing face the win mass drops by at least (174−145)/(16·14.5)=1/8. Mixtures can be handled at the realized table, before averaging.

In particular, for arbitrary reference frequencies or likelihoods the six possible ordered assignments of distinct categories per pair give an immediate relaxation on the maximizing face. Simultaneous saturation of the individual pair optima is not assumed. The loss exclusion uses both arms even though the pairing is by right column.

## JCF2 · PROVED · Charging nonsaturating tables only once

Take r≤.13, thresholds H=.41, J=−.71, a=.007, b=.011 and likelihood L(x)=exp(rx−r²/2). Subtract charges aL(H) on hits and bL(J) on wins as in JGT1. The separate optimum with restored maximal charges is

    C = a [Φ(r−H)+(3/8−Φ(−H))L(H)]
      + b [Φ(r−J)+(3/4−Φ(−J))L(J)].

For l,u the smaller and larger standard coordinates of a pair, subtract r times its common weight times

    max(0, .007(l−H), .89 min(.011(l−J),.007(H−u)), min(.01,.0066(J−u))).

The hit and opposite terms follow as in JGT1 using L′≥r above H and ≥.89r between J and H. The last term applies when both prefer loss. On the maximizing face one must abandon loss, paying at least b(L(J)−L(u)). On [−3,J] use L′≥.6r, and below −3 use monotonicity and the cap since .0066(J+3)>.01. All derivative bounds follow from exp(x)≥1+x. For a nonsaturating table the unused win charge alone is at least .011·.89/8, exceeding the sum of all capped loss penalties, at most .01·.13/2. This pays for every loss conflict even if both losses actually occur. The other terms are paid by separate decision regrets. Splitting heavy weights preserves their total mass, so no term is used twice.

## JCF3 · CONDITIONAL · Exposure transfer

The [receipt](experiments/joint.txt) uses the JGT2 correlation enclosures with integer penalty denominator 10⁹. It gives a uniform penalty above .000308730 before r and the common weight sum. At D=2.76 the reward upper bound is below .011609874. For clarity, the checker evaluates C at the upper radius because each term Φ(r−t)+(p−Φ(−t))L(t) has derivative L(t)[φ(t)+(p−Φ(−t))(t−r)] where φ is the standard normal density. For both chosen thresholds the second summand is nonnegative. For the positive coefficient of L use exp(x)≤1+x+x² on [0,.1] by the exponential series, and for the negative coefficient use the tangent lower bound.

By GCO2 and TRW3 the unique crossing lies in (2.76,4). The nonoverlapping, isolated CWN4 experiment retains the MLG2 size and benchmark power through 2.76T. This is a small improvement. It does not identify the maximizing constellation.

## OPEN

The same heavy likelihood reappears in two pairs. Determine whether the full game can be bounded by a direct Gaussian support-function comparison that keeps these likelihoods identical, instead of tightening further scalar thresholds.
