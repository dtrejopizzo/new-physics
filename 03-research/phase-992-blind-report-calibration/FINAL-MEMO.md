# CLOSED · Paid reliability calibration from the electron counts

## Record check

[991](../phase-991-noisy-pole-record/) assumes a calibrated channel. [990](../phase-990-calibrated-gap-law/) estimates a repeatable pole. Here the pole is redrawn independently and is never directly revealed. [Design](DESIGN.md), [sources](bibliography/). Subpolynomially many tags and negative contrast were added during analysis. Priority open.

## BRC1 · PROVED · Experiment and rate

Keep NPR1's source, known sea and efficiency, filter memory, rows and three poles L=1, 1+Δ/2, U=1+Δ, with 0<Δ≤1. The pole index J is uniform and independent across fresh trials. A report consists of a tag S and label Y. Tags have unknown probabilities p_s independent of J. Given S=s and J=j,

    Pr(Y=i) = (1−f_s)/3 + f_s 1_{i=j},    −1/2≤f_s≤1.

This channel is fixed throughout each experiment. Conditional on J the report is independent of the physical preparation, apparatus and initial mode, including given prior history. Neither p_s nor f_s is supplied. The alphabet size K is fixed or N^o(1). Report timing after the trial suffices. The true row gains, poles and timing are supplied. Allow trusted normalized [1,3] single-electron pilots, no independent access to pole labels. Charge all pilots and blanks within N.

Put κ²=Σ p_s f_s² and M=Nκ²Δ⁴. One protocol independent of the unknown probabilities and reliabilities achieves the [991](../phase-991-noisy-pole-record/) exponent

    −log R_N / log N = α log(1+M)/log N + o(1)

for the worst expected absolute error over sources and allowed initial memories at each channel sequence. Here α=1/2 for the occupancy and min(1,1/p)/2 for the imaginary coherence at occupation exp(−c x^p). This is adaptive attainment for the stated channel class. An unrestricted supremum over channels includes total hiding. The equality follows from the upper construction below and the known-channel lower bound: the posterior given s,i is u+f_s(e_i−u), so its centered second moment is exactly κ² times the contrast projector divided by three. No assertion about unknown general confusion matrices follows.

## BRC2 · PROVED · One pilot setting for every tag

Use the endpoint test of CGL2: real detection row proportional to (L−∂)(U−∂)φ for a fixed smooth interior bump, scaled to the drive limits. At the endpoints the unknown initial mode cancels exactly. The effective rows are proportional to h±Δφ', h=LUφ−φ''. The blank means coincide. Select the trusted band pilot maximizing the absolute endpoint probability difference. Its signed difference D is known with |D|≥c₀Δ, since the two band vectors h and φ' are independent and vary continuously over the compact span range. This is the finite rank eigenvector calculation in CGL2. It uses neither a reported true label nor a complex detector row.

For the binary pilot count X form V=3 X(1_{Y=0}−1_{Y=2}). Conditional on the tag and prior history,

    E[V | S=s, past] = f_s D.

Indeed the middle pole coefficient vanishes, even if its count probability depends on the history. Uniform J and the replacement term cancel the offset. At a tag of mass p_s the conditional second moment of V is at most nine. This makes f_s estimable with error of order 1/(Δ√(N p_s)) when the tag is sufficiently frequent.

## BRC3 · PROVED · Selecting a useful tag without knowing its frequency

Take floor(N/3) pilots and denote this count by n. For each tag let m_s be its number of pilot occurrences. For m_s>0 estimate f_s by the within-tag mean of V divided by D, projected onto [−1/2,1]. Use zero for missing tags. With probability at least 1−O(N^(−3)), simultaneously

    |√(m_s/n) − √p_s| ≤ C √(log N/n),
    √(m_s/n) |f̂_s−f_s| ≤ C √(log N/n)/Δ.

For the first statement binomial Bernstein bounds give |m_s−np_s|≤C(√(np_s log N)+log N); separate np_s≤log N and its complement. For the second apply bounded martingale concentration to the successive tag occurrences with mean in BRC2. One can union bound over all possible prefix lengths ≤n by extending the pilot sequence, without conditioning on a stopping time. The union over K=N^o(1) preserves the stated probability by increasing C.

Select the largest estimated score √(m_s/n)|f̂_s|. Define A=max_s √p_s |f_s|, so A≥κ/√K. Each score differs from its population counterpart by at most C'√(log N/n)/Δ. Along any subsequence where M grows at a positive polynomial rate, this is o(A). The selected tag therefore has √p_s |f_s|≥A/2, estimated mass comparable to p_s and estimated reliability of the correct sign and comparable magnitude. Furthermore

    |f̂_s−f_s|/|f̂_s| ≤ C'' √(log N)/(Δ√N A).

