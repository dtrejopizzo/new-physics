# CLOSED · Two different optimal release laws

## Record check

[380-1](../phase-380-matched-drive/FINAL-MEMO.md) reverses a particular weak estimator. Here change the measurement, optimize allocation, and separate the ideal information question from noisy detector performance. [Search](bibliography/). Priority OPEN. The trace and disk comparisons were added after the directional calculation. [Certificate](checks/) uses rational bounds.

## PIF1 · PROVED · Exact signal optimum

Use N=98000 independent unknown input pairs of CME1 with real independent pulse shapes per arm up to constant phases. Reserve the same 2000 other slots for known inputs, giving neither receiver information about θ from them. Each arm has pathwise caps Σλ≤980 and Σc≤B=N log(100/99), where c=−log(1−λ) is integrated squared release coupling. Both receivers have ideal measurements. This first comparison imposes no readout cost or rate restriction, and holds at θ=0 for any unit direction in the disk. Allow classical feedback selecting controls, independent fresh environments and joint terminal measurements on retained outputs as in SPF2. Controls cannot mix the input arms before release or retrieve discarded dots. Use finite mode observations and finite adaptive trees. The comparison optimizes over all real pulse shapes, not the phase arc class.

The signal-bank covariance at the center is I/2 by SPF1. Its directional derivative has off-diagonal modulus √(λ₁λ₂) and zero diagonal. Thus PSC1 gives information 8λ₁λ₂, attained by a channel rotation and two counts. Arithmetic averaging bounds λ₁λ₂ by (λ₁²+λ₂²)/2. For each arm maximize the sum of f(c)=(1−exp(−c))². Temporarily relax the release cap. At fixed sum of two costs x+y the objective f(x)+f(y) is strictly convex in z=exp(−x)+exp(−y), being 2−2z+z²−2exp(−x−y). Its maximum is at equal costs or a zero cost. Thus by compactness, monotonicity and strictness any maximizing allocation uses n equal positive costs B/n. The scalar factor is

    S = max_{1≤n≤N} n(1−exp(−B/n))².

As a function of positive real n this is unimodal: the derivative has the sign of exp(B/n)−1−2B/n, whose argument function is strictly convex with exactly one positive root. The [check](checks/information.py) brackets B by the logarithm series and negative exponentials by alternating tails, separating 784 from both neighbors. At n=784 the release cap is slack and

    401.12808 < S < 401.12809.

Using the same allocation on both arms attains 8S. Real cosine-power envelopes without a carrier obey the CME4 source caps (remaining amplitude >.5). The local upper bound adds along adaptive branches by SPF2, so no random schedule with those pathwise bounds improves it.

## PIF2 · PROVED · Exact full-field directional supremum

For positive releases let the two initial memory modes be the incident signal of API2, with the full unitary field-plus-dot evolution undone in coordinates. The accessible projection is the outgoing field excluding residual dots. Its incident Gram is diag(λ₁,λ₂). The initial environment is independent. At the center API2 gives the score variance bound for signal block X

    ||X||²_HS/4 + Tr X(G⁻¹−I)X/2.

Only the off-diagonal X₁₂ contributes to the directional numerator, at most 4|X₁₂|². Hence Fisher information is bounded by 8/(1/λ₁+1/λ₂−1). This also bounds arbitrary POVMs on any finite chosen output modes by PSC1 and taking the union of their span. A zero release gives zero. For equal costs the fraction of 8 is tanh(c/2). For unequal costs convexity of 1/(1−exp(−c)) bounds the fraction by tanh((c₁+c₂)/4). Concavity on the positive axis and the two budgets now give

    full information ≤ 8 N tanh(B/(2N)) = 8·98000/199.

Equal releases λ=.01 exhaust both caps. PIF3 below approaches the bound with finite modes. Thus the optimized directional ratio exceeds 1.227. This is a supremum allowing arbitrarily high carrier, not an assertion of equality at fixed bandwidth. It is below the information of the incident memory pairs.

## PIF3 · PROVED · Two temporal modes per rail

Write h for the CME1 cosine-power port with integer carrier index k≥32, x=(h+conjugate(h))/√2 and y=(h−conjugate(h))/(i√2). They are real orthonormal quadratures. In each arm choose the actual emission b from the desired effective bath mode x by

    R²(t)=[1+λ/(1−λ) ∫_start^t x²]⁻¹,   b=R² x/√(1−λ).

Then (R²)′=−λ b², its final value is 1−λ and b is normalized. SPF1 gives L*b=√(1−λ)x. The final dot row on incoming field is −√λ〈x,·〉 by integrating the memory equation. Unitarity gives L*L=I−λ|x〉〈x|. Therefore e=Ly is a real unit field mode orthogonal to b and L*e=y. These are actual outgoing waveforms. The detector may depend on the programmed b, not on θ. At k=32 the dimensionless peak of b is <4.31, its derivative <982 by the product rule, and CME4's source caps hold. Both b and e vanish smoothly to first order at the endpoints by the integral formula and taper. DPA4 gives finite-rate approximate capture at any fixed transmission below unity. The following statistics use ideal counting.

