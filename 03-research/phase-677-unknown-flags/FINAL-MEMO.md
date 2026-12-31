# CLOSED · Full flag simplex and predictable faults

## Record check

[676-1](../phase-676-finite-ball/FINAL-MEMO.md) left flag weights and dependent faults open. Reuse the waiting rule of [671](../phase-671-collective-extraction/FINAL-MEMO.md), not its response calculation. [Search limits](bibliography/README.md). The unequal weights, shrinkage and stress grid were selected during analysis. [Checks](checks/flags.py), [receipt](experiments/flags.txt) cover constants and sample recurrence prefixes. A preliminary arithmetic bound omitted the interaction of empirical frequency error and the quadratic term. The certificate below includes it explicitly.

## UFL1 · PROVED · Full-density target

Use FBR1's two independent internal parameter balls of radius r=.15. Draw iid flagged inputs with arbitrary fixed probabilities p₀=p and p₁=1−p. Estimate both the masses and the unnormalized vectors y_i=p_i x_i. The density blocks are (p_i I + Σ_j y_ij P_j)/8. Sixteen times squared HS error equals twice the sum of squared mass and vector errors over both labels. The physical domain p_i≥0, Σ p_i=1, ‖y_i‖≤r p_i is convex and closed. Projecting in these coordinates contracts loss. At an absent label only the zero block is estimated.

The separate minimax risk is at least L=43245/5969246 by restricting to p=1/2 and granting that information to the receiver. Orthogonal projection onto that submodel can only help there, so [FBR1](../phase-676-finite-ball/FINAL-MEMO.md) applies without any estimator restriction.

## UFL2 · PROVED · Schedule and estimator

Use N=96768 live arrivals in 42 frames of B=2304, then one drain frame. Keep one pending register. Match identical labels, read the older singleton on a mismatch and keep the newer input. Flush an unmatched singleton at each frame end. For label probability p_i the chance q of waiting with that label updates to p_i(1−q) from zero. Its sum over any prefix of pre-arrival probabilities is at most prefix length times p_i/(1+p_i), by the alternating geometric series including the p_i=1 endpoint. Thus with u=p(1−p) the expected fraction of arrivals measured singly is at most

    3u/(2+u)+1/B ≤ 3u/2+1/B,

since mismatches have probability summed over waiting labels times the opposite arrival probability. Each frame adds at most one flush.

Use the FBR2 randomized score S on each completed group with a fresh independent rotation, reporting in the original coordinates. Put t=.81. Estimate p_i by its frequency f_i. Estimate y_i before projection by t/N times the sum of 6S per matching pair and 9S per singleton of label i. No inverse empirical frequency is needed. Store 12 times the sums of 2S and 3S respectively and multiply by t/(4N) in the decoder. Each coordinate uses at most 36 units per arrival, including at most 48 per pair. The integer grid follows from the Hoggar and wedge reductions and signed Pauli permutations. Two alternating buffers each hold 126 signed 18-bit integers and one 12-bit label count, or 2280 bits. This fits the binary frame clock. Allow one waiting flag with empty state, a predetermined public rotation tape indexed by completion and space for a final singleton read. The timing presumes the joint circuit and any frame-end read fit a slot.

## UFL3 · CONDITIONAL · A history-dependent risk bound

Condition on the complete flag string. At each group completion require the ideal FBR2 experiment except for a conditional probability ≤a of an arbitrary faulty POVM in the rotated frame. The law can depend on previous records and the flag path, with current random rotation independent of that choice. Inputs must remain fresh products conditional on the labels, with no unmodeled quantum correlations across groups. This permits classical feedback and time-dependent fault probabilities, but a marginal error rate alone is insufficient. The private rotation can be chosen at completion under ideal waiting storage. A storage error must itself meet the rotated-frame assumption to be included.

Decompose each weighted score into its ideal conditional mean, a centered innovation relative to the actual conditional mean, and the difference of those means. By FBR2 a singleton ideal weighted mean is x_i, and a pair gives 2x_i plus 6 times the traceless Pauli vector of A_i² divided by 90. Thus the summed ideal term divided by N for label i equals f_i(x_i+e_i), with ‖e_i‖≤c r, c=.4/30, deterministically given the flag string.

Let d=1−t+tc. For each label the squared ideal vector error before projection is at most

    r²[(tf_i−p_i)² + 2tc f_i |tf_i−p_i| + (tc f_i)²].

Use |tf_i−p_i|≤(1−t)p_i+t|f_i−p_i|, E f_i=p_i, Var f_i=u/N and E|f_i−p_i|≤1/(2√N). Summing with loss factor two gives at most

    2r²d²(1−2u) + r²/N + 4r²t/(30·300).

Indeed the variance contribution is 4r²t²(1+c²)u/N≤r²/N and √N>300. The label loss adds 4u/N≤1/N.

The centered innovations are orthogonal across groups and to the ideal errors conditional on flags. Weighted second moments per arrival are at most 567 for singletons and v=18(21+r²+7a) for pairs, from the squared norms in FBR2. For the grid a≤.01, v<567. Therefore the mean squared loss excluding the conditional mean shifts is bounded by

    H(u)=2r²d²(1−2u)+(1+r²)/N+4r²t/(30·300)
         + (2t²/N)[v+(567−v)(3u/2+1/B)].

This affine bound is maximized at 0 or 1/4.

The conditional mean shift per arrival has norm ≤2.45ar. Indeed for a singleton use 9·2/9 times ar, and for a pair use 3[7/9+.4(2/27+1/90)]ar by the linear and quadratic coefficient bounds of FBR2. No centering of this shift is assumed. The triangle inequality in mean square, including the loss factor two, gives final uniform risk at most

    (√max{H(0),H(1/4)} + 1.42·2.45 t a r)².

[The receipt](experiments/flags.txt) rounds the square root upwards by rational bisection. Ratios to L are below .9687 at zero, .9786 at .001, and .9886 at .002. At .01 the bound exceeds one. This last result is a failed certificate, not a reverse separation. These are finite worst-case comparisons with arbitrary separate estimators on 99072 slots. They are not uniform pointwise comparisons.

## OPEN

The source remains iid across arrivals, with exact internal flags and a trusted rotation mechanism. Unheralded changes of label, coherent waiting errors before the private rotation, and correlated electronic sources need distinct tests. No hardware or novelty verdict follows.
