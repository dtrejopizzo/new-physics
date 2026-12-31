# CLOSED · Sharp early charge inference at optimal phase precision

## Record check

[Design](DESIGN.md), [screen](bibliography/), [ME1270D](../phase-1270-meter-escape/FINAL-MEMO.md), [PT1261](../phase-1261-prefix-translation/FINAL-MEMO.md), [FC1267](../phase-1267-fractional-cut-recovery/FINAL-MEMO.md). The point of this phase is the boundary at ideal phase efficiency. No full tradeoff at excess phase risk is presumed.

## Experiment and statement

Take n equatorial survivors, sine reference d/√n→D in (0,∞), and invariant acquisition as in PT1261. Require uniform-prior chord risk within o(1/n) of the unrestricted optimum. Worst-case leading efficiency implies this condition. Permit unrestricted quantum memory, including collective operations within each stage. By a fixed deadline floor(αn), 0<α<1, issue one irreversible classical estimate at a stopping time i based on the observed record. Price the estimate of the **unspent total** l+k_i, initial reference weight plus incoming prefix signal weight, in relative rail units. The normalized target and report are

    Z_n=(l+k_i−i/2)/√n,    H_n=(estimate−i/2)/√n.

Use a calibration experiment drawing reference basis l with sine probabilities r_l² and an independent symmetric signal layer J with fair binomial probabilities. For a stopped branch, couple its record to prefix weight k_i by the symmetric Schmidt expansion at that branch. This is a positive joint law since suffix weights are orthogonal. Equivalently on calibration runs draw l and a length-i symmetric layer from the binomial prefix law for each branch when computing its probability. The branch probabilities so calculated sum to one by causality. Operationally the total can be checked by charge accounting on separate calibration runs with all output charges retained. An invariant stopped effect commutes with the prefix total, and averaging the unknown signal phase removes different k_i terms, after which invariance removes different l terms. Thus the total and stopped report have the same statistics as the compatible prefix-total test under phase averaging. We do not insert this sharp test into phase-estimation runs or assert that different stopped totals have simultaneous values.

Let Q have density π(q)=(2/D) sin²(πq/D) on [0,D], and let G be an independent standard normal. Define

    S_α=αQ+√α G/2,   g_t(s)=∫ q π(q) exp(4sq−2tq²)dq / ∫ π(q) exp(4sq−2tq²)dq.

Then the sharp infimum of asymptotic normalized mean squared error is

    V_α=(1−α)² E[(Q−g_α(S_α))²].

Every admissible sequence has liminf E[(Z_n−H_n)²]≥V_α. A two-stage invariant receiver attains the limit with worst-case leading phase efficiency. V_α is strictly positive at every interior deadline since every finite posterior tilt has full interior support. In raw units this is a leading mean squared error of n V_α. No numerical value is universal in D or α.

## SC1271A · PROVED · Posterior identity at adaptive stopping

Pass to any finite-risk liminf subsequence. Write Q_n=l/√n, T_n=Q_n+(J−n/2)/√n, τ_n=i/n, and R_n=(τ_n,H_n). Conditional on Q_n,Z_n,R_n, the residual T_n−Z_n is centered fair binomial of length n−i divided by √n. Indeed at fixed l,J the stopped weight-k term has factor C(i,k)C(n−i,J−k)/C(n,J) times the branch likelihood on that prefix. The prior cancels the denominator and leaves the suffix independent. This argument requires only that the reported data be available when the branch stops.

Tightness of T_n and the residual implies tightness of Z_n, hence of H_n by the bounded risk. Pass to a joint limit denoted without subscripts. Then T given Q,Z,R is Gaussian with mean Z and variance c/4 where c=1−τ≥1−α. This follows by the uniform conditional characteristic function limit cos(u/(2√n))^(n−i)→exp(−cu²/8). Also Q and R are conditionally independent given T by the first part of PT1261A applied at the deterministic deadline. To transfer its auxiliary uniform label law, reweight by d r_l², converging uniformly on the scaled lattice to 2 sin²(πq/D). Formally take a further weak limit of (Q_n,T_n,R_n) with H_n compactified by arctan under the uniform label prior, then reweight. Any mass at infinity disappears under the finite-risk law. Reweighting by Q alone preserves the conditional independence. Thus the posterior of Q given T=t,R is proportional to π(q) exp(4tq−2q²).

