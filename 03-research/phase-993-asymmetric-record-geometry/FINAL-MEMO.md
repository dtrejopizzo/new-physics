# CLOSED · What a classical record must distinguish

## Record check

[992](../phase-992-blind-report-calibration/) learns a scalar per tag. [991](../phase-991-noisy-pole-record/) has isotropic posterior contrasts. Here we learn the mixing axes and compare records matched in both accuracy and mutual information. [Design](DESIGN.md), [sources](bibliography/). The number-dependent counterexample was added after the independent-channel analysis.

## ARG1 · PROVED · Bounds for an unknown finite channel

Use NPR1 with three fixed distinct poles 1, 3/2, 2, independent uniform selection per trial, the same two unmodified targets, real rows and arbitrary allowed initial memory. The report Y has fixed finite alphabet and an unknown time-independent conditional law given J, permitted to depend on N. Conditional on J and past history the report is independent of the physical trial, including the input and memory. Charge every pilot and blank. Let p_y be report mass, π_y its posterior column vector on poles, and F have rows √p_y π_y^T, zero at zero mass. Put

    s = smallest singular value of F on the three input coordinates,
    d_ij = ||F(e_i−e_j)||₂ / √2,     d = min_(i<j) d_ij.

Equivalently s² is the least eigenvalue of E[π π^T]. Its constant direction has eigenvalue 1/3 and is maximal by conditional Jensen. Let α be 1/2 for occupation and min(1,1/p)/2 for imaginary coherence at background exp(−c x^p). In logarithmic risk exponents, one protocol independent of the unknown channel achieves at least

    α log(1+N s²)/log N − o(1),

while even knowing the channel cannot exceed

    α log(1+N d²)/log N + o(1).

These are bounds at each channel sequence for worst expected absolute error over sources and allowed initial modes. They match if s and d have the same scale up to subpolynomial factors, including every fixed full-rank channel and every channel with a merged pair. No necessity of full rank for arbitrary rank-two channels is asserted.

## ARG2 · PROVED · A physical calibration bank for all axes

With a real nonzero smooth interior bump φ, choose the same small output row κ∏_j(r_j−∂)φ throughout calibration. It meets the response caps after fixed scaling. At pole i the exact effective input row is

    w_i = κ(r_i+∂) ∏_(j≠i)(r_j−∂)φ

by [TNR2](../phase-989-transient-null-rows/FINAL-MEMO.md), with no residual memory. Its Fourier modulus does not depend on i so the blank click mean b is common and known. On the band these three vectors are linearly independent: cancel the nonzero pulse transform almost everywhere, continue the polynomial identity and evaluate at each s=r_i, where s denotes the derivative variable. Only term i remains. Thus for each i prepare a normalized band pilot orthogonal to the other two rows with nonzero overlap with w_i. The click excess is a known positive constant c_i at i and zero otherwise. This uses calibrated complex source preparation. Constants need not be uniform if the pole spacing shrinks.

Allocate a fixed positive fraction of N to each pilot leaving a fixed fraction for signals. For pilot i the conditional mean given report y equals b+c_i π_yi. Estimate π_yi by subtracting b and dividing by c_i in each cell, clipping to [0,1] (use zero on empty cells). Estimate p_y by its relative frequency in the first pilot block. Denote these estimates by hats and use them to construct F̂. With failure probability O(N^(−3)),

    ||√p̂−√p||₂ + ||F̂−F|| ≤ C √(log N/N) =: τ.

Indeed binomial concentration controls square roots as in BRC3. At masses larger than a sufficiently large multiple of log N/N all three counts are at least half their expectations and conditional fluctuations cost O(√(log N/(N p_y))) by bounded concentration. Smaller cells cost O(τ) after square-root weighting even for an arbitrary clipped estimate. Fixed alphabet size suffices. No minimum report mass is needed.

## ARG3 · PROVED · A decoder stable to estimated mixing axes

If the estimated smallest singular value ŝ is below 4τ use a bounded default. Otherwise put v_j=F̂(F̂^T F̂)^(−1)e_j and use report weights

    w_j(y)=v_j(y)/max(√p̂_y,τ).

The norm of v_j is at most 1/ŝ. On the good event the vector of ratios √p_y/max(√p̂_y,τ) is bounded by two. Furthermore the matrix with rows p_y π_y^T/max(√p̂_y,τ) differs from F by O(τ): multiply the ratio error by √p_y and use the square-root bound. Hence the conditional weighted mean of any bounded count differs from the intended conditional pole mean by O(τ/ŝ), and its second moment is O(1/ŝ²). This uses row choices independent of the current report and the report independence assumption. The two unwanted pole means may change arbitrarily with history.

Along subsequences with N s² polynomially growing, ŝ/s tends to one on the good event. Use the TNR4 lists and the nominal order based on N ŝ² as in NPR2. The decoded sampling noise and bias cost O(τ/ŝ) before polynomial probe factors. The setting span is fixed. Martingale centering and the same sign-definite reference estimate give the first bound of ARG1, clipping only the final result. The remaining zero-exponent subsequences require only bounded loss. Pilot counts and missed trials are included.

## ARG4 · PROVED · Pair contrast converse

