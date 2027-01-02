# How many simultaneous routes suffice?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SA](../phase-2378-slew-ambiguity/LAW.md), [CC](../phase-2377-cycle-coherence/LAW.md). The small-box construction and numerical design were selected after design. Route count, simultaneous copies and total field preparations are different resources.

## HC2379A · CONDITIONAL · Interface
Use CC's simple bipartite cycle of length l, with oriented cycle coefficients c_e=±1 chosen so the single exposed edge has coefficient +1. At each fixed tick use at most k distinct routes with a fixed finite maximum number of fresh binary copies per tick. Each copy has sign mean v cos(θ+ψ_e(t)), ψ_e(t)=(Bα(t))_e+K_e φ as in CP, known 0<v≤1/2. Given offsets and settings, fresh signs are independent. All copies see exactly the same vertex phases at a tick. Allow arbitrary classical choices using past observations. Vertex paths are fixed in advance and δ-Lipschitz per tick. Estimate z=exp(iφ) in squared disk loss. No joint quantum input or extra phase readout.

## HC2379B · PROVED · Half-cycle sufficiency
For 0<lδ<π/2 the minimum k for uniform consistency is l/2. First split the edges into two equal sets A and D. Let U(t)=Σ_A c_e (Bα(t))_e. The corresponding D sum is −U(t). On consecutive disjoint tick pairs privately toss a fair coin to choose A then D or D then A. On each edge take an independent quarter turn and use 2Y exp(−iθ)/v, conjugated for c_e negative. The product across a pair has conditional mean z exp(±i(U(t)−U(t+1))) according to the coin, since the physical exposure occurs exactly once. Its unconditional mean given the paths is z cos(U(t)−U(t+1)). Each edge moves by at most 2δ, so the multiplier is ≥cos(lδ)>0.

Average b products and normalize to unit modulus (arbitrary unit fallback at zero). Their second moments are (2/v)^(2l). SA's normalization bound gives risk ≤4(2/v)^(2l)/(b cos²(lδ)). This uses bl preparations. Even at zero offsets, conditional score information is ≤4v²/3 per copy, so CC's integration bound gives matching inverse-preparation order for fixed parameters. The bound on δ is sufficient, with no optimality claim for the largest allowed motion.

## HC2379C · PROVED · Necessity with arbitrarily small positive slew
Suppose 2k<l and at most M copies are allowed per tick. For any realized within-tick setting and sign path the conditional likelihood expands into characters
    exp(i[(Bᵀ n)·α + (Kᵀ n)φ])
for integer edge vectors n with at most k nonzero entries and ℓ¹ norm ≤M, since each copy contributes a constant or one signed exponential. This holds along each branch of a classical decision tree. On this finite set n ↦ Bᵀ n is injective: a difference in the kernel is a circulation, hence either zero or supported on the entire simple cycle, whereas the difference has support ≤2k.

Take a uniform density on a vertex box of side min(δ,1) and let m_n denote the corresponding character means for the vertex part. At phase zero use that density. At a sufficiently small fixed nonzero phase h prescribe vertex means m_n exp(−i(Kᵀ n)h). These means are attainable in the same box. Indeed take the real and imaginary parts for one representative from each nonzero opposite pair, together with 1. They are linearly independent on the box: restrict to an interior line avoiding the finitely many frequency coincidences and differentiate to get a Vandermonde system. Their real Gram matrix under the uniform law is invertible. Add to the density relative to that law the linear combination with coefficients given by its inverse times the desired moment changes, including zero change of total mass. The perturbation tends uniformly to zero as h tends to zero, preserving positivity.

Draw independently at each tick from the corresponding law and interpolate linearly. Every resulting path meets the slew cap. Integrating the likelihood expansion gives identical transcript laws at phases 0 and h under these two priors, even with adaptive settings. The worst squared disk risk is at least sin²(h/2)>0 for every sample size. The gap can depend on M, δ and the graph. This proves necessity without assuming independent noise across vertices. It does not cover growing multiplicity per tick.

## HC2379D · PROVED · Finite square schedule
Use CP's unshifted buffered source and v=77952581/320000000. Take diagonal routes together and off-diagonal routes together. Allow δ≤.04 radians per terminal per tick. Use 125 simultaneous independent copies on each of the two active routes, 400 ticks, 200 independent order coins and 100000 preparations in all. Average the 125 demodulated values per route before taking the four-factor product. For a fixed order the product second moment is
    S=(1+(4/v²−1)/125)^4.
After randomization its mean multiplier lies between 1−.16²/2 and one. Average the products and project to the disk. Using independence across pairs for fixed paths, risk is at most
    (S−(1−.16²/2)²)/200 + (.16²/2)² < .024.
No assumption of a stable 400-tick block is used. The price is 250 simultaneously available copies with shared offsets. This is an ideal replicated model, not a two-electron implementation.

## HC2379E · PROVED · Shared latency test
On the same shots use the mean of the 800 unscaled edge magnitudes (multiply each edge mean by v), threshold .21. For the CP faster null d≤.30 assume the entire current batch of early signs is independent of the private current turns conditional on past and route choices. Within-batch sign correlations are allowed under this null. Conditional on these signs the mean magnitude for each edge is at most 2/√125 by its second moment. Changing a private turn changes the sum of the two magnitudes by at most 4/125. The bounded-difference exponential bound conditional on signs therefore iterates over ticks with the same deterministic mean upper bound, even under feedback: exposing one turn at a time yields Doob differences of conditional range ≤4/125. Thus false positives are bounded by exp(−100000(.21−2/√125)²/8). On target, condition on schedule and project each mean along its true direction. Independent range-four concentration gives false negatives ≤exp(−100000(v−.21)²/8). Both are below .00001. No gain mismatch or leakage allowance is included.

## HC2379F · NO-GO · Boundaries
For free independent uniform vertex refresh every tick, every proper subset of a simple cycle is a forest. As in CC its likelihood is phase independent after averaging, even with repetitions. Then all l routes at once are necessary and sufficient by the single-tick product. The half-cycle result relies on bounded inter-tick motion. Conversely at δ=0 one can visit all edges sequentially. Increasing simultaneous resources changes the experiment, so this comparison does not beat a single-copy quantum limit.

## HC2379G · NUMERICAL · Controls
[Checks](checks/control.py) verify risk and error margins. Priority, synchrony, crosstalk and device cost remain open.