Fix almost any record R and let ν be the conditional law of (Q,Z). Set S=Z−cQ. We claim

    Law(Q | S=s,R) ∝ π(q) exp(4sq−2τq²) dq.

Here stopping selection may change the distribution of S arbitrarily subject to the channel constraints. To prove the claim, the Gaussian conditional density of T shows that integrating exp(−2z²/c+4tz/c) against ν(dq,dz) gives, as a measure in q, a scalar depending on t,R times π(q) exp(4tq−2q²)dq. This holds for Lebesgue-almost all t since the Gaussian mixture is strictly positive. Multiply by exp(−4tq) and push the weighted measure exp(−2z²/c)ν to (q,s). Its Laplace transform in s at 4t/c now factors as that scalar times π(q) exp(−2q²)dq. Testing a countable determining family in q and normalizing by the constant test shows this weighted measure is a product. Indeed bounded q and Gaussian damping make the transforms entire, so equality almost everywhere implies equality on the imaginary axis and uniqueness of Fourier transforms applies. Undo the weight using z=s+cq to obtain the claim. In particular the random time is accounted for in the posterior exponent.

## SC1271B · PROVED · A deadline bound with an equality test

Give the estimator S as extra information. The posterior variance of Z given S,R is c² times that of Q. To compare different stopping rules, adjoin independent standard normals and put

    Y=S+(α−τ)Q+√(α−τ) G'/2.

Conditional on Q,S,R, adding another independent normal of variance (1−α)/4 to Y has exactly the law of T−(1−α)Q. Since T given Q is N(Q,1/4), cancellation of the nonvanishing characteristic function shows Y given Q is N(αQ,α/4). By SC1271A and multiplication by the extra Gaussian likelihood, Q given S,R,Y has posterior mean g_α(Y), including τ=α by degeneracy. Thus the following identity holds in every such limit, with V(S,R)=Var(Q | S,R):

    E[(Z−H)²] = V_α
      + E[(H−S−c g_τ(S))²]
      + E[(c²−(1−α)²) V(S,R)]
      + (1−α)² E[(g_α(Y)−g_τ(S))²].

This is conditional variance decomposition twice. Lower semicontinuity transfers its lower bound to the original liminf without assuming uniform integrability. Since V(S,R)>0 almost surely, attaining the deadline optimum requires τ_n→α in probability and asymptotic agreement in probability with the displayed posterior estimator (use tightness and continuity along every converging subsequence). Adaptive early stopping cannot improve this loss. The identity concerns the ideal phase boundary only.

## SC1271C · PROVED · Attainment and the information retained

At m=floor(αn) use FC1267 with its continuous randomized phase grid and record the integer shift s. Its compact packet gives

    |(s−m/2)/√n − [Z_n−(1−m/n)Q_n]| ≤ ceil(√n/log n)/√n.

Write U_n=(s−m/2)/√n and issue H_n=U_n+(1−m/n)g_{m/n}(U_n). This is classical postprocessing of the existing record. The bracketed quantity converges jointly with Q_n to S_α,Q by the independent binomial CLT. The normalized estimation error is uniformly bounded since g takes values in [0,D], Q_n remains bounded and the packet discrepancy tends to zero. Hence its mean square tends to V_α. FC1267B supplies the phase guarantee without changing the terminal measurement. Rounding the raw estimate to an integer changes the normalized error by at most 1/(2√n).

At a deterministic deadline PT1261A also implies that every tight finite-dimensional limiting classical report is a randomized function of S_α in the calibration experiment, conditional on the pair (Q,Z). FC1267 observes this statistic with vanishing normalized error. Thus the scalar Gaussian observation characterizes recoverable information for bounded continuous decision tests at this scale. It says nothing about microscopic lattice labels or access to the remaining quantum memory.

## OPEN

Test the quantitative tradeoff when the phase coefficient is allowed to exceed the collective optimum. The construction prices a single deadline with unrestricted processing on either side. It does not settle constant memory at every arrival, physical detector bandwidth or a universal uncertainty principle. [Exact checks](checks/stopped.py) cover finite conditional weights and Gaussian exponent algebra only. Priority pending.
