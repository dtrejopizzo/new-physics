# CLOSED · Full exact rank and small operational distance coexist

## Record check

[Exact rank](../phase-209-reflection-memory/FINAL-MEMO.md), [finite emulation](../phase-208-source-attribution/FINAL-MEMO.md), [trace estimates](../phase-078-environment-stability/FINAL-MEMO.md), [literature](bibliography/). Route 209-1 reopens for approximate comparisons. Priority OPEN.

## APR1 · PROVED · Quadratic decoupling for locally even records

Let K be a finite gauge-invariant quasifree covariance with diagonal blocks A,D and off-diagonal block C at a cut. Replace the state by the product of its two restrictions. For any POVM whose effects commute with early fermion parity, total variation distance of the records is at most

    min(1, 4 ||C||₁²).

Here the norm is the one-body trace norm. Write K(t)=diag(A,D)+t H, where H has only the two off-diagonal blocks C,C*. This is admissible on [−1,1] by parity conjugation and convexity. Averaging conjugation by early parity on the density matrix ρ(t) leaves all tested effects unchanged and makes the result even in t. Its derivative at zero vanishes.

For completeness diagonalize H with eigenvalues λ_i, and vary the diagonal occupations in that basis. The quasifree density is polynomial in covariance entries by Wick and the spanning normally ordered monomials, affine in each diagonal variable separately. The mixed partial in two distinct diagonal variables has trace norm four at each admissible point. Indeed order these modes first. The derivative density is the tensor product of two copies of |1〉〈1|−|0〉〈0| with the quasifree restriction to the remaining modes. To check this, a normally ordered moment contributes only if both occupations occur on both sides of its Wick determinant. Expansion in the two diagonal entries then leaves precisely the complementary minor with the reordering sign, equivalently removing the two even number factors after bringing them forward. This argument uses formal polynomial coefficients, not individual admissibility of arbitrary diagonal shifts at the boundary.

Thus ||ρ''(t)||₁≤4 Σ_{i≠j}|λ_i λ_j|≤4||H||₁². Taylor integration after parity averaging, followed by half trace distance, gives at most ||H||₁²=4||C||₁². The removed first-order term would in general be measurable by coherent exchange across the cut.

## APR2 · PROVED · A uniform positive-temperature bound

In RFM1 units put β=ℏ/(k_B Θ) in seconds. Suppose the supports lie at least a>0 on either side of the cut, with gap G=2a. They need not be reflected. The thermal cross kernel in RFM1 factors, up to phase and reflection, as compression of the positive Hankel operator on distances [a,∞). Its trace norm is bounded by

    ∫_a^∞ k(2x) dx = log(coth(πa/β))/(4π).

Indeed the exponential series consists of positive rank-one operators whose trace sum is this integral by monotone convergence. Compression on different left and right subspaces cannot increase trace norm. Consequently replacing the two halves independently costs at most

    [log(coth(πG/(2β)))/(2π)]²

in total variation for the entire locally even record, regardless of the number of modes within each half. All charge totals in RFM3 meet the symmetry condition. Fresh number-conserving per-trial analyzers with independent gauge-invariant auxiliaries do also, since changing input parity can be extended to a total local parity without changing the ancillas or count effects. A persistent physical loader bridging the cut is outside this conclusion.

The exponent cannot be improved uniformly for the product of the actual marginal states. Use one normalized constant pulse on each of two length-β intervals at gap G. The leading positive term of k gives cross amplitude at least exp(−πG/β)(1−exp(−π))²/π² by direct integration. The two occupation probabilities have covariance minus its squared modulus. For two bits with fixed margins the four probability differences from independence have equal absolute value, giving total variation twice that modulus squared. Thus the large-gap order is exp(−2πG/β). This is a separate pair of test modes, not a lower bound for all pulse shapes.

## APR3 · NUMERICAL · Scale of the distinction

With u=exp(−πG/β), expand log((1+u)/(1−u))≤2u/(1−u²). The [rational check](checks/gaps.py) uses a positive exponential sum and π>3.14. At gap 2β the bound across one cut is below 0.000000356 even for arbitrarily many reflected windows on each side. At gap 4β between every adjacent trial, split off one trial at a time and telescope by triangle inequality. For 20000 trials the [receipt](experiments/gaps.txt) bounds variation from a fully independent per-trial reference below 0.000000025. Marginal restrictions remain quasifree at every split. The emulator needs local preparations from SAT1, not a shared random record. This concerns the added gap schedule at positive temperature. The exact RFM3 rank can still be 3^10000. Neither the zero-temperature limit nor touching apertures follow from this estimate.

Next test whether a schedule with no added thermal gap can expose a robust distinction from a small sequential memory.