Consequently M̂=NΔ⁴(m_s/n) f̂_s² is within constant factors of NΔ⁴ A² on the good event. This estimated scale supplies the reference order in TNR4. For zero estimated contrast or bounded estimated scale use any bounded default. Clip the final result to the physical target range.

## BRC4 · PROVED · The factor that removes the calibration penalty

Use the remaining shots in fixed balanced groups for the chosen tag. Within each group retain its occurrences; misses still consume trials. For intended pole j use report weight

    w_j(Y)=1+(3 1_{Y=j}−1)/f̂_s.

Take any raw binary moment B of the row list intended for j in [989](../phase-989-transient-null-rows/). At a fixed past let μ_i be its conditional mean at true pole i and let μ̄ be their average. Direct conditional expectation gives

    E[w_j B | S=s, past] − μ_j = (f_s/f̂_s−1)(μ_j−μ̄).

A bound by one on the last factor would introduce a spurious inverse span. Instead the TNR2 identity with the intended pole shows that at *every* actual setting the measured row differs from its common ideal input expression by an operator of norm at most 2Δ times the preimage norm. The actual input marginal is the same for every pole. Telescoping the at most four field factors gives |μ_j−μ̄|≤poly(k)Δ, k the chosen reference order (constant for occupation). This works even if the unwanted settings retain different quantum memories. At the intended setting μ_j is the desired history-independent value.

The resulting bias is bounded by poly(k)√(log N)/(√N A). Centered fluctuations are bounded by the same order since the weights cost O(1/|f_s|) and the group has order Np_s retained trials. More explicitly, binomial concentration gives at least a fixed fraction of Np_s except with probability O(N^(−3)) on polynomial-M subsequences, and the prefix martingale bound of BRC3 applies to bounded weighted observations. Known inverse loading costs only polynomial factors in k. The number of groups is fixed. Apply linear blank and moment subtraction as in TNR4, avoiding clipping before interpolation. The second divided difference costs Δ^(−2), so the effective inverse noise is √N A Δ² up to subpolynomial losses. The exact systematic dark-probe remainder still has its quadratic cancellation. Taking k even near log M̂/(2 log log M̂) for the imaginary test now proves BRC1 by TNR4. For occupation no dark probe is needed. Failure probabilities contribute negligibly by final clipping. Subsequences with log(1+M)/log N tending to zero have the zero exponent by bounded loss and NPR5.

## BRC5 · PROVED · Standalone calibration lower bound

For fixed known tag mass p_s>0 and f_s in [0,1/2], the minimax expected absolute error in estimating this reliability from n independent band pilot uses is of order min(1,1/(Δ√(n p_s))). The upper bound follows by BRC2, for example averaging 1_{S=s}V/(p_s D) and clipping. This is a calibration statement, not a necessary allocation of pilots for every source target.

For the lower bound allow the stationary extension. Conditional on tag and label, let P_j be the outcome laws of the same chosen pilot and readout at the three possible poles. The law is P̄+f_s(P_i−P̄) for label i and P̄ the equal mixture. It dominates P̄/2. At a common past the single-electron amplitudes after two all-pass settings differ in norm by O(Δ), uniformly over normalized band pilots by the bounded multiplier derivative. The stationary sea is unchanged. Thus squared Hellinger distance between any P_j,P_l is O(Δ²) by the pure overlap bound and measurement contraction, even allowing label-dependent choices. For label i,

    Σ (P_i−P̄)²/P̄ ≤ (1/3) Σ_j Σ (P_i−P_j)²/P̄ ≤ C Δ²,

where the inner sum is over outcomes with positive denominator; use P_i+P_j≤3P̄ for distinct indices and factor differences of square roots. Hence changing f_s by h costs O(p_s h² Δ²) in per-shot squared Hellinger distance including all tags. Other tag parameters remain unchanged. Conditional affinity tensorization and two interior alternatives separated by a small constant times min(1,1/(Δ√(n p_s))) prove the bound.

## Scope

For genuine labels with probability f and unflagged uniform replacements otherwise, κ²=f² even when f is unknown. For flagged erasure, encode the erasure as a separate tag and generate an independent uniform dummy label there. Then κ² equals the success probability. False labels can occasionally equal the true label; f is the genuine component probability, not total accuracy. Pilot states, pole values and conditional independence still require physical justification. Unknown mixing axes and correlations between the report and the quantum state remain open. Priority and independent proof audit pending.

## BRC6 · NUMERICAL · Finite check

[Script](checks/decoder.py) and [receipt](experiments/decoder.txt) check signed pilot contrasts and decoder bias on a rational grid. No asymptotic inference from these tests.
