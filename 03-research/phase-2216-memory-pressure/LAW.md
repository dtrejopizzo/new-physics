# Selected answers in a quantum environment with memory
## Record check
[Design](DESIGN.md), [screen](bibliography/), [independent decision dual](../phase-2215-coherent-selection/LAW.md), [quota rule](../phase-2214-loss-access/LAW.md). Internal derivations. The thermodynamic and testing literature remains a priority risk.

## MP2216A · CONDITIONAL · Operational model
Let Ω_n be consecutive restrictions of a stationary chain of finite classical labels X (alphabet size d) and finite quantum probes E. The state is block diagonal in X. A reader measures E on all n sites, selects coordinates and guesses their labels. The reward is zero on any error. Let P_n(k) maximize the probability of all correct for exactly k answers. Let W_n(s) maximize expected reward exp(sj) on all-correct outcomes of any length j, including reward one on abstaining everywhere. Optimize over all joint POVMs, with classical decisions absorbed into their effects. Assume, in positive operator order on the joint label and probe state, for all lengths m,n,

    a Ω_m ⊗ Ω_n ≤ Ω_(m+n) ≤ b Ω_m ⊗ Ω_n,    0<a≤1≤b<∞.

Order of registers is identified by the canonical permutation. This is stronger than decaying two-point correlations. The reader never receives the classical label registers. No access beyond the measured segment is assumed.

## MP2216B · PROVED · Pressure with a finite block certificate
For an outcome specifying a subset and guesses, the reward operator on E is exp(sj) times the sum of the subnormalized probe states over consistent full strings. For independent blocks these operators tensor exactly, since every global answer decomposes into block answers. The one-block dual of CS2215B applies to this finite action set: minimize tr Y over common positive upper bounds of the reward operators. Product POVMs give the lower product bound and tensoring dual optimizers gives its converse. Since each payoff is a positive linear functional before optimization, A yields

    a W_m W_n ≤ W_(m+n) ≤ b W_m W_n.

With f_m(s)=log W_m(s)/m, the limit ψ(s) exists and

    f_m + log(a)/m ≤ ψ ≤ f_m + log(b)/m.

Indeed iteration on equal blocks and a remainder gives these bounds on liminf and limsup for each m, and their gap tends to zero. They are uniform in s. Each f_m is convex as a supremum of log sums of exponentials divided by m. It is zero for s≤0, and between max(0,s−log d) and max(0,s), by abstention and uniform guessing.

## MP2216C · PROVED · Fixed-fraction law without differentiability
For any integers k_n/n→θ in (0,1),

    lim log P_n(k_n)/n = inf_s [ψ(s)−θs] =: I(θ).

Thus I is a nonpositive log success rate. The upper bound follows by rewarding exactly k_n answers at arbitrary s. For the reverse fix a block size m and θ<β<1. Minimize f_m(s)−βs. A finite minimizer exists by B and can be chosen nonnegative. Choose an optimal block POVM there whose tilted count has mean mβ. To justify this, let p_j be the probability of j answers all correct. The achievable vectors are compact convex. The left and right derivatives of log W_m are the minimum and maximum of Σ j p_j exp(sj)/W_m on the optimizing face, by comparing active curves and taking converging subsequences of nearby optimizers. At the minimum these means bracket mβ. Mixing two optimizers attains it.

Use this POVM on l=floor(n/m) independent blocks. Under the probability distribution p_j exp(sj)/W_m the sum J of l counts lies in lm[β−δ,β+δ] with probability tending to one by the variance bound lm² and Chebyshev, for fixed 0<δ<β−θ. On this event there are eventually enough answers. Keep any k_n of them, filling arbitrarily if short on other outcomes. Undoing the tilt, the all-correct contribution is at least

    W_m(s)^l exp(−slm(β+δ)) (1−o(1)).

This event uses correctness to lower-bound the probability, never to decide which outcomes to keep. Ignore the remainder. Lower factorization transfers the bound with penalty a^(l−1) to the actual correlated chain. Let δ decrease to zero, then β decrease to θ. The block infimum is continuous in the interior since it is finite concave there. Hence the liminf is at least inf_s(f_m−θs)+log(a)/m for every m. By B this and the corresponding upper bound differ by log(b/a)/m. Sending m to infinity proves the assertion. In particular increasingly large block measurements approximate the collective exponent. Neither single-site attainability nor a fixed finite block optimum follows.

