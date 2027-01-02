# Signed cancellation at the midpoint
## Record check
[Screen](bibliography/), [complex transfer](../phase-2835-complex-parity/LAW.md), [witness](../phase-2831-loss-planes/LAW.md). Reopen 2835-7 with signed sectors. Thresholds chosen after inspection. Attempts at .0035 and .0042 exhausted the subdivision depth near large second occupation. This does not refute either inequality. A preliminary corner shortcut was discarded in favor of all four corners.

## SS2836A · CONDITIONAL · Model
Use CP2835A–D including the repaired pair and g=.03441 as upper bound on G. Order occupations a≤b≤.8. When a=0 endpoint positivity forces u=h=e=0 and the correction vanishes. Otherwise set x=u/A, y=v/B with A=a(1−a), B=b(1−b). Here y denotes a score coefficient, not the incident parameter.

## SS2836B · PROVED · Determinant budget
Define t=4e/(Qg). Direct substitution gives

    G−tg = A x²+B y²+4ABxy/Q.

Since Q²−4AB=(a−b)², completing either square shows t lies in [0,1] and each of A x² and B y² is at most g L, where L=min(1,(1−t)Q²/(b−a)²), taking L=1 at equality. Thus their sum is bounded by g min(1,2L). This couples large determinant to small diagonal response when the occupations separate.

## SS2836C · PROVED · Signed sectors
Let s=|(1−a)x+(1−b)y| be the absolute independent double score. Positivity of the two endpoint double probabilities implies e≤ab(1−s). For e>0 the increase of that word divided by e is s²/(1−e/(ab))≤s, interpreted as zero for a dark word. The independent 10 score differs from the signed double score by −y. Its information decrease divided by e is its square times a(1−b)/(a(1−b)+e), at least

    (1−b) max(0,s−|y|)².

Here e≤ab is essential. Discard the other odd decrease and the off-diagonal decrease. For the vacuum increase divided by e use the upper bound

    g min(1,2L) [a/(1−a)+b/(1−b)] / [1−e/((1−a)(1−b))].

This follows by weighted Cauchy on ax+by. The same argument with inverse odds bounds s². Vacuum denominators stay positive since e≤g/4 and the vacuum product is at least .04.

## SS2836D · PROVED · Continuous coverage
The [check](checks/control.py) bisects a,b,t from their full intervals, discarding only boxes strictly out of order. Q is separately affine. First try the two even bounds of CP2835D. Otherwise subdivide s into twenty closed intervals. Use lower occupation gap and upper Q for L, lower B for the bound on |y|, and the lower s endpoint for the odd decrease and determinant cap. The root routine rounds upward in millionths by integer square root. The upper s endpoint bounds the positive term, optionally tightened by the double denominator when positive throughout. If the resulting signed coefficient is negative the increase is already nonpositive. Otherwise multiply by the upper e. Failure to certify any live interval requires further subdivision or an assertion failure. All comparisons are rational.

## SS2836E · NO-GO · Cancellation is incomplete
In the relaxed two-mode covariance problem take a=.01, b=.7, u=.005, v=0, h=√.0035. Both endpoint matrices lie between zero and .8I by diagonal entries and the determinant checks in the replay. Form their number-conserving quasifree states by independent occupations in each eigenbasis. The mixture has G=65/2871 but actual information 25392903/1067554007, exceeding G by more than .001. Thus endpoint positivity, attenuation and G alone cannot justify replacing the mixture by the Gaussian tangent as an upper bound. No embedding into this bank is asserted.

## SS2836F · NUMERICAL · Certificate
The [output](experiments/control.txt) verifies 236 visited live boxes including internal nodes and bounds the signed increase below .0046. It also evaluates the four word fractions and coherence contribution in E exactly.

## SS2836G · NUMERICAL · Transfer
Adding the .000189 response allowance of CP2835G gives information below .039199. The achieved .0319524 lower bound exceeds 81 percent of that ceiling. This compares arbitrary complex terminal pairs on the same guarded bank at the sharp midpoint. It does not certify equality with the real optimum, calibrated risk or universal limits. The missing constraint in E is simultaneous realization of signal and background by the same profiles.
