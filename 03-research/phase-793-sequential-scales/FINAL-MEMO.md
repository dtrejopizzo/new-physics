# CLOSED · Reweight the calibration basis instead of branching

## Record check

[792](../phase-792-mixture-calibration/FINAL-MEMO.md) MIX1 builds a factorial tree before fitting the response. Retain MIX3's measurement model and [790](../phase-790-clock-transfer/FINAL-MEMO.md) clock pilots. Change the experimental design, not the information target. [Search limits](bibliography/README.md), [check](checks/rounds.py), [receipt](experiments/rounds.txt). The regularization and geometric sample schedule were chosen in analysis. No full apparatus simulation or priority claim.

## SQS1 · PROVED · Sequential design

Let Q be a finite list of Bernoulli tests with modeled rows q in [0,1]^m. Write p=q·w with unknown simplex vector w, and p₀ for the actual response. Assume the preliminary model obeys

    sup_Q |√p−√p₀| ≤ K₀/√N

where K₀ has all fixed moments bounded independently of N and list length, as in MIX3. Conditional on preliminary pilots and a chosen row use fresh independent samples with that row's actual response. The design need not know K₀. Fix m. Put

    n=floor(N/(8m)),   J=max(1,ceil(log₂ log₂ n))   for n≥2.

For n<2 use a bounded fallback. Start with any simplex estimate and a=1. Run rounds k=J−1 down to 0. Let h(q)=√(q·w_old), H(q)=√(h(q)²+a²). Choose a maximum-volume row basis of q/H(q) in its real span. Rank zero needs no tests. Query each original basis row floor(n/2^k) times. Fit a simplex vector minimizing the maximum absolute discrepancy of predicted and empirical square roots on this round's basis. Use it as w_old for the next round. Update

    t_k=2^(2k)/√n,     a ← max(t_k,√(t_k a)).

The fit can be approximated within 1/√N by bisection on the discrepancy and linear feasibility, since each admissible interval for a predicted square root gives a linear interval for the probability. The volume search may instead use determinant swaps until no single replacement increases volume by a factor above two. The list of bases is finite, each swap strictly increases volume and all expansion coefficients then have modulus ≤2 by Cramer's rule. This changes only constants. No coordinate of the hidden mixture has to be guessed or physically selected.

## SQS2 · PROVED · Uniform root prediction

For each round write e_k for the maximum empirical root error relative to actual probabilities over its basis. Define

    K=1+K₀+max_k √n 2^(−3k/4) e_k.

All fixed moments of K are bounded independently of N and |Q|. Indeed floor(n/2^k)≥n/2^(k+1) for the stated k, so MIX2 and a union bound give tail at level x for the last maximum bounded by sum over k≥0 of 2m exp(−x² 2^(k/2)/2), integrable against any fixed polynomial at infinity. The adaptive bases are fixed before each batch. No independence between rounds is assumed.

In one round let R=sup_Q |h−√p|, U=R/a and l_k=2^(3k/4)/√n. On measured rows the fitted root differs from √p by at most E=3K l_k, since the true vector competes in the fit. Hence their absolute probability errors divided by H are bounded by

    E(2√p+E)/H ≤ E[2(1+U)+E/a].

Here √p≤h+R. Initially a=1≥l_(J−1), since 2^(J−1)≤log₂ n and (log₂ n)^(3/4)≤√n for n≥2. Later a≥t_(k+1)≥l_k. The basis coefficient bound and linearity of probabilities now give on every row

    |p_new−p| ≤ C_m K² l_k (1+U) H
              ≤ A [√p + a(1+U)],     A=C_m K² l_k (1+U).

If √p≥√(A a(1+U)), divide by √p to bound the root error by A+√(A a(1+U)). Otherwise use |√p_new−√p|²≤|p_new−p| to obtain the same bound. Consequently

    U_new ≤ C'_m K² 2^(−5k/8) (1+U),

by dividing by the updated a, using l_k/t_k=2^(−5k/4). This decay prevents the number of rounds from multiplying an uncontrolled fitting error. With U_initial≤1 the final U is bounded by twice

    sum_{j≥0} (C'_m K²)^j 2^(−5j(j−1)/16).

For its mean square a tail detail matters. In the clock application K₀ has a sub-Gaussian tail by the finite histogram bound of MIX2 and CKT4, so K does also. Completing the square in j bounds this series by C_m exp(C_m log²(2+K)), which then has finite moments of every fixed order. For a general preliminary model the all-moments assumption alone need not suffice for this last argument. **The uniform mean-square conclusion here assumes the displayed series has bounded second moment, in particular it holds for the sub-Gaussian clock pilots.** The pathwise inequality above needs no tail assumption.

Finally x=log₂(a√n) starts at (log₂ n)/2 and updates to max(2k,(x+2k)/2). If the first branch never wins, the final value is at most 1/2+sum k/2^k=5/2. After the last first-branch choice at k the bound is 2k/2^k+sum_{i<k} i/2^i≤3. Thus a_final≤8/√n. Together with the initial model error this proves

    E sup_Q |√p_final−√p₀|² ≤ C_m/N

under the indicated tail condition. No spectral lower bound or list-size factor enters.

## SQS3 · PROVED · Consequence for the rail experiment

Use MIX3's 16 reset-subset coordinates, flag pilots and antipodal effect nets. K₀ has the required tail because H of each finite histogram is bounded by a dimension constant times its largest root error and CKT4 propagates those errors linearly. Apply SQS1–2 to the modeled tests conditional on the preliminary histograms. The MIX3 net extension, FCS1 comparison, selection and fresh downstream calibration then give the same known-channel continuum order at a cost of at most mJ test batches and fewer than N/4 calibration attempts for this stage. This replaces a factorial cap by O(m log log N) configurations for fixed m. The risk constants have not been optimized as functions of m.

For N=100000, m=16 the four rounds use at most 16 rows each with 97, 195, 390 and 781 shots per row, totaling 23408 attempts. Including two earlier 20000-shot pilot groups and a fresh 33333-shot group gives 96741 attempts. This is an allocation for the earlier risk theorem. The 64 batches apply only to mixture learning. They do not count all downstream settings or provide a bound on classical search time.

## SQS4 · CONDITIONAL · What the finite check guarantees

Under independent sampling within each chosen batch, the simultaneous 95 percent bounds on absolute empirical square-root errors on the measured rows are .285, .201, .142 and .101 respectively. Each follows from 2 exp(−n_k t²)≤.05/64 using a rational lower Taylor sum for the exponential. These are not error bounds on reconstructed phase. For example the last radius alone cannot resolve a measured frequency of zero from all probabilities below .010201.

For a data-dependent certificate with a separately established model root radius ρ, intersect the simplex with the probability intervals obtained by squaring each empirical root plus or minus its round radius and ρ, clipped first to [0,1]. On the simultaneous event and the model event the true mixture belongs to this set. Minimize and maximize each unmeasured linear row over the intersection, then expand its root interval by ρ. This yields joint coverage by the union bound on the two failures without any union over unmeasured rows. An empty intersection signals failed assumptions or a failed confidence event. No experimental transcript has been supplied, so no narrow interval or macroscopic advantage is inferred.

Next seek a finite risk certificate for a specified physical menu, testing whether the counted attempts deliver informative bounds after the earlier and downstream stages. Computation of a large continuous control library remains separate.