Choose a least distinguished pair i,j and let k be the remaining pole. Write T_r(z)=(r−z)/(r+z). Set z=r_k. There is a real w between r_i and r_j satisfying

    T_(r_i)(z) T_(r_i)(w) + T_(r_j)(z) T_(r_j)(w) = 0

when k is outside the pair interval, by the opposite endpoint signs. When k lies inside the interval the previous sign argument fails. Instead the left side at w=z is strictly positive; its values at zero and at positive infinity are opposite unless the two coefficients sum to zero. In that exceptional case take w=0. Otherwise continuity supplies a finite nonnegative root distinct from z. All constants can be fixed over three pair choices. Thus the three products are a nonzero multiple of e_i−e_j, including the vanishing term at k.

Use the NPR3 rational representatives at z,w. Their common unfiltered symmetric exponential kernel pairs nontrivially with occupation, and the antisymmetric difference divided by w−z pairs nontrivially with the ordered imaginary target. On each setting the leading kernel acquires just its product above. In the stationary adverse realization conditional averaging multiplies the common response by a scalar of second moment O(d²), even if rows are chosen after the report. The compact set of evaluation points includes zero without difficulty in the Taylor and wedge bounds.

For clarity, along a subsequence with t=lim log(1+Nd²)/(2 log N), use the NPR5 single-particle signed perturbation scaled by N^(−t−ε) for occupation, p≤1 or t=0. Its per-shot squared Hellinger cost is at most N^(−2t−2ε+o(1))d²+O(N^(−4)). For imaginary coherence with p>1 and t>0 use the common NPR4 sea synthesis of degree l=ceil(t log N/log log N), cutoff (6 log N/c)^(1/p) and cost B N^o(1), B=(2+cutoff)^l. Correct the pair block before propagation as in NPR5 and scale by N^(−ε)/B. The common residual is essential: after conditioning, the per-shot cost is bounded by N^(−2ε+o(1)) d²/(l!)² + O(N^(−3)). Both products with N vanish. Conditional affinity and the two target gaps give the second bound in ARG1 as ε decreases to zero. Pilots have identical laws under the alternatives.

## ARG5 · PROVED · Equal accuracy and equal mutual information, different exponents

Let a report name one index K and state truthfully whether J=K. Compare K fixed at 0 with K chosen independently uniformly and included in the record. In both cases the posterior is a vertex with probability 1/3 and uniform on a pair otherwise. Both have optimal label accuracy 2/3, mutual information log₂ 3−2/3 bits and the same distribution of posterior entropy and squared norm. Yet the fixed test merges 1 and 2, giving exponent zero. The randomized test has posterior second moment eigenvalues 1/3, 1/6, 1/6 by symmetry and trace 2/3, so the full exponent is achieved.

More generally choose K uniformly with probability f and otherwise set K=0. Its posterior moment is (1−f) times the fixed matrix plus f times the symmetric one. The contrast e_1−e_2 has eigenvalue f/6, the least possible by positivity. Thus s²=d²=f/6 exactly and the exponent is α log(1+N f)/log N up to o(1). Every value of f preserves both scalar metrics. Randomizing the question, with its identity retained, is a resource here.

## ARG6 · NO-GO · Correlated error can defeat a full-rank marginal channel

Let the source inject vacuum or exactly one electron with equal probability, independently of J. On vacuum report J correctly, on an electron report an independent uniform label. This can use a classical preparation flag. Compare to independent uniform replacement with genuine fraction 1/2. The signal marginal confusion matrices agree and have full rank. Even if the correlated rule is disclosed, all signal dependence in the first experiment is carried by the unlabelled one-electron branch. The independent experiment has full exponent by ARG1. This comparison concerns the signal channel, not equality of pilot statistics between the two experiments.

To enforce exactly one electron in the varying branch use the common hidden kernel of NPR3, whose setting coefficients sum to zero. Use the uncorrected one-body signed cross block X with trace cost exp(O(m)), m=ceil(6 log N/log log N). Instead of vacuum correction subtract tr(X) times a unit band projector whose wave is negligible on I under all three settings and the identity. Such a vector exists by imposing zero moments through m after each of the four multipliers, finitely many linear constraints in an infinite-dimensional band. The exponential remainder bounds all four local norms by exp(O(m))/m!. This correction leaves the target gap nonzero before scaling. Split the traceless block after scaling by exp(−C m) for sufficiently large C, padding both positive and negative parts to trace one with the same band projector. These are one-electron density operators. The single and pair differences averaged over settings are factorially small by linearity of the sea cross term, uniformly over conditional rows. Vacuum and pilot laws agree across source alternatives. Adaptive transcript variation vanishes while the target gap is exp(−O(m)), excluding a positive exponent. This is an obstruction from source-dependent reporting, not a witness of quantum contextuality.

## Next dependency

The remaining independent-channel gap concerns rank two without a merged pair, or a small singular direction not parallel to any pair difference. Test whether a common transfer-zero construction realizes arbitrary posterior null contrasts. No hardware or priority conclusion. Independent review pending.

## ARG7 · NUMERICAL · Exact controls

[Script](checks/geometry.py) and [receipt](experiments/geometry.txt) check the full posterior eigenbasis and accuracy at four rational mixtures. These finite controls do not establish the spectral exponent.
