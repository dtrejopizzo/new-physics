# Whole-port random monitoring
## Record check
[Design](DESIGN.md), [screen](bibliography/), [quantum spill](../phase-2946-quantum-spill/LAW.md), [ISO2](../phase-298-isolation-monitor/FINAL-MEMO.md). Reopen 2946-7 by diverting whole shots without dephasing. Constants chosen analytically before data. The initial r=.8 failed the linear domination check (.442 < .483667). Revised to .85.

## DS2947A · CONDITIONAL · Interface
Inherit QS2946A, JL2945 timing and LF2944 gates, dropping the energy promise. Each trial after emission independently divert the entire auxiliary register E with probability r=.85, replacing it with fresh vacuum for the reader. Otherwise forward E intact. Reader may learn the branch after emission. The diverted click effect satisfies η(I−|0><0|)≤F≤I with η=.85 uniformly. No bypass or cross-talk. Hide the alarm C until the classical response after axis disclosure is locked. C=0 on forwarding. Only classical reader memory survives the deadline. Assume the same common causal extensions for the CL2927 supply comparison, TV ≤ ε=8·72500 exp(−25)+10⁻⁸. Validation allows entanglement with E given the prescribed signal marginal and fresh secret antipodes through a common channel. All bounds below first use the comparison supply.

## DS2947B · PROVED · Alarm compensation
At each history let p be mean nonvacuum weight over current private labels. For answer Y in {−1,0,1} before sign ξ disclosure (omissions zero), put Z=ξY−c|Y|, c=.8. With QS2946B notation θ=.04, ρ=512⁻²+1/1024+(π/128)²+.001, scale u=(a'+d')/2, the forwarded mean is ≤bf+kp with bf=a'²/(2u)+uρ and k=1/θ+1−c+d'. On diversion ignoring the hidden monitor outcome leaves the signal marginal unchanged, giving b0=(1−c)²/2+ρ by SC2943D. Set b=r b0+(1−r)bf. Since E[C|past]≥rηp and h rη≥(1−r)tk for h=.65,t=.09, the factor

    (1+tZ−hC)/(1+tb)

has conditional expectation ≤1. Its numerator is ≥m−h>0 with m=1−t(1+c). Iteration and Markov at product 100 over 30500 validation trials give size ≤.01+ε after transfer. No estimate of individual p is needed.

## DS2947C · PROVED · Honest power
Assume conditional alarm probability per attempt ≤q=.00001 including dark events and true clicks for honest storage ignoring E. The reciprocal numerator is ≤1/(1+tZ)+Ch/[m(m−h)] pointwise. With JL2945F good pilot contrast v=.948 and success ≥s=.225, set H=(1+v)/(2(1+t(1−c)))+(1−v)/(2m). H<1. The conditional reciprocal factor mean is ≤1−G=(1+tb)(1−s+sH+qh/[m(m−h)]). Iteration on good pilot histories bounds miss by pilot failure plus 100 exp(−30500G)+ε. This allows alarm and answer dependence.

## DS2947D · PROVED · Information with priced alarms
For estimation impose QS2946D conditional product E depending on labels and public history only, independent of survival, with no direct parameter encoding. Labels are eventually public, so the diverted alarm adds zero conditional Fisher information given labels. Use the stationary hard input s=.225, zero common phase, disk radius R=.12. Other trials are parameter independent conditional on history. Write A for prior expected total clicks over N=72500 shots. Then the sum of expected target p is ≤A/(rη). Conditional score increments have zero mean. Summing QS2946D on forwarding and its vacuum baseline on diversion, then applying Cauchy–Schwarz across histories and n=32000 targets bounds Fisher trace plus prior by D+K√A where

    B=1/(1−R), D=ns/(2(1−R²))+24/R²,
    K=s(1−r)(4B+2B²)√(n/(rη)).

Use [LA2941C–D](../phase-2941-late-axis/LAW.md) disk prior density 3(1−|z|²/R²)²/(πR²). Charge λ=.00001 squared-error units per alarm across all tasks. The Bayes lower bound for immediate readers is

    4/(D+K√A)+λA ≥ 4/D−4K²/(λD⁴)

by the tangent at zero in √A and completing the square. This lower bounds worst-case priced risk. Project estimates onto the disk, so transfer costs ≤(4R²+λN)ε. Honest stored risk uses LA2941D plus λN(q+ε) above its already transferred squared error. No unpriced MSE separation follows here.

## DS2947E · PROVED · Resources
10000 references plus targets and validation give N. Beyond 290000 port bits and late announcements, expected monitor readings are rN=61625, at most N. Switching must fit the original deadline.

## DS2947F · NUMERICAL · Bounds
[Rational replay](checks/control.py), [output](experiments/control.txt). Positive exponential series truncated below at degree 109 and π bounded above by 22/7 give size <.010009, miss <.006082, immediate priced risk >.000744 and stored <.000665.

## DS2947G · NO-GO · Blind subspace
With two orthogonal invisible nonvacuum states and silent vacuum, encode ξ in those states. Forwarding yields 1−c by perfect discrimination, diversion can abstain. This gives mean .03>b with no alarms, defeating factor domination. Finite probes confined to an orthogonal sector cannot distinguish this extension from full coverage. Hardware coverage and priority remain open.
