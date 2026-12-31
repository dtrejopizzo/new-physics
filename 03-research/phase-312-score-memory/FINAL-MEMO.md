# CLOSED · A three-score criterion for one classical bit

## Record check

[311-1](../phase-311-passive-bits/FINAL-MEMO.md) reopens for a structural criterion at a regular point. [Search](bibliography/). Priority OPEN. The unrestricted noncommuting qubit case remains a separate open extension.

## SCM1 · PROVED · Exact classical classification

Fix an iid finite raw report law pθ of full support differentiable at a specified parameter, with vector score s(x)=∇log pθ(x). Each slot receives a report, emits one immediate binary message and retains one private classical bit. Public message history, time dependence and parameter-independent seeds are free. No other private state persists. A protocol may be designed at the reference point but is held fixed under differentiation. Full rate means that the Fisher matrix of n messages divided by n converges to the raw one-copy matrix, including along arbitrarily chosen horizon-dependent designs.

Full rate is attainable exactly when the distinct score vectors number at most two, or are three equally spaced points on a line. In the latter case the total matrix loss is at most vvᵀ/4 for every n, where v is the step vector. With no private memory the criterion is at most two points.

**Proof.** The transcript score is the conditional expectation of the summed raw scores by differentiating the finite law. Hence loss is expected conditional covariance. Two values can be sent directly. For three values write s=m+vX with X in {−1,0,1}. Use the [EBT1 carry](../phase-308-equal-bits/FINAL-MEMO.md) so ΣX=ΣY+R for emitted signs Y and terminal residual R in {0,1}. The only uncertain part of the score is vR.

For necessity select three reports with scores not in arithmetic progression under any ordering. Such a triple exists whenever the criterion fails: a generic linear projection separates all distinct points and avoids each nonzero midpoint difference, and among four ordered scalars the two smallest and at least one of the two largest fail the test. Work in such a fixed scalar direction. Let A be the three projected scores, p the smallest of their report probabilities and δ the minimum spacing of distinct values in A+A. For distinct a,b in A, the union (a+A)∪(b+A) has at least five points: two overlaps would repeat a nonzero difference and force an arithmetic progression.

Give the decoder every private seed and the retained bit at every two-slot boundary. Conditional on these seeds and the past the starting bit is fixed. Two selected reports must share the first message. After those two possible first scores and each of the three second reports, only four combinations of second message and ending bit are available. At least two different sums therefore collide. Each corresponding path has probability at least p². Fitting any common score to them incurs mean square at least p²δ²/2. The augmented transcript factors into conditional block experiments because a starting bit and public past determine the next rule and the raw draws are fresh. Conditional scores are orthogonal across blocks. Even with the extra disclosures total directional loss is at least floor(n/2)p²δ²/2. Without a bit, two of any three distinct scores collide every step. Revealing seeds is legitimate because their law has zero score. This proves both converses.

[Check](checks/score.py) illustrates the combinatorics and tests the carry for short words. The [receipt](experiments/score.txt) prints a weaker illustrative floor p²δ²/16. The proof is not a finite enumeration.

## SCM2 · PROVED · Where the electron model lies

At θ=0 for the two bright reports of [MPR2](../phase-310-matched-reads/FINAL-MEMO.md), r>0 and known independent .1 flips, discordant probabilities are both d with derivatives ±k, while both concordant derivatives vanish. Thus the raw slope score is exactly (k/d) times the reported bit difference. The carry loses at most (k/d)²/4 Fisher information in total. Every immediate public-history compressor of that fixed experiment loses a positive amount per slot. This is a local statement distinct from PBR3's finite global risk.

Now also vary the intercept of the band occupation near 1/2. At zero slope the covariance scales with this intercept, so the derivative of the 11 probability in the intercept is .16S+2.56r ab>0, while that of 00 is −1.44S+2.56r ab<0 since a,b≤1/(2π). The two concordant scores are therefore distinct and both have zero slope component. Together with the opposite discordant slopes there are four different score vectors. A single private classical bit necessarily loses a positive rate in some direction for simultaneous estimation. This does not preclude larger memories or changing the raw measurement.

## SCM3 · PROVED · An obstruction for uniformly conditioned quantum memory

Allow a private qubit updated by arbitrary parameter-independent instruments controlled by the raw report and public history. Assume that at the reference point **each nonzero eigenvalue of the conditional memory state is at least μ>0**, uniformly over positive histories, slots and horizons. Rank-one states are allowed. Assume a fixed parameter-independent initial memory. A violating score triple forces a positive rate loss under this hypothesis. The sufficient protocol is classical and its conditional probabilities need not be uniformly bounded for arbitrary laws. For example consider the arithmetic carry. A sign + occurs from residual zero only on X=1, resetting to zero, and from residual one on X=0 or 1. The posterior probability of residual one may approach zero. Thus the conditioning hypothesis is imposed on the **converse only**. Full rate is attainable in the union of the classical protocols and the conditioned qubit class.

**Proof of the converse.** Work along the scalar direction in SCM1. For a normalized conditional state ρ write L for the Hermitian solution of ρ'=(ρL+Lρ)/2 on its support. Support at a fixed finite history is locally constant: unnormalized states are positive sums over raw paths of fixed matrices with strictly positive weights. The solution exists by division by eigenvalue half-sums. Its information is tr ρL². On a classical branch the joint logarithmic derivative adds the branch log probability derivative to L. Thus total information splits into public Fisher information plus mean conditional memory information. Appending an independent raw report adds its Fisher information, with derivative block L+s(x). The initial information is zero.

At one node let σ be the augmented input including the fresh report, A its logarithmic derivative, and B the output logarithmic derivative including the emitted bit and conditional memory. Let V be the isometry for the update, with the output bit copied to a discarded register to enforce classicality. Such an isometry is obtained by stacking Kraus maps with their labels. Suppress identity factors. The local loss equals

    ||(BV−VA)√σ||²_HS.

Indeed expansion gives the two information terms and the real cross term is tr B times the output derivative, meaning tr(B ρ_out'), equal to the output information. Losses telescope with node probabilities by the preceding splitting. All spectra below are restricted to supports, since the isometry maps input support into output support tensored with the discarded space.

Fix any unit L-eigenvector with eigenvalue l. For each selected raw x the squared intertwining error on that input vector is bounded by the node loss divided by μp, since σ dominates μp on that report support. Select an emitted bit branch of squared output norm at least 1/2 for each x. Two choices a,b share a branch of probability at least μp/2. For both choices that branch's B spectrum comes within √(2 loss/(μp)) of l+a and l+b respectively. At the next slot, for each of those eigenvalues and each of the three reports, the next output spectrum must come within √(child loss/(μp)) of the corresponding shifted eigenvalue. Here include the first branch's scalar log derivative on both sides of the child update, which cancels in the residual. There are at most four final eigenvalues in that branch.

If the combined two-step loss at the original node were below μ²p²δ²/100, the selected child loss would be below 2 times this threshold divided by μp. The sum of both distance errors would be at most 2√2 δ/10 < δ/2. Five separated sums could not fit four eigenvalues. Therefore each pair costs at least μ²p²δ²/100, even counting the final quantum state as accessible. No commutativity was assumed in this converse.

## OPEN

Can a genuinely quantum encoder use increasingly ill-conditioned conditional states to evade the obstruction? Measuring a memory in its derivative eigenbasis after every step cannot be assumed harmless for future control. The proof above does not identify qubit memory with a classical hidden bit.
