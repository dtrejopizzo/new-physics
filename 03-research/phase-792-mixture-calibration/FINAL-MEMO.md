# CLOSED · Positive mixture calibration without a total noise order

## Record check

[791](../phase-791-ordered-reset/FINAL-MEMO.md) ORS2 uses the largest eligible scalar reset. Distinct rail strengths destroy that total order. Use [790](../phase-790-clock-transfer/FINAL-MEMO.md) CKT1–4, [789](../phase-789-finite-control-synthesis/FINAL-MEMO.md) FCS2 and [788](../phase-788-adaptive-harmonic-readout/FINAL-MEMO.md) AHR3. [Search limits](bibliography/README.md), [algebra check](checks/design.py), [receipt](experiments/design.txt). The branching design and extension to correlated reset subsets were developed in analysis. No priority or hardware claim.

## MIX1 · PROVED · A finite calibration lemma

Let Q be any finite collection of rows q in [0,1]^m, with unknown mixture w on m labels. The modeled yes probability is p(q)=q·w. Each chosen row supplies fresh Bernoulli trials with actual probability p₀(q). Let δ=1/N. Suppose for some K≥1, uniformly over Q,

    |√p₀(q)−√p(q)| ≤ K√δ,

and all empirical frequencies used below satisfy the same root error bound relative to p₀. The design does not know K or w. With a number of batches depending only on m it returns a fitted simplex vector w' such that

    sup_Q |√(q·w')−√p₀(q)| ≤ C_m (1+K)^a_m √δ

for finite constants depending only on m. Batch here means repeated trials of one selected row. This is a deterministic implication conditional on the error bounds. Positivity is essential to this proof.

Write P=p+δ. For each measured row, Y=empirical frequency + δ satisfies P/L≤Y≤LP with L=2+8K² by squaring the two root comparisons. We first construct candidate scale functions. Start with H=δ and all coordinates remaining. At a node write M(q)=max of q_i over remaining indices. If none is positive anywhere, stop. Otherwise measure a row u minimizing H(u)/M(u) among M>0. For every remaining i with u_i>0 create a child removing i and adding Y(u) q_i/u_i to H(q). Execute all children. Repeated rows may be measured again.

There exists a leaf on which H and P are uniformly comparable within factors polynomial in L for fixed m. To prove this, follow one branch for analysis only. Maintain H≤C P and P≤C H+sum_remaining w_i q_i with C initially one. If P(u)≤2C H(u), remove an index attaining M(u). The added term is at most 2CL H(q) by minimality and at least w_i q_i/L since P(u)≥w_i u_i. Otherwise a remaining term w_i u_i is at least P(u)/(2m). Choose that child. Its addition is at most 2mL P(q) and again at least w_i q_i/L. In both cases the invariants persist, for example with C replaced by C(1+2CL)+2mL+L. At a leaf all remaining terms vanish. No knowledge of the good path is required.

At each leaf form normalized rows q/√H(q). In their real span select a basis maximizing absolute volume and measure those original rows. Zero rank requires no measurements. Every normalized row is a linear combination with coefficients bounded by one in modulus by replacing each basis row in the determinant. Fit one simplex vector minimizing maximum absolute root discrepancy against all measured frequencies. A minimizer exists by compactness. A fit within √δ of the infimum also suffices. The true w is a competitor, so fitted and true modeled square roots differ by at most (4K+1)√δ on the measured rows. Multiplying by their sum gives absolute probability error ≤C(K)√(δP) there, with C(K) polynomial.

Use the basis of the good leaf. Dividing those errors by √H and expanding any normalized row gives |q·(w'−w)|≤C_m(K)√(δP(q)). When p≥δ divide by √p to bound the root error. When p<δ both probabilities are O_m(poly(K)δ). This proves the assertion by adding model error. The number of queried batches is bounded by

    D_m = sum_{i=1}^m m!/i! + m m!,

since nodes at depth j correspond to distinct ordered lists of j indices and the number of leaves is at most m! by extending each terminal list to full permutations.

## MIX2 · PROVED · Mean square control for adaptive batches

For n Bernoulli observations of mean p, either one-sided deviation of the empirical square root by t has probability at most exp(−nt²). Indeed the exponential Markov bound at a frequency threshold a optimizes at exp(λ)=a(1−p)/(p(1−a)), yielding exp(−n D(a||p)) with binary relative entropy. Endpoints follow by limits. Jensen for log gives D≥−2 log(sum √(a_i p_i))≥sum(√a_i−√p_i)² on the two cells. This proves the bound, including deterministic probabilities.

Conditional on preceding batches this applies to each selected row. Spend a fixed fraction of N equally over at most D_m batches. For N large enough relative to D_m the maximum empirical root error times √N has bounded moments of every fixed order by a union bound and integration of the exponential tail. No dependence on |Q| occurs. If the initial uniform model error times √N has the same moment property, MIX1 gives expected squared supremum root error O_m(1/N). This moment argument matters because the scale floor δ itself is below many of the estimation errors.

## MIX3 · PROVED · Distinct and correlated rail resets

Use the four-slot assumptions of ORS1 except that each trial draws a reset subset R from an unknown stationary distribution on all 16 subsets, independently of clocks, input, false mask, controls and other attempts. Replace true rails in R by independent maximally mixed bits. Equivalently reset those reported positions after false filling because false bits are already mixed and uncorrelated. Independent unknown per-slot rates are included. No reset labels are observed. Coherent or source-dependent errors are not covered.

The unknown clock and mask fit of CKT4 uses two groups of floor(N/5) attempts. Its distance bound holds simultaneously for every fixed reset subset since the same conditional channel acts after the clock coupling. The common root error times √N has bounded moments of all fixed orders by applying MIX2 to each of the two histograms' finitely many cells, then CKT4's deterministic inequalities. The fitted survival can be computed to root-histogram tolerance 1/√N. In particular the same bound controls the difference between actual probabilities in square-root coordinates and mixtures of the modeled subset responses with the true weights. This follows by retaining the common subset label in a purification. It holds for every program, phase and measurement even though the pilots determine the model.

Use the FCS2 finite library with root mesh error ≤1/√N. Build a finite test collection as follows. In the downstream dimension d take a 1/√N Euclidean net of unit vectors in each allowed flag block, and rank-one yes effects on those vectors. Use a 1/√N angular net of phase directions and include both antipodes. Each row is the 16 predicted yes probabilities with the reset subset fixed in turn. Each row can be measured on equal-endpoint inputs using the prescribed phase shifts and common twirling of HIN2. Retain the physical test label even if two modeled rows coincide. Use at most floor(N/4) additional attempts for MIX1–2. This is a theoretical finite design assuming forward evaluation and exact optimization, not a numerical execution of the control mesh.

At any direction and unit vector the root probability error is bounded by its net value plus O(1/√N). For vector changes this follows from | ||√ρ v||−||√ρ u|| |≤||v−u||. For phase changes use the HIN2 scalar square-root derivative bound, valid at zero cells by continuity. A finite spectral partition inside each block can be refined to rank-one projections, increasing directional energy. By the FCS1 scalar Lipschitz formula on antipodal probabilities and summing over at most d projections, the modeled and actual root scores of all library programs differ by a common random Z with E Z²≤C_(d,m,κ)/N. This bound does not require eigenvalue separation.

Choose a program within 1/√N of the largest fitted root score. Its actual root score is ≥√B−2Z−2/√N for the true continuous optimum B from HIN2. As in CKT4, except with probability O(1/(NB)) a program retaining at least B/4 is selected for NB≥64. Use floor(N/3) fresh attempts for AHR3 on this program. The allocations sum to less than N. With the bounded-diameter fallback at small budgets the continuum squared quotient risk has order

    min(1, (NB)^(−2β/(2β+1)) + 1/(NB h²)).

The lower bound is the known-parameter HIN2 converse. Constants can depend on m, dimension, the visibility bound κ and regularity. They do not depend on survival, reset strengths, spectral floors or library cardinality. This establishes adaptation in statistical order without a total degradation order, using no polarized source beyond the earlier equal-endpoint and vacuum pilots.

## Limits and next decision

The crude D₁₆ bound is 370715887873217 batches before repetitions. It is an upper construction, not a lower bound. It gives no useful guarantee at 100000 trials. The check exercises good-path scale comparisons and determinant replacement on rational examples, not the full tree, forward simulator or risk theorem. Next seek a nonbranching calibration design or a resource obstruction exploiting the fact that the 16 coordinates are subsets of four rail resets.
