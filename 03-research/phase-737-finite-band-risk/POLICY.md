# Completeness of the reduced record and strict loss at an optimal policy

## Record check

[737-24](RECORD.md) leaves open whether the correction disappears after eliminating unnecessary order information or optimizing the feedback policy. The example there assigned different actions to 01 and 10. Here these prefixes are treated identically. [Search limits](bibliography/README.md), [interval check](checks/tree.py), [receipt](experiments/tree.txt). Policy, prior, detuning and margins were selected after exploratory rank and decision searches. No priority claim. An initial row allowance of 4·10⁻⁷ gave an inconclusive negative lower margin after a mixed prefix. The refined analytic allowance below resolves it without changing the policy or prior.

## FBR34 · PROVED · Reduction for every finite horizon

Fix the initial detuning. Count each pulse's successes and failures separately. For any randomized policy, the joint mass of a particular history h after integrating independent policy randomness is

    w(h) ∏_j p_j(θ)^success_j (1−p_j(θ))^failure_j,

where w(h) does not depend on θ. This follows by integrating the indicator that the policy seed chooses precisely the actions in h along its observed path. Conditional on the counts, the distribution of histories is therefore parameter independent. The same argument includes the next action or terminal decision in w. Use those conditional distributions as transition rules from the counts. Induction on time preserves every count marginal and the joint terminal law of counts and estimate for every θ. Zero-mass count states can be filled arbitrarily.

Hence one can work with count-based randomized policies, conditional on the initial frequency, without changing the risk function. For a specified prior there is a deterministic count-based Bayes optimum at a fixed frequency by finite backward induction with posterior mean terminal actions. This does not make the terminal counts sufficient for a different policy unless the appropriate history weights are used.

## FBR35 · PROVED · Policy criterion for all-prior equality

For any fixed finite polynomial record as in FBR30 first pool outcomes with proportional likelihood polynomials. The discarded conditional law is input independent. Pooling preserves the optimal risk, feasible mean space and all local derivative bounds: normalized derivatives are constant within each class and Gram contributions add. Let l₁,…,l_k be the resulting positive likelihoods on the open physical domain. For the nonconstant disk target, the following are equivalent:

1. The local formula with all derivatives and the correct feasible mean space equals the attainable Bayes risk for every smooth full-support prior.
2. The polynomials l_i are linearly independent.
3. The reduced statistic is complete, meaning every real statistic with identically zero expectation vanishes.

The last two are the same linear condition, and independence implies equality by FBR30. For necessity suppose Σ c_i l_i=0 with c nonzero. Choose interior inputs x,y with z(x)≠z(y) and pairwise distinct ratios r_i=l_i(y)/l_i(x). For any fixed x, each forbidden ratio equality cuts out the zero set of a nonzero polynomial in y by nonproportionality. The fixed-target fibre also has empty interior.

For prior odds t>0 of y against x, the posterior estimate on i is z(x)+(z(y)−z(x)) t r_i/(1+t r_i). Its inner product at x with the null statistic, weighted by the likelihoods, is

    (z(y)−z(x)) Σ c_i l_i(x) t r_i/(1+t r_i).

The rational function cannot vanish identically: the distinct poles −1/r_i isolate each nonzero coefficient after clearing denominators. Choose t with nonzero value. FBR30 gives strict loss. Smooth interior bumps converging to the two atoms plus a vanishing positive full-support component retain the nonzero test at x by continuity of posterior ratios. Since the test is continuous in the input, it is nonzero on a set of positive prior mass. This proof needs only the same disk target, without varying the loss.

For each dependent record strictness holds on an open dense subset of smooth full-support priors in the relative weak topology: mix any such law with the strict witness. At x the test is rational in the mixing weight, nonzero at weight one, hence fails to be nonzero at only finitely many weights. Openness follows from bounded continuous likelihoods and target products. At a fixed frequency and horizon this holds simultaneously for every dependent deterministic count policy by finite intersection. This does not justify an uncountable intersection over frequencies.

## FBR36 · PROVED · A strictly optimal count policy can require the correction

