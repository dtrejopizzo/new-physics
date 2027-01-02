# Pair marginals do not price a persistent hidden schedule
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HC2600C](../phase-2600-hidden-coherence/LAW.md), [SS2599B](../phase-2599-sparse-standards/LAW.md). Reopen 2600-3 by correlating the locations alone. The trajectory bound below does not assume independence of locations.

## RM2601A · CONDITIONAL · Source
Keep HC2600A. G consecutive rows each contain L candidate pairs of consecutive shots, all disjoint and in chronological order, so T=2GL. Draw a hidden path h in {1,...,L}^G from a public prior before the experiment. In row r only pair h_r shares a uniform origin. All distinct origins are conditionally independent uniform, including across rows. Equal selectors, no external reference. The target is exp(iz) with z=β₂. Compare independent uniform row indices against one uniform index repeated in every row. The conditional devices are identical and every two-shot origin marginal agrees between the two experiments. In particular all fixed two-shot measurement laws agree. This last statement excludes adaptation from other shots.

## RM2601B · PROVED · An overlap obstruction for arbitrary path priors
Fix d and use the SS2599B simulator. Under the base experiment all origins are independent, hence the transcript law is independent of z. For two independent prior paths h,k put N(h,k)=Σ_r 1[h_r=k_r]. Uniformly over adaptive strategies, the chi-square divergence of the simulated transcript at z from base is bounded by

    E[(1+C W²)^N] − 1.

Indeed for a specified path the likelihood ratio is a product over candidate pairs. Each inactive factor is one, and an active pair has factor 1+∫g_i g_j from HC2600C conditional on the prefix. Its conditional mean is one and conditional second moment at most 1+C W² by Jensen, conditioning first on the earlier shot and using the uniform conditional second-moment bound for the later shot, then averaging the earlier one. This holds at every prefix including policies depending on the first shot of the pair. At fixed transcript both paths face identical actions. Integrate their product backwards, bounding a common active factor by the second moment and a lone active factor by its mean. Positivity permits each replacement. Averaging paths gives the claim. The simulation also bounds distinguishability after a collective quantum measurement because the preparation and measurement kernels are parameter independent.

For the locked path this upper bound equals [(1+C W²)^G−1]/L. If C G W² ≤ log(1+L/4), each law is within 1/4 of base in total variation by Cauchy-Schwarz. Opposite phases then force squared chord risk at least 1/4 by nearest-target testing. This is a phase-estimation obstruction even without requiring the receiver to recover the index.

## RM2601C · PROVED · Learning a repeated location
Set each first shot to signal and each second to standard. Use independent fair complex quadratures of slot 2 against slot 0, as in SR2598B. For each pair multiply the first complex observation by the conjugate of the second. Conditional on the locked index these products are independent, with mean c² exp(iz) on the active column and zero elsewhere, modulus at most four and second absolute moment 16q². Put J=c²/q comparable to W.

Use the first n=floor(G/2) rows to choose the column of largest empirical modulus (fixed tie order). A column error ≥c²/2 in complex norm requires a real or imaginary error ≥c²/4. For either centered component X, |X|≤8 and E X²≤16q². For |t|≤1/8 the exponential series gives E exp(tX)≤exp(16q²t²) since Σ_{k≥2}1/k!<1. Choose t=c²/(128q²) using c≤q/2. Multiplying moments and applying Markov to each tail gives failure probability ≤4L exp(−n J²/1024). If all errors are smaller, the correct column wins. Normalize the chosen column's mean on the independent remaining rows. Projection gives total risk at most

    64/[(G−n)J²] + 16L exp(−n J²/1024).

No visibility estimate enters the schedule. For G W² ≥ C' log(2L) with sufficiently large fixed C' the second term is O(1/(G W²)) by absorbing L into half the exponent. Revealing the true index gives the converse Ω(min(1,1/(G W²))) by HC2600C for deterministic edges, including all inactive shots. Thus the logarithmic crossover is necessary and sufficient up to constants, without a claim about the critical window.

## RM2601D · NUMERICAL · Small path check
At L=3,G=4 both mean overlaps are 4/3. The locked and independent second moments are respectively 16/3 and 8/3. [Exact enumeration](checks/control.py) also checks the likelihood-bound polynomials at a rational argument.

## RM2601E · NO-GO · Marginals alone
At fixed admissible W>0 take G=ceil(√L). The independent model has risk Θ(min(1,L/(G W²))) by HC2600C, bounded away from zero. The locked risk tends to zero at order 1/(G W²). Both have Σ p_e²=G/L and identical resources, including the calibration count for the displayed readout. The independent lower bound even grants freedom to choose the calibration count. Thus summing marginal pair probabilities squared does not govern general recurrence processes. This separation arises from classical schedule memory and does not witness quantum non-Gaussianity.

## RM2601F · NUMERICAL · Replay
[Receipt](experiments/control.txt) uses rational enumeration only. The general overlap bound is one-sided. Physical synthesis and priority remain open.
