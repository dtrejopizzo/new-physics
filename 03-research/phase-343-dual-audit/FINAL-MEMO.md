# CLOSED · The cost of discarding the reply

## Record check

[342-1](../phase-342-sparse-leakage/FINAL-MEMO.md) reopens with a hard cap. [Search](bibliography/). Priority OPEN. Use the deterministic sparse design and timing of [SATG1–3](../phase-341-sparse-audit/FINAL-MEMO.md). The four allocations in the [check](checks/dual.py) were compared analytically after design, with the first selected by its thermal bound. No data or optimal tuning claim.

## DUA1 · PROVED · Two-sided evidence and its exact leakage curve

Inputs are a designated win, opposite win or loss. After the yes/no commitment, audit a uniformly random arm with probability Q on yes and R on no. Yes predicts the designated pair and no predicts its opposite. A mismatch means the retrieved sign differs from that prediction. Put A=.040, B=.001, Q=.125, R=.012 and L=1−3(A+B)/8. For (D,q)=(A,Q) or (B,R) respectively use factor

    L+D − (2D/q) [audited mismatch].

All factors are positive. For either reply, averaging the audit gives L+D for correct pair, L−D for opposite pair and L on a loss. Thus even a dishonest processor has conditional mean at most L+A h+B o where h,o are probabilities of designated and opposite wins. With the setting pair independent of the source and local tables both equal half the raw win rate by SATG1 conditional on the previous public history. The SCL1 bound or the trusted convex Gaussian bound gives mean at most one. Missing replies default to no. Stop without rejection for missing requested records or exceeding 3350 reads. Reject for final product at least 10⁹ after 50000 shots. Iterated conditional expectation on the uncapped extension and Markov give size at most 10⁻⁹. Dropping paths can only reduce rejection.

For the classical SLI1 model the exact minimum information to achieve mean at least L+g, 3(A+B)/8 ≤ g ≤ A, is

    sup over t≥0 of  t g − log[(3 exp(tA)+3 exp(tB)+2)/8].

Indeed compare the actual joint law to its product of marginals. Exponentially tilt that product by the reward A,B,0 for the three events. Nonnegative divergence to the tilt gives the bound because under independence each winning category has mass at most 3/8. For attainment use SLI1's eight tables. Each row and column has the same three masses (3,3,2)/8 so tilting preserves both marginals. The tilted mean increases continuously from the independent ceiling to A by positive variance, including the endpoint by conditioning on hits. Truthful replies attain the reward. This interpolates between hit-only and raw-win scoring as B varies from zero to A, with the upper endpoint interpreted by continuity. The size guarantee above assumes independence. A positive leakage budget requires recalibration.

## DUA2 · CONDITIONAL · Finite power

Use the [BIC2–6](../phase-336-binary-claim/FINAL-MEMO.md) thermal preparation, conditional honest errors r=.01 on designated wins and losses, δ=.0001 on opposite wins, setting-independent losses, isolated records and fresh audit coins. Let Y_j,N_j be reciprocal expectations for yes and no with j wrong signs, namely (1−jq/2)/(L+D)+(jq/2)/(L+D−2D/q). For M(a,b,e)=a+e max(0,b−a) the winning and losing reciprocal bounds are

    w=[M(Y₀,N₂,r)+M(N₀,Y₂,δ)]/2,
    l=M(N₁,Y₁,r).

The two equal averaged winning effects justify the half sum even on correlated inputs. The check verifies w<l. Consequently the BIC3 operator induction applies with m(y)=[w+l+(w−l)y]/2 and its checked diagonal inequality. With a=m(pos), b=m(0), p=.0325+17/9000, the uncapped miss is at most 10⁹[a(1+p((b/a)²−1))]^50000. SATG2 bounds conditional retrieval probability by d=R+(Q−R)10707667/25000000. The overflow contribution is at most exp(50000 d u−3350(u−u²/2)) for u=.12 by conditional iteration of the generating function. The [receipt](experiments/dual.txt) uses 1−v≤exp(−v) and 120 positive Taylor terms for the inverse exponential bound. It gives expected reads below 3020 and total miss below 0.000011750. This is weaker than the yes-only SATG3 certificate. Both branches now have positive audit probability and affect the statistic.

For independent isotropic trials at raw win probability .81 with those honest error bounds, replace the moment base by .81w+.19l. Demand is still bounded by d. Miss is below .003103490. This benchmark is physically available by mixing joint-single Bell and maximally mixed states since .81 lies between .5 and (1+1/√2)/2. It is distinct from the thermal prediction.

## DUA3 · PROVED · Finite separation from the mismatch-only experiment

Consider a reduced experiment choosing audits independently of current records and reply, with a fresh fair arm. Retain only the mismatch bit per read, discarding arm identity, reply and raw sign. Allow the next sampling decision to depend on previous retained bits, settings and independent randomness. Compare the independent isotropic .81 alternative and .75 local null (the SLI1 uniform axis mixture), each with a truthful processor. At every setting the mismatch probability is half the loss probability since a loss differs from either prediction on one arm. Thus 3350 independent Bernoulli bits of parameter 19/200 versus 1/8 suffice to simulate even adaptive stopping, by consuming the next bit only on retrieval. Settings have the same independent law.

The likelihood ratio strictly decreases with total mismatches. Moving null rejection mass from a lower ratio to a higher one increases power. Hence the best size 10⁻⁹ test rejects on counts below 309 and randomizes at 309 to exhaust size. Exact binomial sums in the check bound power below .284942. DUA2 achieves power above .996896510 on the same alternative with the processor bit and asymmetric sampling. This comparison charges the same trusted reads but the richer experiment uses up to 50000 untrusted reply bits. It does not rule out other compressed records, establish a gain over yes-only testing or prove full leakage robustness for a capped run.

## OPEN

Determine whether weighting the opposite outcome improves finite power at matched positive leakage over optimized yes-only testing. Separate a protocol comparison from a converse over all processors.
