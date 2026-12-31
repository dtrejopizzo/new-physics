# Joint inversion from the four spectator cells
## Record check
[Design](DESIGN.md), [screen](bibliography/), [source and exchange](../phase-2172-exchange-symmetry/LAW.md), [physical switch](../phase-2173-random-routing/LAW.md), [cube mean](../phase-2165-additive-flags/LAW.md). Internal derivation, priority open.

## CI2174A · CONDITIONAL · Changed protocol
Keep XS2172A and the independent fair physical spectator switch. Record flags in detector order, without restoring source order for this statistic. Do not condition on the switch. Let each unknown fixed efficiency η_i be anywhere in [.95,1], p in [.47,.53], and q=.9702 the shared independent signal survival probability. Assume no false clicks, an ideal terminal, identical incident marginals s on the radius R=.15 ball, and common occupied rotation π+δ with |δ|≤.2. Use every adjacent pair for the conjugate tetrahedral coin, retaining the singlet outcome, total charge and flags. There are no exchange pilots or known input states. As before this prices at most 80000 electrons for N=40000 signals, 200000 terminal gates and 20000 spectator assignments. This changes the estimator and allocation. The previous risk gap does not automatically carry over.

## CI2174B · PROVED · Four frequencies
Let c_i=pη_i be the click probability of physical detector i. The two clicks are independent because the incoming occupations are iid and the switch is independent. Given a miss on detector i the vacancy probability is g_i=(1−p)/(1−c_i). A click implies occupation. Conditional on the physical detector flags, the original source order of a mixed occupation is equally likely either way, since the switch is independent of the occupations expressed in detector order. Thus the skew term of XS2172C averages to zero.

Write S_ij for singlet probability conditional on double survival and clicks i,j. Matched occupations give S=(1−tr T)/4, and mixed ones give S−D with D=k(1+cos δ)/2 by the rotated trace formula. Therefore

    S11=S,  S01=S−g₁D,  S10=S−g₂D,
    S00=S−(g₁+g₂−2g₁g₂)D.

In particular D≥.625×.99 and D≤.70. Independent loss and stable Bell labeling matter to all four equations.

## CI2174C · PROVED · Identifiability
Set A₁=S11−S01, A₂=S11−S10 and C=S11−S01−S10+S00. Then

    g₁=C/(2A₂),   g₂=C/(2A₁),   D=2A₁A₂/C,
    p=1−g_i(1−c_i),   η_i=c_i/p.

These determine both efficiencies even when δ and k are individually unknown. The duplicate p equations provide a population consistency check. In the absence of correlations the guarantee can fail: with maximally mixed independent inputs every controlled phase leaves the state unchanged. Parameters p=.5, η₁=η₂=.98 and p=.49, η₁=η₂=1 give identical flags and all the same terminal records. This rival is outside the promised singlet class.

## CI2174D · PROVED · Recover the state
Let V_ij be the conditional mean raw vector W on surviving pairs, with the actual conjugate directions used and zeros for singlet outcomes. For arbitrary pair correlations the linear mean of ES2167E gives V11=U s and V00=ḡ s+(1−ḡ)U s, with U the occupied rotation and ḡ=(g₁+g₂)/2. Hence s=[V00−(1−ḡ)V11]/ḡ. The same collision on both registers is essential. No estimate of its phase is needed.

## CI2174E · PROVED · Finite conditional ratios
Use empirical cell means, and all-pair click fractions clipped to [l×.95,u], l=.47,u=.53. Put g₀=l/(1−.95u)=940/993. Each g_i lies in [g₀,1]. Require each double-survivor cell count to be at least K=3300, otherwise return g₀ for both g estimates and zero state. With n=N/2, each cell probability is at least π=q²(.95l)². Failure probability is ≤β=4 exp(−(nπ−K)²/(2nπ)): exponential Markov for a binomial count of mean μ gives exp(−μ+K+K log(μ/K)) using 1+x≤exp x. The bound follows from 1−x+x log x≥(1−x)²/2 on [0,1] by differentiation and monotonicity in μ≥K.

Use the ratios in C clipped to [g₀,1], assigning g₀ if a denominator is nonpositive. Conditional on cell memberships the four singlet frequencies are independent, with variances ≤1/(4K). The empirical denominator factors A_i are each at least L=g₀(.625×.99)−.05 except with total probability ≤2 exp(−K×.05²), by applying the bounded-variable exponential estimate to differences of independent averages (sum of squared ranges ≤2/K). On the good event the numerator error in estimating g₁ before division by 2 times empirical A₂ is the linear contrast of frequency errors with coefficients (1−2g₁,−1,−1+2g₁,1) in order 11,01,10,00. Its unconditional conditional-on-counts second moment is ≤1/K. The same holds with labels switched. Hence each N-scaled mean squared error and that of their average is at most

    V=N/(4KL²)+N(1−g₀)²[β+2 exp(−K×.05²)].

The good-event indicator is dropped only after bounding the denominator.

## CI2174F · PROVED · Joint risk without sample splitting
Use raw p estimates 1−ĝ_i(1−ĉ_i) and average then clip for reporting p. For efficiency use ĉ_i divided by its own raw p estimate then clip to [.95,1]. Each raw p estimate is at least .95l. In units of √N times root mean squared error the click cost is at most 1/√2. Thus the p cost is at most (1−.95l)√V+1/√2. For efficiency, vary g first at fixed estimated click rate. The ratio difference has coefficient at most (1−.95l)/(.95l) since each ratio is ≤1. At fixed true g the derivative in c is (1−g)/[1−g(1−c)]²≤(1−g₀)/(.95l)². These two terms give the replay bound.

Plug empirical V00,V11 and ĝ̄ into D and project onto the ball. On the sufficient-count event the numerator of the error after multiplying by ĝ̄ is the V00 error minus (1−ĝ̄) times the V11 error plus (ḡ−ĝ̄)(s−V11). Each conditional mean vector has squared error at most 4(1−S_ij)/K by the report lengths. Since S11≥.7375 and S00≥.7375−1.4(1−g₀), the scaled state risk is at most

    [ (√(4N[1−.7375+1.4(1−g₀)]/K)
      +(1−g₀)√(4N[1−.7375]/K)+2R√V)/g₀ ]² + 4NR²β.

The root triangle inequality needs no independence between estimated weights and reports. Taking K proportional to N with the same fraction gives inverse sample size squared risk for all three targets since the tail terms decay exponentially.

## CI2174G · NUMERICAL · What is paid
[Code](checks/control.py), [output](experiments/control.txt). Exact fractions with upward roots and lower exponential series. At 40000 signals the state RMS is below .027527, occupancy RMS below .012554 and each detector efficiency RMS below .021144. The last bound beats the trivial constant midpoint worst RMS .025 but does not certify precision calibration at .00025. The state scaled upper bound 30.309 is far above the separable floor 5.78. These figures neither demonstrate nor rule out a risk advantage. The inversion sidesteps the need for a separate precision certificate by estimating a different functional.

## CI2174H · OPEN · Next
The observed click counts and all four conditional vector means have unused redundancy. Determine the information loss from joint efficiency inference and whether a joint estimator can regain the gap under this broader efficiency class. Unknown signal survival, detector drift, source validation and independent priority remain open.
