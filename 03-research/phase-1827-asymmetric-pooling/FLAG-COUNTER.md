# Equal local blocks, unequal continuous reconstruction risk

> **2026-12-30 correction** [ED–EG](DISK-RISK.md). Multiply scaled traces by 2/3 to obtain Fisher information. DO and the probability model are unchanged. DP reports scaled trace. DQ uses physical trace in its score, estimator and asymptotic formulas. Its original finite numerical bounds are withdrawn and replaced by EE. Historical replay outputs retain their original units.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DN](SPECTRAL-LIFTS.md), [disk model](../phase-1819-shared-disk/FINAL-MEMO.md). The adaptive extension, δ=1/8 example, prior and block count were selected after the fixed-counter analysis. [Exact arithmetic](checks/flag_counter.py), [output](experiments/flag_counter.txt). Priority OPEN.

## Experiment
Use the two DN projections A (Fourier) and B (shifted sums). Require nδ and ny even and pair i with i+n/2 in zero-based indexing. For each Fourier projection choose equally many even and odd frequency indices. Thus the off-diagonal of each projection within a designated pair is zero by cancellation of the signs. For n=16, δ=1/8 take the first six and first two frequencies respectively.

On each active copy let the two input words be a∧v and c∧g with logical Bloch disk θ=(x,y₂). Use u=(a+c)/√2 and h=(a−c)/√2. Apply independent vacuum loss with η=4/5 and set p=η/2, q=1−p. Each block uses N=5n/4 independent inputs including padding, retains 2N modes, and counts h on two predetermined paired sites. Given both bits choose any **one** normalized retained mode in the v,g families and count its occupation. Allow recorded randomization. All other retained outputs are ignored. A fixed choice gives three compatible counts. Conditional passive switching after the flags gives a single classical record. Compare the same two flag locations in both designs. No dark counts, control costs, extra reference particles or discarded loss outcomes enter the model.

## AP1827DO · PROVED · Fixed readout separation
Each flag F is Bernoulli p independently of θ. Conditional on F the one-body density on v,g has diagonal p and off-diagonal equal up to conjugation to

    −(p/q)(F−p)(x−i y₂).

Indeed the intact off-diagonal η²(x−i y₂)/2 contributes −η²(x−i y₂)/4 jointly with an occupied flag by the opposite overlaps with h. Without conditioning the coherence vanishes. Each joint diagonal for an occupied flag is η²/4. Dividing by p or q gives the formula. All intersite one-body terms vanish by independent number symmetry, even after conditioning. Unflagged sites have one-body matrix pI.

Write b_j,e_j for the v,g amplitudes of the chosen mode. Its conditional occupation probability is affine with intercept p and slope vector of length

    (2p/q) |Σ_{j in pair} (F_j−p) conjugate(b_j)e_j|.

Thus a fixed mode gives center Fisher trace 4(p/q)² Σ |b_j e_j|² by independence. Let L=(1/2+δ)(1−δ). For A the four projected orbitals are orthogonal with squared lengths 1/2+δ and 1−δ by family. The sum is at most L/4 by allocating squared norm between families and then sites. Equality uses an equal superposition of the normalized projections on one site. For B the same rule yields the same first-site contribution and an additional (1/2−δ)²δ²/(4L) on the partner by the within-pair projection entries. Thus even the fixed rule beats A's fixed optimum. This compares the specified readout classes only.

## AP1827DP · PROVED · Exact conditional optimum
Let W be diagonal with entries F_j−p on the two sites. For the four projected partner orbitals the v and g groups are mutually orthogonal because the shift couples only distinct pairs. Let G_v,G_g be their two within-group Gram matrices. By polar decomposition the maximum modulus in the slope formula equals half the largest singular value of

    G_v^(1/2) W G_g^(1/2).

Indeed the two coefficient vectors come from contractions of the two orthogonal mode components, whose norm product is at most one half. Equal norm singular vectors attain the bound. Relative phase steers the slope freely. The optimum trace is the expected squared singular value divided by q². A recorded fair choice of two perpendicular slopes makes the Fisher matrix isotropic at this same trace.

