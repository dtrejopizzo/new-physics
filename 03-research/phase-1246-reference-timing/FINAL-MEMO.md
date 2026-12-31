# CLOSED · The timing of a single reference changes the storage limit

## Record check

[Design](DESIGN.md), [screen](bibliography/), [late optimum](../phase-1245-storage-diffusion-law/FINAL-MEMO.md), [streaming receiver](../phase-1244-recycled-stream/FINAL-MEMO.md). Keep SD1245 with N launches, independent survival p, independent common Gaussian kicks of variance a per launch, invariant operations and squared chord risk. One independent d-level reference is isolated until slot r in 1,…,N+1. It joins before kick r and experiences every subsequent common kick including N. Slot N+1 is late. Once inserted it cannot leave for noiseless storage. Unless explicitly stated the slot is fixed before flags. No other phase standard. The changed time in isolation is a physical resource assumption.

## RT1246A · PROVED · Exact optimal slope across slots

Pull all rotations backwards as in SD1245A. The reference carries the sum of kicks from r onward. Invariance permits subtracting that same rotation from every system for each kick realization before averaging. Thus the reference is again independent and the ith surviving launch (indexed by original time i) has relative phase

    θ + Σ_t B_it ξ_t,    B_it = 1{i≤t} − 1{r≤t}.

All these virtual probes are attained jointly by storing every survivor and the inserted reference. No receiver can do better than the full invariant measurement on them. The argument also permits adaptive covariant processing after insertion. Uniform prior and minimax coincide as in SR1241A by phase covariance of the virtual experiment.

Let D_r be the right derivative at a=0 of optimum risk and C the ideal cosine reward of RC1244A. In SD1245A's adjacent weight block the prefix difference between the higher and lower paths becomes Y_t−X_t−1{r≤t}. Subtracting a scalar leaves both centered Gram matrices unchanged. Hence only the squared mean term changes, from (k_t/n)² to (k_t/n−1{r≤t})² for n>0. Here k_t counts survivors through t and n is the total. Given n, E k_t/n=t/N. The empty signal has zero harmonic. Therefore

    D_r = D_{N+1} − C Σ_{t=r}^N (2t/N−1)
        = D_{N+1} − C r(N+1−r)/N.

For p>0 and d≥2 the minimizing slots are exactly the nearest integers to (N+1)/2. With p,d fixed the best D_r/N tends to cos(π/(d+1))/12, compared to cos(π/(d+1))/3 at the late endpoint. Entry at the very start saves only C. These are derivatives of the optimized risk at zero noise, not a global ordering of the optimized finite-noise risks.

Post-design stronger control: grant the entire erasure pattern before choosing r. Conditional minimization puts entry at a median survivor time because each squared term independently prefers subtraction when k_t/n≥1/2 and these ratios are monotone. This cannot improve the leading coefficient. Indeed changing the selection relative to the deterministic midpoint saves at most 2|k_t/n−t/N| per term when the preferred choices differ. Uniform sampling without replacement gives variance (t/N)(1−t/N)(N−n)/(n(N−1))≤1/(4n) for N≥2. The normalized expected saving is bounded by E[1{n>0}/√n], tending to zero. The bound concerns flag-based timing, not outcome-dependent injection of multiple resources.

## RT1246B · PROVED · Finite risk separates early and late access

Use RC1244 with the reference stored passively after insertion. For every adjacent edge differing at bit i, the signal phase accumulation and opposite reference accumulation cancel on their overlap. Thus without a window the cosine reward is exactly

    (C/N) Σ_{i=1}^N exp(−a |i−r|/2).

A slot advancing from r to r+1 changes the sum by exp(−ar/2)−exp(−a(N−r)/2), so the same central slots maximize this particular decoder at every positive variance. With W=2400 the same nonnegative edge deletion bound as RC1244B adds at most 8√N exp(−35) to risk.

At N=100000, p=4/5 and d=1391 the mean distance to either central slot is N/4. Thus at a=2.2·10⁻¹³ the risk is at most the [ideal upper bound](../phase-1241-shared-reference-risk/experiments/threshold.txt) plus aN/4 plus the window allowance, below 0.0000176. SD1245B already excludes that target at the same variance for every late strategy, even with unlimited storage. This compares equal initial reference dimension and signal supply. It relies on correlated rotations after entry, not independent noise on the two ladders.

## RT1246C · PROVED · A finite converse for every fixed slot

In SD1245B replace the prefix incidence by B above. The sinusoidal integration-by-parts bound uses J=||h||²/a+p||1+Bh||². Set v=Bᵀ1, h=−apv. Each v_t equals t or t−N, and the operator norm of B is at most its Frobenius norm ≤N. Consequently when apN²≤1,

    J ≤ pN − ap²(1−apN²) Σ_t min(t,N−t)².

Use this upper bound in the decreasing signal risk bound 1/(1+J), then restore the finite reference as in SD1245B. At a=8.1·10⁻¹³ and the same N,p,d the result exceeds 0.0000176. The [rational check](checks/timing.py) uses the π bound of [SD1245B](../phase-1245-storage-diffusion-law/checks/bound.py). See [receipt](experiments/timing.txt). Higher variance is a covariant degradation at each fixed slot by adding Gaussian relative rotations. The same uniform-prior bound covers externally randomized slots independent of flags. Both test variances were selected after derivation.

## OPEN

Can bounded sequential memory reach the optimal midpoint coefficient 1/12 rather than the streamed 1/4 after dividing by reference visibility? Price differential noise and the physical coupling required to give the reference the same rotation. No experimental or priority claim.
