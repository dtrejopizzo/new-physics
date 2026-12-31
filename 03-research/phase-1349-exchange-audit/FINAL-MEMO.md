# CLOSED · A hidden exchange audit with joint channel memory

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the three-level reference family of [EB1346](../phase-1346-exchange-budget/FINAL-MEMO.md), diagonal 1/3 and x=|σ₀₂|²+|σ₂₄|² between 1/256 and 9/1024. Audit the exposure and readout together. The numerical allocation was chosen after the probability bounds.

## EA1349A · PROVED · A common ensemble for checks and data

Use two spin-polarized rails, one electron each, as in [SH1348](../phase-1348-shared-history/FINAL-MEMO.md). Inputs to the audited apparatus must be fresh independent pairs. On a data pair apply identical secret random diagonal phases to both copies of σ before any untrusted dynamics. Choose each level phase independently and uniformly among the cube roots of unity and discard the classical seed. This preserves the ideal exchange statistic. Indeed occupation-count differences are between −2 and 2, so the average erases matrix elements between different unordered pairs. In each distinct-level block j,k the two ordered basis vectors have diagonal 1/9 and real off-diagonal |σ_jk|². The normalized symmetric and antisymmetric combinations have probabilities 1/9 ± |σ_jk|². The three repeated-level vectors have probability 1/9 each. These nine vectors form an orthonormal basis of the two-rail one-per-rail sector. The ideal level-resolved splitter assigns score ±1 to the respective combinations at separation two and zero otherwise, by the CAR calculation of EB1346A. Thus ideal data scores have mean 2x and second moment 4/9.

Independently per accepted source slot choose a check with probability p, otherwise data. A check is a uniform random member of this basis with known score. All labels and random seeds remain secret until all outputs are committed. No input side channel may disclose the branch beyond the specified quantum states. The data basis probabilities divided by the check probabilities are at most C=9/8, since 1+9(3/32)²<C. This uses an upper bound, not knowledge of purity.

A possible ideal preparation uses the freely specified repeated-level inputs directly. For distinct levels send them through a balanced splitter and coherently project onto one per output rail. With one electron in each input rail, expansion of (a†_j+b†_j)(a†_k−b†_k)/2 gives the symmetric internal combination in the selected sector up to global sign. With both levels in one input, the plus sign instead gives the antisymmetric combination after reordering. Each succeeds with probability 1/2. This requires a trusted nondestructive occupancy herald, buffering and removal of branch-dependent timing tags. Retry the same selected label before admission. Expected source pairs per admitted slot are 1+2p/3 if data and repeated-level preparations succeed deterministically. No finite retry guarantee is assumed.

## EA1349B · PROVED · Joint-channel audit

Allow an arbitrary joint channel followed by arbitrary classical reporting, with output in {−1,0,1} or a missing/invalid flag per slot. Abort on any invalid flag. Abort if a check score differs from its assigned value. In a virtual experiment, independently sample the latent basis vector on every data slot according to EA1349A. This reproduces the entire reported record by linearity, also for a collective POVM. Conditional on the vector string and all reported scores, the branch labels remain independent with posterior probability of data at most

ρ=(1−p)C/(p+(1−p)C).

Indeed the reporting law conditioned on the vectors does not depend further on the labels. At every mismatched slot acceptance requires a data label. Consequently the probability of accepting with at least K data mismatches is at most ρ^K, with no independence assumption on the apparatus. This concerns a coupling to the ideal record, not simultaneous observation of incompatible quantities.

For 100000 admitted pairs, p=1/8, also abort if the number D of data slots is below 86000. Then ρ=63/71 and ρ^46<1/200. With fewer than 46 errors, the reported data mean divided by two differs from the ideal estimator by at most 45/86000. Before any postselection, conditional on the labels, ideal data scores are independent. The probability of an ideal mean error above t=0.0082 for D≥86000 is bounded by

2 exp(−86000 t²/(2(4/9+2t/3))) < 1/200.

For completeness a centered ideal score has absolute value ≤2 and variance ≤4/9. Its exponential series for positive s<3/2 is bounded by exp((4/9)s²/(2(1−2s/3))) using j!≥2·3^(j−2) for j≥2. Multiply over slots, apply Markov at s=t/(4/9+2t/3), and repeat with reversed signs.

Thus the probability of accepting and reporting absolute x error above 497/107500 is below 1%. This is a joint failure guarantee, not conditional coverage given rare acceptance. It is conservative: the bound is comparable to the entire promised range and worse than the deterministic midpoint guarantee. It does not demonstrate precision gain at this budget. The apparatus contribution alone is below 0.000524 except on an accepted failure of probability below 0.005. The [check](checks/local.py) certifies the constants using rational exponential lower sums. This budget consumes 200000 admitted electrons, plus retries, and does not include any unknown signal shots.

## EA1349C · PROVED · When the audit measures phase exposure

Suppose the only fault is a relative oscillator rotation δ_i followed by the ideal splitter. Fix any exogenous trajectory independent of label and probe randomness, including correlated drifts. On one of the four gap-two check vectors the off-diagonal phase difference is 2δ_i. Projection onto the opposite exchange symmetry therefore has probability sin²δ_i. The other checks always have score zero. Conditional on the trajectory, independent check preparations and local measurements give

Pr(accept | trajectory) ≤ ∏_i (1−(4p/9) sin²δ_i) ≤ exp(−(4p/9) Σ_i sin²δ_i).

Hence with the same allocation the probability of accepting a path with average sin²δ_i at least 0.00084 is below 1%. Equivalently the path average of cos(2δ_i) would be at most 0.99832 on that bad event. This is a separate bound, not simultaneous 99% coverage with EA1349B. The ideal common phase passes all check scores. The data-count rule can still abort. The diagnostic is periodic modulo π, precisely the equivalence for these even levels.

## EA1349D · NO-GO · What a pass cannot certify

A channel measuring the nine-vector basis and re-preparing the observed vector destroys superpositions across that basis yet has perfect audited scores. No microscopic common-phase mechanism follows from score fidelity alone. Conversely if preparation timing reveals the branch, a reporter may measure checks correctly and replace every data score by +1. The hidden-branch hypothesis is essential. Trust in independent copies, the common twirl and the probe preparations must be justified separately. Missing events cannot simply be discarded after exposure.

## OPEN

Determine whether the audit can retain useful finite risk under nonzero honest error and losses, without assuming a nondestructive herald or sacrificing the entire signal budget. Include the cost of trustworthy probe preparation. All four gates and priority remain open.