For A the squared singular value is L times the largest squared diagonal entry of W. For B the difference and sum basis gives Gram diagonals (1,a₀) and (1,b₀), where a₀=2δ and b₀=1−2δ. On identical flags the squared singular value is the common squared weight. On mixed flags W in that basis has diagonal (q−p)/2 and off-diagonal ±1/2. The larger squared singular value μ solves

    μ²−Tμ+a₀b₀(pq)²=0,
    T=((q−p)²(1+a₀b₀)+a₀+b₀)/4.

Consequently the optimized traces are

    I_A = L[2p²q²+2pq q²]/q²,
    I_B = [2p²q²+2pq μ]/q².

The first row norm gives μ≥.01+b₀/4>.135. Thus I_B>.50 while I_A≤.45 throughout the stated family. At δ=1/8 the exact check gives I_A=7/16 and .600787<I_B<.600788, over 37.3 percent more center trace. The network with the larger DN residual wins this comparison. Residual size is not an ordering of physical performance.

## AP1827DQ · PROVED · Risk over the full disk
Use m independent blocks, with classical adaptation across blocks allowed and the same flag rule in each. For either design with optimum I, take the isotropic strategy above. Write s for the conditional slope vector and C for the last count. The center score S=s(C−p)/(pq) has expectation Iθ/2 exactly throughout the disk. The estimator 2 mean(S)/I is unbiased. Randomly reverse each slope with equal probabilities and record that sign. Then E||S||²=I everywhere, because the conditional second moment of C−p is pq+(1−2p)s·θ and the linear contribution cancels. Hence worst mean squared Euclidean error is at most 4/(mI).

For any policy in the class use a product prior with one-dimensional density cos²(πt/(2w))/w on [−w,w], 2w²<1. Each potential record probability within a block is affine and nonnegative on the unit disk, so its relative slope has norm at most one. At θ the trace is therefore bounded by I/(1−√2w) even with fixed past history. Scores add conditionally. Integration by parts against the vanishing prior gives expected inner product of estimation error with joint score equal to two. Cauchy gives Bayes risk at least 4/[mI/(1−√2w)+2π²/w²]. Letting w=m^(−1/4) eventually gives the sharp asymptotic minimax constant 4/I.

> **RETRACTED numerical risk calculation, retained for audit only.** **Finite budget with adaptation.** A symmetric prior alone cannot average the reciprocal affine factors after history-dependent choices. For A one can instead use a pointwise two-outcome bound. Conditional Fisher trace is ||s||²/[(p+s·θ)(q−s·θ)]. Put r=||θ||. Since ||s||≤p, the denominator is at least pq−(q−p)pr−p²r². This gives the history-independent inflation f(r)=1/[1−r/3−2r²/3]. For w=1/5 we have r≤2/7. Direct integration of the cosine prior gives E r²=2w²(1/3−2/π²), hence E r<11/100 using π²<10. By convexity f lies below its chord from zero to 2/7, so E f(r)≤1+(f(2/7)−1)(11/100)/(2/7)<25/23. This bounds the prior average after arbitrary classical adaptation. Thus for n=16, m=5000, w=1/5 and π²<10, every such A strategy has worst risk at least 184/132375. The B estimator has worst risk below 800/600787, less than 96 percent of that lower bound. This uses 100000 input copies including padding and 15000 binary counts. It assumes known transmission.

## AP1827DR · PROVED · Local calibration check
With p unknown near .4 freeze the chosen modes at nominal p. At θ=0 all three counts are independent Bernoulli p. The nuisance score is the sum of their centered values divided by pq. Its covariance with S vanishes by conditional centering for the flags and by random slope reversal for the last bit. Thus nuisance Fisher information is 3/(pq) per block and the Schur complement for θ equals the known-p center matrix. The same data estimate p by the grand count mean at the center. This is a local statement, with no uniform unknown-loss risk guarantee.

## Limits
No optimization over other flag locations, additional partner counts or collective decoding is established. In particular these traces are per block and cannot be compared directly to normalized J. The 5/9 problem, device timing, background calibration and the Grand Goal remain open.
