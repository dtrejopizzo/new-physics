# CLOSED · Which resources control calibration?

## Record check

[Design](DESIGN.md), [screen](bibliography/), [CF1233B–C](../phase-1233-causal-pilot-frontier/FINAL-MEMO.md), [BC1234A–B](../phase-1234-bandlimited-rare-events/FINAL-MEMO.md). The parallel replication obstruction used extensive resources. Keep the same closed finite open chain, occupation dephasing, fixed channel, identity target and fair independent pilot bits. F(x) is the probability of any output bit error given input x and f its pilot mean. All statements concern this statistic.

## AT1235A · PROVED · Two uniform bounds

Write H(u)=(8/3) Σ_{k≥R+1} (6u)^k/k! for integer R≥1. Let J_e(t) be the norm of each even nearest-neighbor bond Hamiltonian divided by ℏ, after removing on-site phases. Put J=max sup J_e and A=∫₀ᵀ ||J(t)||₂ dt using the vector of bond norms. Thus A²≤T∫Σ J_e² dt by Cauchy-Schwarz. A is dimensionless, with no identification as dissipated energy.

* With total number conservation and n occupied input sites, F(x)≤2^(2R+1) f+n H(JT).
* For arbitrary even evolution of this form, including pairing, F(x)≤2^(2R+1) f+H(A).

Indeed use occupied sites only as targets in the first case and all sites in the second. Every failure loses an occupied site in the first case by conservation. For each target i retain it if the pilot matches x within radius R, thinning independently conditional on matching to make inclusion probability p=2^(−2R−1) even at endpoints. Under a separate draw from the test law the first failed target is included with probability p. For each pilot the probability of any failure on retained targets changes between inputs by at most the sum over retained i and distant j of the single-site commutator bounds Cij of CF1233B, by flipping differing bits and telescoping the product of success projectors. Averaging gives p F(x)≤f+p Σ Cij over targets and distant j. The first assertion follows by the row bound there, and averages over test mixtures with n replaced by its mean.

For the second assertion retain each bond norm inside the iterated integrals of CF1233B. Every path reaching a distant site has k≥R+1≥2 bonds. For fixed ordered times the sum of products of bond norms over paths is bounded by

    3^(k−1) Π_l ||J(t_l)||₂.

Indeed contract the two endpoint vectors through k−1 bond adjacency matrices (including self, symmetric with row sums ≤3) alternating with diagonal intermediate vectors of operator norm ≤ their Euclidean norm. There are at most four choices of endpoint sites per path. Multiply by the commutator factor 2·2^k and integrate the symmetric scalar majorant over the simplex to obtain 8·2^k·3^(k−1) A^k/k!. Summation gives H(A).

For fixed respective budgets both bounds imply O(f^α) for every fixed 0<α<1 uniformly in chain length. For L=log(1/f) large take R=ceil(L/log L). The pilot term is exp(−L+o(L)), and the tail is bounded by (8/3) exp(6u)(6eu/(R+1))^(R+1) by BC1234C, with the same logarithmic upper rate for fixed positive u. Zero action is immediate and f=0 implies perfect transfer by full support.

## AT1235B · NO-GO · Linear transfer and scarce pilots

Replace the full-control product of CF1233C by Π(1−n_j). Expansion over subsets gives Lie membership by exactly the same repeated brackets including the bare hopping. Its equal-order word and BC1234A yield a fixed-band implementation with leading term −i z^N Π(1−n_j) X, X the last-pair hopping. At fixed m controls the action tends to zero with z since all coefficients vanish at zero. Exactly two strings have unit leading transition amplitude, both with one electron. Their failure is z^(2N)(1+O(z)), while all others have failure O(z^(2N+2)). Thus the selected one-electron failure divided by f tends to 2^(m+1). Taking m large then z small rules out any uniform linear factor even under both positive caps.

Fair pilots cost d/2 electrons on average. For any fixed dephased pilot distribution with mean supply ≤M on even d sites, one of d/2 disjoint adjacent pairs has probability ≤2M/d of unequal occupations by summation. A fault consisting of hopping through angle θ on that pair gives pilot failure ≤(2M/d) sin²θ and one-electron worst failure sin²θ. A fixed small positive angle fits positive caps by scaling a bandlimited pulse with nonzero integral on the aperture. Thus even uniform continuity fails for bounded pilot supply against unknown fault location. This argument concerns a fixed pilot law.

## OPEN

Return to the calibrated phase observable. Price pilot charge and counting noise within 100000 launches and compare the resulting uncertainty with the claimed gain. No continuum implementation or priority conclusion follows.