Use the same physical pulse bank at detuning 8.5 with three rested trials and known d=.0005, η=.95 for the initial construction. Write P_j=d+η c_j for the exact zero-target means and B for the two signal rows of pulses 0 and 1. Put

    [U,V]=(ηB)⁻¹,   δ=.002,   t=.03,   k=.9981,   v(p)=p(1−p),
    σ²=t δ² k (||U||/||V||) √(v(P₁)/v(P₀)).

Let I have probabilities (t/2,1−t,t/2) on (−1,0,1), and let J independently have equal signs. Use z=δ I U+σ J V. Thus the first two pulse means are p=P₀+δI and q=P₁+σJ exactly. The check verifies ||z||²<.5 and all four physical probabilities strictly between zero and one. The actual row constants define the prior; it does not change with the policy.

**Decision.** Use pulse 0 twice, then pulse 1 precisely when the success count is one. This policy is strictly optimal among all policies using the four available pulses at this frequency, up to null histories and identical decisions. The following is the verification.

At posterior weights w, the expected reduction of squared vector loss from pulse j is ||Cov_w(z,p_j)||²/v(E_w p_j), by the two conditional means. At every node add the predictive average of optimal future reductions. The [check](checks/tree.py) recursively compares all four choices with both descendants down to depth three. It reports lower margins only on the proposed policy path, covering all seven nonterminal histories. In units of G=||U||²(tδ²)²/v(P₀), every margin exceeds .00015, with G>3.64·10⁻⁸. Thus any first deviation incurs positive conditional loss. On histories using only pulses 0 and 1, the posterior factors. For these two candidate actions use the exact gain ratio to G:

    initial ratio × (posterior latent variance / initial latent variance)²
                  × v(initial click mean) / v(posterior click mean),

where initial ratios are 1 and k² respectively. Other histories and actions use full vector covariance. This avoids cancellation in close comparisons. The strict advantage here concerns expected risk under this prior, not minimax comparison with frequency changes.

**Incompleteness.** For the mixed prefixes use coefficient +1 on both descendants of each of 01 and 10. Use coefficient −2 on each of 001 and 110 and zero elsewhere. This gives a null statistic because the positive total is 2p(1−p) and the negatively weighted mass is −2[p(1−p)²+p²(1−p)]. It survives pooling: the four participating likelihood classes are distinct polynomials of the independent physical coordinates p,q.

Let μ and v_* be the mean and variance of p after one success and one failure of pulse 0. In the scalar target given by the first row of ηB applied to z, the target is p−P₀. The positive histories update only q after that mixed prefix. Histories 001 and 110 have the same p posterior as the mixed prefix followed by, respectively, one failure or one success on pulse 0. The weighted null test of FBR30 in this scalar direction is therefore

    2p(1−p) v_* (μ−p) / [μ(1−μ)].

It is nonzero at some prior atoms. Equivalently, for the fixed affine statistic on the physical disk obtained from the original ηB, the vector null test is nonzero. The relaxed minimum at this optimal policy is strictly below its Bayes risk. Minimizing the relaxed value over the same deterministic policy class can only lower it further. Thus optimization does not repair the relaxation.

**Continuous extension.** At a fixed tree each optimal Bayes risk is continuous in the prior by the finite posterior-sum formula with positive predictive masses. There are finitely many deterministic trees. Strict policy selection and the nonzero null test at an interior input therefore persist for sufficiently concentrated smooth approximations with a small full-support component, including variation of calibration. This is an existence result without a certified smoothing radius. It does not claim optimality at 100000 trials or under a different prior.

## Arithmetic and limits

The FBR7 midpoint proof at 24000 cells gives error at most

    [2.001·21 + (10/(2π))·2.001·7 + .5]/24000²

plus arithmetic and Taylor error below 10⁻¹⁰ per coefficient, hence below 1.4·10⁻⁷. The check encloses the three coefficients independently by that amount. The interval steps use 48-digit Decimal with absolute padding 10⁻³³ per bounded elementary operation, with endpoint magnitude below 10¹² and zero excluded for division. Products and quotients use all endpoint pairs, roots use monotonicity, and a maximum takes the separate maxima of lower and upper endpoints. No simulation or sampled posterior is used in the certificate.

FBR6 remains OPEN. The universal reduction applies at 100000 shots. The strict optimality example is a diagnostic of the relaxation at three shots only. For the long horizon use count transitions and seek a common-law lower certificate without assuming derivative saturation.
