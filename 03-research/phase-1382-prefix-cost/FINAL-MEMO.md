# CLOSED · A logarithmic cost of additive accounting
## Record check
[Search limits](bibliography/). DERIVED. The target is the proof method in [UC1381C](../phase-1381-unwarned-checkpoints/FINAL-MEMO.md), not the optimal instrument.

## PC1382A · PROVED · Exact relaxed price
Let n≥2, p=1/n and L be the n by n lower triangle of ones. For real probe rows A (unit pointer noise), and prefix decoder rows D, consider the absolute charge

C = ||A||_F² + p(||D||_F² + ||L−DA||_F²).

The first term prices opposite-axis rotation, the others independent readout noise and missed unit-variance spin coefficients. This defines a proxy. Arbitrary overlapping quantum readings need not have independent innovations. For causal probes issued by time n, weighting each issued row by survival and each prefix by its first-cut probability changes costs by factors between 1/4 and 1 for gaps 1 through n including a hypothetical final gap, since (1−1/n)^(n−1)≥1/4. With a planned final readout use only the first n−1 rows and columns for a lower bound, with the same p. This concerns a fresh frame up to first reset.

Relax causality and allow arbitrary width. In singular coordinates L=U diag(s) Vᵀ, let d_i be row i of UᵀD and a_i column i of AV. Drop off-diagonal squared residuals. By arithmetic-geometric mean and Cauchy the price is at least the sum over i of

min_x [2√p |x| + p(s_i−x)²].

The minimizer is x_i=max(0,s_i−1/√p) by one-sided differentiation. Equality holds by taking d_i and a_i along coordinate i with lengths p^(−1/4)√x_i and p^(1/4)√x_i respectively. Thus the exact charge per singular value is ps² below threshold and 2√p s−1 above. Zero probes cost p n(n+1)/2. Exact reconstruction instead costs 2√p Σs_i in the relaxation.

## PC1382B · PROVED · Causal order
For size m=n or n−1 the singular values are 1/[2 sin((2i−1)π/(4m+2))], i=1,...,m. Indeed the inverse triangle is first difference with zero left boundary. Its transpose times itself has diagonal 2 except final 1 and off-diagonal −1. Sine vectors sin(jθ) satisfy the recurrence with eigenvalue 2−2cos θ and right condition sin((m+1)θ)=sin(mθ), giving m distinct angles (2i−1)π/(2m+1). Hence s_i≥m/(π i). For i≤floor(m/(π√n)) the optimized price is at least s_i/√n. Summing and comparing the harmonic sum to its integral forces Ω(√n log n) even allowing arbitrary bias and noncausal factorization.

Conversely let B be the next power of two at least √n. At each multiple t of B issue a row on the last lowbit(t) sites with coefficient n^(−1/4), where lowbit is the largest dividing power of two. Decode each prefix by the disjoint binary cover in UC1381B with coefficient n^(1/4) per retained row. At each size total support is at most n, and each prefix uses at most one row of that size. Thus each level costs at most 2√n and the omitted tail costs at most pnB. This is causal and matches the lower order. With identical schedules on both axes these three terms bound the per-direction first-cut charges by UC1381C, since each omitted site costs one, retained readings are disjoint within each decoder and variance is √n. A planned terminal adds at most √n. [Checks](checks/) test finite covers only.

## PC1382C · NO-GO · Interpretation
Dividing by n gives Θ(√p log(1/p)) for the optimized additive proxy. Reweighting alone within this accounting cannot certify a better order. It would be invalid to lower-bound actual loss by every schedule's charge. Repeat a unit-strength probe arbitrarily often on site one, ignoring its outputs. The charge diverges while the deficit is at most n. The optimized physical converse remains OPEN. Next test joint score projections on the full sequence, retaining correlations between overlapping records instead of charging each rotation separately.
