# CLOSED · A fixed finite decoder
## Record check
[Coverage](bibliography/). DERIVED. Keep [BC1407](../phase-1407-blind-clock/FINAL-MEMO.md) throughout −0.91≤r≤−0.89 with stationary consecutive triples, independent erasures and independent device noise. Use disk radius f≤0.1. Divide the averages of the 50 signed reports (erasures zero) by 3.5 and 345 respectively. These round scales are design choices. No pilots. Unknown correlation only, other model and tolerance bounds supplied.

## FR1408A · PROVED · Dependence and bias
Use L≤R_actual≤R and V_actual≤V from the whole box of BC1407, G=1+2H. Given the original string the local X spectral mean is x d_i before random signs, second moment w_i independent of signal. The Y mean is analogously y d_i before orientation. Vacuum gives d_i=1, background b,c give (m+3l)/4 and 3(m−l)/4 respectively by RS1401A with nominal vector (√3 l,m), all others zero. Thus d_i,w_i lie in [0,1] and average to R_actual,V_actual. Their sums have variances ≤bGR,bGV respectively. Indeed for functions of disjoint segments with endpoint distance j the covariance is bounded by |r|^j times the product of standard deviations. Condition both functions onto the facing endpoints by the Markov property. Centered endpoint functions are multiples of the balanced spin and its correlation is r^j. Sum j=3h−2 for triple lag h. For entire blocks the analogous row sum including diagonal is ≤3 since 0.91/(1−0.91^6000)<1.

Let t=afbR. Conditional on the string, the ideal signed clock mean is A E sin(aS), with A≥U the true first attenuation and S the sum of independent local spectral variables in canonical orientation. This uses the TP1406 harmonics and reflection of X under x reversal. Its distance in string L² from A sin(abx R_actual) is at most

    dx = af√(bGR) + a²√((bV)²+bGV)/2 + 4e

including device perturbation. Apply the Lipschitz bound to the conditional mean phase and the second derivative bound to fluctuations around it. For unconditional bias use Taylor directly around the unconditional mean phase, giving residual ≤a²b(V+f²GR)/2+4e. The deterministic target after survival has slope relative to x between sUabL(1−t²/6) and abR.

For Y at fixed kick the signed conditional mean consists of v y times the sum of d_i cos(κ_i a generator) plus a random-sign alternating drift. This follows by rotating Y about X in each active plane. The population difference is signal independent and the drift averages to zero over the y sign. After averaging kicks the cosine weights are fixed by sector and between 1−Ma²/2 and one. Hence the conditional mean distance from its string average in L² is ≤dy=vf√(bGR) by the same endpoint argument. After survival the slope lies between svbL(1−Ma²/2) and vbR.

## FR1408B · PROVED · Risk accounting
Condition on strings only. Before erasure the mean conditional variance for X is at most

    vx=(1−W)/2+a²bV+(1−U²)[a²bV+t²+(af)²bGR]+10e.

Indeed the ideal second moment is (1−B)/2+B E sin²(aS) with B≥W. Subtract the squared mean and use conditional sine variance ≤a² Var(S|string) by independent duplication. The remaining squared sine mean is bounded by the second phase moment. TV perturbation costs 2e in second moment and 8e in squared mean.

For Y the corresponding bound is

    vy=bV+2k²HMa²bV+(vf)²[(bR)²+bGR] a⁴(D−1)²M/4.

At fixed kick and signs conditional slot variances sum to at most the sum of w_i minus the sum of squared individual drifts after sign averaging. Thus only off-diagonal drift products remain on adding the variance of the summed drift. At fixed generator g the mean drift before alternating is stationary so its off-diagonal mean-product sum is nonpositive. Its second moment is ≤k²a²g²V by VP1405B (vacuum drift zero). Apply the endpoint bound to centered drifts. Signal and drift cross terms vanish by sign averaging. Bound signal kick variance by squared deviation from zero kick using 1−cos u≤u²/2 and E g⁴≤(D−1)²M.

With delta=dx or dy and cap=t or vfbR, independent erasure adds ≤(1−s)(cap+delta)² to mean conditional variance. Independent blocks given strings and the block row sum now bound variance of the average by (noise+3 delta²+(1−s)(cap+delta)²)/50. Divide by scale squared and add squared bias using the worst slope endpoint and residual.

## FR1408C · CONDITIONAL · Comparison
Grant the pair-first arm 101000 slots at equal elapsed time. Along either diameter even the string oracle has Fisher ≤101000 Q/(1−f²) by RS1401A, since retained qubits commute on that axis and each has Bernoulli Fisher 1/(1−parameter²). Use prior density cos²(π parameter/(2f))/f on the diameter. Its score second moment is π²/f²<10/f². Integration by parts against the joint density gives expectation one for estimation error times joint score (zero boundary density), so reciprocal summed information lower bounds worst coordinate risk by Cauchy. This holds also for biased decoders.

[Grid](experiments/local.txt) uses [rational arithmetic](checks/local.py) with upper square roots. At f=0.05 the two upper risks are 0.000159160 and 0.000080612 against a lower bound 0.000056593. Neither separates. These are guarantees on a fixed decoder, not measured errors. Next replace the loose sine Taylor and variance estimates by finite transfer products and test whether calibrated minimax separation survives. All gates OPEN.
