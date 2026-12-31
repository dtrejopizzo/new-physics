# CLOSED · A robust lower bound at an extreme scale cost

## Record check

[Reflected sea](../phase-209-reflection-memory/FINAL-MEMO.md), [gap limitation](../phase-210-approximate-reference/FINAL-MEMO.md), [sources](bibliography/), [arithmetic](checks/). Route 210-1 reopens with gaps decreasing towards the cut. Priority OPEN.

## LAP1 · PROVED · Strong matched count correlations

Use n single-mode windows on either side of time zero. Fix β as in APR2 and set R≤β/100 (arbitrary R at zero temperature). With L=64, take contiguous intervals of positive distances [a,a exp(L)] with a=R exp(−jL), j=1,...,n, and their reflections. Use the real normalized waveform

    f_a(x) = x^(−1/2) h(log(x/a)),     h(t)=√(2/L) sin(πt/L) on [0,L],

zero elsewhere. Normalization follows by substitution. Each has half occupation by spectral symmetry. Allow independent half-occupied quasifree receivers at equal intensity transmission η=0.99, otherwise perfect number counting. For any finite n the rows are H¹ with compact supports and realizable in the ideal one-port model [CACT1](../phase-085-capture-action/FINAL-MEMO.md) using successively fresh levels.

At zero temperature the matched cross amplitude before loss is the quadratic form on h with convolution kernel k(t)=1/(4π cosh(t/2)) by RFM1 and substitution. The integral of k is 1/2 by substituting exp(t/2). Its second moment is at most 16/π by bounding k by exp(−|t|/2)/(2π). Since h has weak derivative norm π/L, its translated overlap is at least 1−t²π²/(2L²) by integrating the derivative and using the squared norm of the translation difference. The amplitude is therefore at least 1/2−8π/L². The thermal kernel multiplies the original positive integrand by z/sinh z, z=π(x+y)/β≤2π/100. This is at least 1−z²/6 by the series bound (2j+1)!≥6^j. The waveform is nonnegative. After transmission the matched modulus is at least

    b=η(1−(2π/100)²/6)(1/2−8π/L²)>0.488.

Write X for the early occupation word and Y for the reflected late vacancy word. Each mismatch probability is at most δ=1/2−2b² by Wick. No independence of mismatches is assumed.

## LAP2 · PROVED · From prediction to memory

For the early covariance A the full observed covariance K obeys K²≤K. Thus each row of A has squared norm at most 1/2−b², since the matched late entry alone contributes at least b². Early word probabilities are determinants of A with vacant rows replaced by the corresponding rows of I−A, by vacancy expansion. These replacements preserve row norms because the diagonal is 1/2. Hadamard gives max_x P(X=x)≤z₀^n for z₀=0.512 by the [check](checks/scale.py).

Let Q approximate the joint law in total variation ε, and suppose all memory crossing the cut has quantum dimension d, including classical labels as orthogonal states. Then Q(x,y)=q_x tr(ρ_x E_y) for states and a late POVM. Put V=Σ_{i=0}^r binomial(n,i) and G={distance(X,Y)≤r}. The true probability P(G)≥1−nδ/(r+1) by Markov. In Q(G), replacing q_x by P(X=x) costs at most ε since the conditional success functions lie in [0,1]. The remaining sum is at most z₀^n V d by ρ_x≤I, counting at most V candidate x per y and Σ E_y=I. Therefore

    d ≥ [1−nδ/(r+1)−2ε] / (V z₀^n).

For r=floor(n/10) and ε≤0.1 the numerator stays above 0.56. Also V≤(10/9)^n 9^(n/10) by weighting each term with (1/9)^i, so the denominator decays exponentially (raise the base to the tenth power). At n=100 the [receipt](experiments/scale.txt) gives d>2^51, hence at least 52 qubits or 52 classical bits of persistent storage for those respective models. This is a population-distance statement, not a finite-sample dimension estimator. Free shared random secrets or a retained early record outside d are excluded.

## LAP3 · PROVED · Cost of this construction

Adjacent windows on either side touch, but the central gap is 2R exp(−64n). The innermost width w is R exp(−64(n−1))(1−exp(−64)). The root-mean-square angular frequency is at least 1/w since each waveform starts at zero and integrating its derivative gives ||f||₂≤w||f'||₂. Exact intensity 0.99 on that window also costs peak rate at least log(100)/w by CACT1 for a single initially isolated level. Thus the lower bound consumes exponentially increasing bandwidth at fixed R. It gives no feasible 100-window detector at laboratory scales. Next test whether this cost is forced for all waveforms under a common finite resolution bound.
