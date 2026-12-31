# CLOSED · A uniform penalty for incompatible local decisions

## Record check

[354-1](../phase-354-global-constellations/FINAL-MEMO.md) reopens for a joint bound on the full objective. [Search](bibliography/). Priority OPEN. Use the fixed [DRL1 row design](../phase-351-decision-leakage/FINAL-MEMO.md) and the whole GCO1 drive class. Duration was chosen after exploring the bound. This is a classical table constraint.

## JGT1 · PROVED · Pair penalty

Let r be the CWN1 maximum centered norm, with 0<r≤1/8. Enlarge each setting's Gaussian mean to norm exactly r by appending independent unit normal noise coordinates with setting-specific mean completing the squared norm. These artificial observations only help the decoder since it can ignore them. Under the common centered reference write X_z for the scalar projection along the resulting unit direction. Every X_z is standard normal and any pair is jointly Gaussian, including singular limits. The likelihood at z is L(X_z)=exp(r X_z−r²/2).

Set a=.007, b=.011, H=Φ⁻¹(5/8), J=Φ⁻¹(1/4). At each reference observation subtract threshold charges aL(H) per hit and bL(J) per win from the likelihood-weighted reward. A table's setting averages of these indicators are at most 3/8 and 3/4. Hence we may add back the corresponding constants at those ceilings. For a single setting the remaining three options are

    loss 0, opposite b(L(X)−L(J)), hit b(L(X)−L(J))+a(L(X)−L(H)).

Maximizing separately gives loss below J, opposite between J and H, hit above H. Integrating the maxima and restoring the constants gives precisely U(D) of DRL1 since the two reference tails have masses 3/4 and 3/8.

Pair settings with the same left choice, equal weight and opposite left target. The [check](checks/paired.py) verifies the requisite equal weight multisets in every row. If both scalar coordinates prefer hit, a common local table cannot supply both, and likewise for two opposite wins. The cost of abandoning a preferred hit at X>H is a(L(X)−L(H)). For J<X<H the cost of abandoning opposite is the smaller of b(L(X)−L(J)) and a(L(H)−L(X)). For the pair take the smaller cost. With l and u the minimum and maximum coordinates, respectively, the penalty before multiplying by the common setting weight is at least r times

    max(0, .007(l−.319), .9 min(.011(l+.674), .007(.318−u))).

Indeed .318<H<.319 and −.675<J<−.674. On the hit interval L′≥r and on the middle interval L′≥.9r by exp(−x)≥1−x. No independence of decoder decisions is assumed.

## JGT2 · PROVED · Uniform Gaussian integral

Write the two coordinates as cS±vT for independent standard normals S,T with c in [0,1] and v=√(1−c²). This represents every correlation 2c²−1. For c in [i,i+1]/100 use v≤(floor(√(10000−i²))+1)/100. On each .02-wide bin for S in [−2.5,2.5] and |T| in [0,2.5], bound cS by its corner extrema and v|T| above by the product of upper endpoints. This gives an enclosure for l,u in units 1/10000. The checker evaluates the displayed nonnegative penalty at the unfavorable endpoints, with integer numerator over 10⁸. Discarding exterior bins lowers the integral.

Each one-sided bin probability is bounded below by width times the density at the outer endpoint, rounded down to billionths. The exponential polynomial through degree 35 is a lower bound by the Taylor remainder sign. The absolute T bin receives double mass. Taking the minimum of the 100 full sums covers all correlations without sampling a correlation grid. The [receipt](experiments/paired.txt) gives expectation above .000223460 before the factor r. Since each pair uses two equally weighted settings, the common weights sum to 1/2. Consequently

    W(D) ≤ U(D) − .000223460 r/2.

This statement concerns all admissible waveform directions and all table decoders, including the orthogonal noise enlargement. The penalty uses only left consistency. It need not exhaust the loss.

## JGT3 · CONDITIONAL · Timing transfer

At D=2.74 the checker verifies r<1/8 and an upper reward below .011608948 using the unrounded integral lower bound and DRL3's directed Gaussian calculations. By GCO2 the unrestricted crossing lies strictly between 2.74 and 4. The MLG2 one-step mean guarantee therefore covers exposure through 2.74T under CWN4's timing, isolation and noise hypotheses, with the unchanged size and benchmark power. This improvement is a bound on the same protocol. No experiment was performed.

## OPEN

Can enforcing both arms or using a common covariance for all paired decisions further restrict the joint envelope?