For common stationary Fermi occupation F at τT≤1.25, the central two-mode covariance per rail has diagonals 1/2 and cross element z=√(1−λ)〈x,Fy〉. The first follows by reality, the second by the adjoint identities. Put ε=〈h,Fh〉. Conjugation sends F to 1−F, so 〈x,Fy〉 is purely imaginary and its modulus equals 1/2−ε by expanding h=(x+iy)/√2. CME2 gives ε<.000003 for k=32 and ε→0 as k→∞ using the split at k/(2T). The signal perturbation acts only in the b bank as λ θ·σ.

For axis j rotate both banks by the same Pauli basis change. Let X,Y be half differences of the b and e counts respectively and put a=1−λ. The statistic X+aY has mean λθ_j. At zero its variance by Wick is

    V=(1+a²−8a|z|²)/8 ≤ (1−a²+8a²ε)/8.

Indeed each variance is 1/8 and the covariance is −|z|²/2. The squared derivative divided by V lower bounds Fisher information by score Cauchy. Its limit 8λ/(2−λ) attains the PIF2 envelope in supremum.

## PIF4 · PROVED · A shared schedule against all locally unbiased signal designs without quantum storage between trials

For the two-coordinate comparison use arbitrary adaptive single-copy signal POVMs with classical memory. At zero the signal state is I/4 in its two-mode Fock space. The two derivatives vanish outside the one-particle sector and restrict there to √(λ₁λ₂) times two orthogonal Pauli matrices, by the Wick determinant law (the empty and double probabilities have zero first derivative). For each effect M with one-particle block D, the two squared derivative contributions sum to at most λ₁λ₂(Tr D)² by the Bloch ball, while its probability is at least Tr D/4. Summing bounds the Fisher trace by 8λ₁λ₂ per trial. Conditional score addition bounds the whole trace by 8S. For regular estimators locally unbiased at zero, the expectation of the dot product of report and total score is two by differentiating both means. Cauchy gives central total risk at least 1/(2S).

This is also the exact minimax risk over that locally unbiased class. Use the 784 equal releases of PIF1, 392 per axis. Divide each mean half-difference by λ. The two single-copy variances are 1/8+λ²(θ_other²−θ_j²)/2, whose corrections cancel. The total risk is 1/(2S) throughout the disk.

For the assisted strategy take k=32, 49000 copies per axis and divide the means of X+aY by λ. Only Var X acquires the same opposite quadratic corrections. The covariance with Y is unchanged since the cross block is unchanged. Therefore at every disk point

    total risk = 4V/(N λ²) < .001017 < .82/(2S).

The comparison grants both receivers up to four ideal counts, and even arbitrary single-copy POVMs on the signal bank. No optimization of the assisted disk risk is claimed, only a strict upper bound below the optimized comparator. The signal trace bound need not hold with coherent quantum storage across copies. Channel-invariant side records, nonideal capture and certification of the release fraction remain open. In particular the numerical advantage cannot simply be transferred to the .955 detector of CME3.

## PIF5 · PROVED · Removing local unbiasedness

This test was added after PIF4. Retain single-copy protocols with classical feedback on the signal side and allow arbitrary estimators. At radius t write k=√(λ₁λ₂), d=1/4−k²t² and q=1/4+k²t². Resolving number sectors cannot reduce Fisher information since probabilities and derivatives sum under coarse graining and Cauchy applies. The sector probabilities are d,2q,d. Their Fisher trace is 8k⁴t²(1/d+1/q). Only the single sector has a nonconstant conditional state, with Bloch vector b=kθ/q in the equatorial plane up to an orthogonal coordinate change.

Rotate to radial and transverse coordinates. Their Bloch derivatives have lengths kd/q² and k/q respectively. Put β=kt/q so that 1−β²=d²/q². A conditional qubit effect w(I+n·σ), ||n||≤1, gives probability w(1+β n₁). Its Fisher trace contribution is

    w(k/q)² [(1−β²)n₁²+n₂²]/(1+β n₁) ≤ w(k/q)²(1−β n₁).

Sum using Σw=1 and Σwn=0. Including the flag contributions, the single-copy trace is at most

    8k⁴t²(1/d+1/q)+2k²/q = 8k²/(1−4k²t²).

The t=0 case follows by continuity. Thus the adaptive total is at most 8S/(1−4t²) by the same pathwise allocation bound. This argument applies to signal-only measurements, not side records that may themselves estimate radius.

Use the disk prior of density proportional to (1−t²/R²)² within R=.30. Its squared radius fraction z=t²/R² has density 3(1−z)². The prior Fisher trace is 24/R² by integrating 16z/[R²(1−z)²]. With x=4R² the mean of 1/(1−xz) is at most 1+x/4+x²/[10(1−x)] by the first two moments. The joint score trace equals the sum of prior and average data traces by conditional centering. Integration by parts with the vanishing boundary density gives mean inner product of the error and joint score equal to two. Bounded reports suffice by projection onto the disk. Thus the worst-case total risk for any such signal-only strategy exceeds

    4/{8S[1+x/4+x²/(10(1−x))]+24/R²} ≥ .001044,

where strictness uses the strict geometric remainder bound on the open disk. The finite assisted upper bound is below .975 times the certified signal lower bound. This narrower separation applies even to biased estimation. It is not a 2.5% estimate of the true optimal gap.

## OPEN

Determine how quickly access to the extra temporal mode loses its value under capture noise. Price the extra counters, gain calibration and any additional marginal records. The PIF5 comparison does not cover quantum memory across trials.
