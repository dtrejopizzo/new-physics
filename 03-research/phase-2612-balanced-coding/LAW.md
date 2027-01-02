# Equal mean sensitivity need not mean equal precision
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HY2611](../phase-2611-hybrid-code/LAW.md), [CC2610](../phase-2610-collective-contrast/LAW.md). Reopen 2611-5 away from zero. The contrast example and interval were chosen during analysis.

## BC2612A · CONDITIONAL · Interface
Use HY2611 with fair axes, independent depolarization, known fixed electronic hit probability q>0 and unknown contrast t=r/2. Compare two independent monitors per block with two storage cells. The first is redundantly encoded after measuring the second and reusing its cell. Record the syndrome even on failure. Axes and signs are disclosed only after encoding. Information units are per monitor for t divided by q. Gate, reset and readout durations are not priced. The benchmark includes the single-cell instruments of HY2611B and joint final measurements on their outputs.

## BC2612B · PROVED · An exact dispersion identity
Suppose a hit yields a recorded class with squared sensitivity X in [0,1] of parameter-independent distribution, followed by a bit B with conditional mean t√X. This includes a useless class X=0 by supplying a fair coin. In the monitor protocol the bit is the product of the electronic and decoded signs. Differentiating (1±t√X)/2 gives information E f(X), where u=t² and f(x)=x/(1−ux). For m=E X,

    E f(X) − f(m) = u E[(X−m)² / ((1−um)²(1−uX))].

Indeed subtract the tangent at m by common denominators and take expectations. Thus at fixed mean the flat response minimizes information, strictly unless t=0 or X is constant. Also f(X)≤X/(1−u), with equality for u>0 exactly on the endpoints. These are comparisons within this readout family only.

Put l=ν², a=(1+l)/2. Direct noisy storage has X=l. The encoded first monitor of HY2611C has X=0,l/a²,l²/a² with probabilities 1−a,a/2,a/2. Its mean is l and all values are in [0,1] by (1+l)²≥4l. Therefore C=E f(X) strictly exceeds direct storage D=f(l) at every nonzero t and 0<l<1. This is a statement about one encoded monitor using two cells, so the second monitor must still be counted.

## BC2612C · PROVED · Equal-resource advantage and realized variance
The measured second monitor gives E₀=1/[2(1−u)]. The best one-cell value is M=max(E₀,D) by HY2611B. The two-cell average H=(E₀+C)/2 beats M exactly if C−D>|E₀−D|. At l=1/(2−u) both endpoints agree. Hence for every 0<|t|<1/2 in the statistical family there is an open interval of storage strengths giving strict advantage. This construction does not improve the balanced center.

For an explicit fixed estimator include misses as X=0. For the measured monitor conditional on a hit take X=1 on a matching axis and zero otherwise. Each of the two records has the bit law in B and they are independent by reset and fresh inputs. For N independent two-cell blocks and a preselected t₀ put

    I₀ = 2Nq H(t₀),
    T = t₀ + Σ √X (B−t₀√X)/[(1−t₀²X) I₀].

Here the sum runs over the 2N records with I₀ in each denominator. Its expectation is t for all admissible t because the numerator before division by I₀ has expectation (t−t₀) E f_{t₀}(X) per record. Its variance at t₀ is 1/I₀ by independence. For any t the second moment of each unscaled summand (before division by I₀) differs from its value at t₀ by at most 2|t₀||t−t₀| E f_{t₀}(X)/(1−t₀²), by expanding the bit square. Thus

    Var_t T ≤ [1+2|t₀||t−t₀|/(1−t₀²)]/I₀.

Every regular locally unbiased comparator has variance at least 1/(2Nq M(t)) by differentiating its expectation and using Cauchy-Schwarz with its score. For |t|≤1/4 both endpoint functions have derivative magnitude at most one by differentiation. At t₀=1/5, l=25/49 and |t−t₀|≤1/1000, M(t)≤25/48+1/1000. The [rational check](checks/control.py) verifies that this upper bound multiplied by 1+1/2400 is strictly less than H(t₀). Hence a single preselected unbiased estimator beats the local unbiased variance bound of every single-cell strategy throughout this interval, for every N≥1. No comparison to biased minimax procedures is implied. A physically admissible model point has η=9/10, source visibility squared 24/25 and sea contrast 11/12, giving t=1/5 via HY2611D. The interval can be realized by varying visibility at fixed capture.

## BC2612D · NUMERICAL · Scale
At the stated point H/M−1=1483/301840 (about 0.491 percent). This is a relative Fisher increase. The relative variance reduction at the center is 1483/303323. The [receipt](experiments/control.txt) also records the zero and 1/8 checks.

## BC2612E · NO-GO · Extra erasure
If the encoded first monitor alone is independently erased with announced probability e after encoding (retain the second classical bit), the first value is (1−e)C. At the endpoint crossover the advantage vanishes exactly at e=1−D/C and reverses above it. At t₀ this threshold is 1483/152403, below one percent. This comparison charges only extra erasure in the coding path. Mislabelled syndromes and coherent gate errors require different calculations.

## BC2612F · NUMERICAL · Replay
Exact fractions verify the dispersion, crossover, erasure and uniform variance inequality. Priority, physical feasibility and unrestricted block optimality remain open.
