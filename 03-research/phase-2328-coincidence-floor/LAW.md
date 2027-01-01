# Matched marginals and the price of false coincidences
## Record check
[2327 B](../phase-2327-bin-contraction/LAW.md) left a scalar converse open. Local searches including context for matched marginals, dark counts and dark coincidences found no direct bound in this interface. [2290](../phase-2290-destructive-counting/LAW.md) treats a different counting experiment. [Screen](bibliography/). The variable false-click probability separates two noise laws that cannot be interchanged.

## CF2328A · CONDITIONAL · Model
Use [2326 A](../phase-2326-common-carrier/LAW.md) at any fixed positive temperature with nominal gains, unit profiles, zero shifts and the original action and slope caps. The additional noise experiment independently turns each zero terminal bit (signal or blank) into a one with known probability p in [0,1/2]. Keep the success flag exact and all attempted blocks charged. p=0 is the original model. Lower bounds on this slice transfer to the corresponding larger classes. Upper bounds here assume the family, K, temperature and nominal instrument are known and only the continuous correlation is unknown.

## CF2328B · PROVED · Continuum family
Choose a real unit smooth bump w supported in (−1/32,1/32). For K large integer and j=K,...,2K−1, modulate w by exp(2πijt), project on the line onto positive frequencies and normalize. Translate this normalized packet to center s, then mix the K projectors uniformly to obtain R_s. Translation commutes with the projection and the hole multiplier h. On rail one let A₊, A₋ be R_s for s=1/4,−1/4, and on rail two let B₊, B₋ use s=0,1. Define for |z|≤1/2

    ρ_z=(1−λ)|g⊗g><g⊗g| + λ Σ_{a,b=±1} (1+zab) A_a⊗B_b /4,
    λ=c/K².

Here g is [2323 C](../phase-2323-edge-gauge/LAW.md)'s centered baseline. Every component is product, satisfying the preparation norm condition. By rapid Fourier decay each projected packet and its h-filtered version differ from the original translated modulated bump by O_N(K^−N) in L² for every fixed N (split at angular frequency πK and use the exponential thermal tail). Second moments are O(K²) by differentiating the modulated bump and projection contraction. Small fixed c therefore fits the energy budget by the baseline slack. The transmission floor holds for large K.

In the ideal compact bump comparison the high component contributes λ/2 to joint aperture transmission and λ(1+z)/4 to the late numerator. The true affine numerator and denominator and their derivatives differ from those comparison expressions including the unchanged baseline by O_N(λ K^−N), by contraction of the aperture projections. Thus the actual q(z) has derivative between positive constant multiples of λ uniformly, by the quotient rule. The outside packet is essential because the target conditions on both electrons lying inside the aperture.

## CF2328C · PROVED · Uniform one-block information bound
The trace of h against each translated mixture is identical. The flag and both individual successful click laws are therefore exactly z-independent by [2309 B](../phase-2309-heralded-pair/LAW.md), including the thermal baseline terms. For a capture row v define L_s(v)=Tr(R_s h|v><v|h). Uniformly L_s≤C K^−3. Indeed pair v extended by zero with each unprojected modulated bump. The product of v with the shifted envelope has bounded H¹ norm since v vanishes at the aperture endpoints and has bounded slope. Integration by parts and Bessel on the unit aperture bound the sum of squared overlaps by C/K². Divide by K and use B's negligible projection and filter tails.

The derivative of the joint probability of success and two clicks before false counts is

    λ [L_{1/4}(v₁)−L_{−1/4}(v₁)] [L_0(v₂)−L_1(v₂)] /16

at unit efficiency, by the factor 1/4 in the flag law and 1/4 in the mixture. The other three derivatives have equal magnitude by fixed marginals. False clicks multiply these derivatives by (1−p)². Hence each absolute derivative is O(K^−8). Also each cell probability dominates half its absolute derivative by nonnegative mixing and |z|≤1/2. Each successful cell has probability at least c' p²: conditional on success the original no-click pair has probability ≥1/2 by the action cap and the union bound, and the flag has a fixed floor. This argument needs neither a Gaussian approximation nor any lower bound on thermal clicks.

For parameters separated by d the one-block relative entropy is at most

    C d² K^−16 / (K^−8+p²).

Indeed bound by the sum of squared differences divided by the second probabilities using log x≤x−1. Each summand is bounded both by C d² K^−8 and by C d² K^−16/p² for p>0, omitting common zeros. Independent blanks and failures add nothing. The chain rule gives n times this bound under all adaptive settings, including common policy seeds. Take d a small constant times min(1,√((K⁸+p²K¹⁶)/n)) about zero. Total variation stays below 1/2 by the affinity inequality of 2317D. Testing the nearest q gives the corresponding expected absolute lower bound times K^−2.

## CF2328D · PROVED · A dark coincidence protocol
On the two rails prescribe rows equal to a small fixed multiple of K^−1 times the unprojected translated j=K bump at centers 1/4 and 0 respectively. The nominal inverse of [2318 B](../phase-2318-dark-reference/LAW.md) fits fixed positive peak, slope and action caps by decreasing the constant. Each selected L is at least c' K^−3 from the matching summand alone, and each opposite L is superpolynomially small by disjoint supports and B. Thermal blanks and baseline overlaps are superpolynomially small by the positive shift and smoothness of hg on the compact bump supports. Thus the coincidence derivative is bounded below by c' K^−8 even after false counts. The original joint success-click probability is O(K^−8) by B and C and the single successful click probabilities are O(K^−5). The observed success-coincidence probability is consequently O(K^−8+pK^−5+p²)=O(K^−8+p²).

Average the indicator over n independent attempts and invert its known affine law, clipping to the parameter interval. By the variance bound and B this matches C. In particular the minimax expected absolute bin error within this continuum family is comparable to

    K^−2 min(1, √((K⁸+p² K¹⁶)/n)).

All preparation and control parameters other than z are fixed for this upper bound. For fixed fractional precision on the K^−2 signal scale the budget changes at p comparable to K^−4. No calibrated subtraction can remove the variance cost.

## CF2328E · PROVED · Consequences for the full experiment
Choose K comparable to the smaller of n^(1/8) and (n/p²)^(1/16), interpreting the second as infinity at p=0. At that scale one term in the numerator of D's sampling ratio is comparable to n. Hence the full noisy class has minimax lower bound of order at least

    max(n^−1/4, p^(1/4) n^−1/8).

The thermal lower bound of 2326D persists by simulating the independent corruptions. For fixed p>0 and θ>tan(5π/16) one has 2α/5>1/8. The ideal upper rate of 2327B then strictly beats the noisy lower rate, even allowing logs. This proves a change in achievable precision under fixed independent false clicks. It does not prove the sharp noisy power. At p=0 the matched family gives only n^−1/4, weaker than the thermal obstruction. Therefore this particular family cannot close the ideal high-temperature gap. Treating the thermal sea as a fixed positive click floor would incorrectly change the experiment.

## CF2328F · NUMERICAL · Checks
[Exact control](checks/control.py) checks mixture cancellation, independent false-click transformations and dyadic crossover algebra. It does not simulate the line packets. Priority and independent verification remain open.