## MP2216D · PROVED · A locally blind nearest-neighbor chain
Take iid uniform X_i in Z/4. At each site store two qubits L_i,R_i. Conditional on labels, put on each link R_i,L_(i+1) the state

    σ_j = b₀ I₄ + (q−b₀)|B_j><B_j|,   j=X_(i+1)−X_i mod 4,
    b₀=(1−q)/3,    1/4<q<1,

where the four B_j are the Bell basis, ordered Φ+, Φ−, Ψ+, Ψ−. Use independent links given labels and maximally mixed outside halves. Each half is maximally mixed for every j, proving consistency and stationarity by tracing boundary sites. Every individual probe is I₄/4 independently of its own label. Even the entire unconditional probe state is maximally mixed because the differences are iid uniform. Separated regions with an intervening site have product marginal states, including their label registers, by the same partial trace and label independence. Across one cut only one link replaces I₄/4, giving A with a=4b₀ and b=4q. At q>.5 a conditional link is entangled: a normalized product vector has squared overlap at most half with a maximally entangled vector by Cauchy, and mixtures preserve that bound.

## MP2216E · PROVED · Exact finite comparison
All conditional probe states in D commute. Measuring links in the Bell basis is sufficient since every POVM reduces to its diagonal on these states. Outcomes give independent noisy differences correct with probability q and with each other difference equally likely. Given outcomes, subtract their cumulative sum from the unknown labels. The residual string is a uniform initial label followed by a random walk with step zero of probability q and other steps of probability b₀. This follows by changing variables to initial label and differences under the uniform prior. The transition matrix is J/4 + (q−b₀)(I−J/4), J the all-ones matrix. At gap g≥1 its largest entry is (1+3(q−b₀)^g)/4≤q. Hence for k≥1 the best subset and string have probability

    P_n(k)=q^(k−1)/4,

attained by consecutive positions and a constant residual guess. This holds for each outcome, so adaptive selection cannot raise it. W_n(s)=max(1, exp(sn)q^(n−1)/4) and ψ=max(0,s+log q), with a corner. Thus I(θ)=θ log q. The independent I₄/4 probe chain instead gives P_n(k)=4^(−k) with exactly the same single-site classical-quantum law. The chain does not reveal an absolute label: P_n(1)=1/4.

## MP2216F · PROVED · Noncommuting deformation
Replace B_0 in σ_0 only by √.99 Φ+ + i√.01 Φ−. Equal moduli of the two computational amplitudes preserve both half marginals. The new rank-one projector and the Φ− projector have squared overlap .01 and do not commute (a rank-one invariant line must coincide or be orthogonal). The cut bounds and one-site blindness remain exact. We no longer assert an unconditional product probe state or Bell optimality. Bell reading gives conditional correct difference probability at least p=.99q+.01b₀ per link. Guessing one anchor uniformly and propagating through k−1 consecutive links gives success at least p^(k−1)/4. This already separates the rate from the independent blind chain at q=.99. The exact general variational formula C still applies.

## MP2216G · NO-GO · The earlier quota guarantee cannot use marginal calibration alone
In the 2215 n=66 per-group design, take every block pointer live and every control lost in both windows. This is allowed for the size test, not the honest power point. Form the environment chain in chronological order of lost shifted labels, with fixed within-window lane order. Independent private shifts make these labels iid. The reader sees the vacancies, hence identifies the controls. On each pair ignore external links, guess one random anchor and recover 132 consecutive shifted control labels using 131 internal link readings. Submit those labels as controls, reverse every early live sign and report late live signs honestly. Complete recovery guarantees passing either random quota; it is sufficient, not necessary. At a fixed ideal null a retained pair then triggers. Disjoint pair events use independent labels, internal links and independent anchor guesses. At q=.99 and p=7351/7500 the false trigger probability over just three pairs is at least

    1−(1−.95 p^131 /4)^3 > .05054.

This exceeds .05 even after the earlier capture variation allowance. No activation on other pairs is needed. This refutes extending the independent-probe guarantee based on one-site blindness or finite correlation range alone. It does not contradict the product hypothesis in 2215 or show a violation of quantum mechanics.

## MP2216H · NUMERICAL · Checks and scope
[Replay](checks/control.py), [output](experiments/control.txt). Integer enumeration verifies every subset maximum for zero observed differences through length seven, covering all outcomes by E's translation. Exact fractions check the cut and rotation constants and the three-pair bound. For length 66 the commuting all-correct probability exceeds the independent one by a factor above 7×10^38, a ratio of small probabilities, not an experimental signal advantage. The construction is a probe model, not a microscopic electronic reservoir. Each qubit could be represented in two modes at fixed charge, but link preparation, timing and accessible environment are unpriced. A continuum realization and a robust positive quota rule remain open.
