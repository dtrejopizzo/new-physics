# CLOSED · Private physical assignments

## Record check

[431-2](../phase-431-factorized-loss/FINAL-MEMO.md) reopens with a hidden optical assignment. [Search](bibliography/). Priority OPEN. The three and 21 setting budgets followed the minimal identification construction. A first triangle bound on all errors was inconclusive. The certificate below separates a centered innovation from the predictable part.

## PRA1 · PROVED · Two settings suffice for ideal identification

Keep the twelve reference settings and ideal seven output ports. The router physically permutes paths before the losses. Label the logical ports 0 through 6 modulo seven and undo the permutation on registered bits. Conditional on the past and the current reference P, each physical pair e may have its own success probability w_e in [.64,1]. These probabilities may vary predictably and need not factor. Given the physical pair they cannot depend on the current private draw, the latent signal or any additional optical information. No extra double clicks arise from other outcomes. The current unknown state is an independent draw with the same mean at every setting. Only the permutation is hidden. Merely relabelling the electronic output does not meet this model.

Uniformly select identity or (0 5)(2 6). For each physical edge compare its two possible logical cyclic distances. Keep only edges for which these are 1 and 3 in either order. There are eight. Each contributes equally weighted opportunities for both distances with the same physical efficiency. Thus the conditional share of logical distance three given acceptance, even conditional on the past, is

    u(f)=(1+b f)/(2+(b−a)f),

with a,b and f as in FPL2. It identifies each overlap. This uses one layer with two disjoint switches. The [enumeration](checks/routes.py) checks that eight is maximal for this particular two-setting cut over all 5040 relative permutations. A single fixed assignment per reference cannot guarantee identification: pull back the FPL3 gain distribution by that assignment. Thus two is minimal for exact identification in the ideal setting-dependent loss model. If the new assignment is revealed before loss selection the same pullback works separately on every draw, even for the complete bit record.

## PRA2 · PROVED · Larger balanced families

For three settings multiply logical indices by m uniform on {1,2,4} modulo seven. Each physical edge has preimage distances 1,2,3 exactly once. Retain logical distances 1 and 3. Under arbitrary predictable pair gains the ideal conditional share is again u(f). Ideal acceptance is at least .64 times M, where M=4/7 for three settings and M=16/49 for two, by summing the ordered masses and using b>a. Three is minimal if every logical edge of distances 1 and 3 must be kept and their physical incidence weights must match individually for all gains. With two positive-probability permutations every physical edge used by one retained distance must also see the other, requiring 14 matched edges, exceeding eight.

For stronger balance choose j↦mj+c with c independently uniform modulo seven. Each logical unordered pair visits each of the 21 physical pairs exactly once by the distance property and translation. This is minimal for uniform coverage of every pair by support size. Hence for **any** fixed pre-switch law the probability of accepting a retained logical edge is multiplied by the same average physical gain. This preserves the conditional share even for imperfect upstream optics. Three settings only equalize the ideal distance classes.

Implement multipliers on each three-cycle (1,2,4) and (3,6,5) by reflections j↦−j followed by j↦s−j on cycle positions for m=2^s. For arbitrary affine permutations use the same decomposition separately on the cycles of the chosen permutation, with s=1. Each involution requires at most three disjoint swaps, giving two layers on a fully configurable matching fabric. This counts abstract switching depth, not wire crossings, relays or fabrication cost. The setting must hold through the attempt. An ideal physical swap preserves the time gate. Assume a uniform one-particle operator error ≤.0001 per layer, including uncompensated propagation effects, on the accessed modes. By telescoping the two-electron TV allowance is σ=.0002 per layer.

## PRA3 · PROVED · Adaptive loss budget

Use twelve consecutive blocks, one per P, of 4166 attempts each. Assume a stationary independent pre-switch experiment per setting with BIP3 tolerances, including gate loss l, skew TV v and assignment error q. For the affine improvement q is upstream (e.g. a logical routing error), not arbitrary downstream mislabelling. Only gains are allowed arbitrary predictable drift. For two or three settings compare to ideal full capture with effective overlap f' within H=.02 of f, fixed within a block as in FPL2. Put

    p=u(f'),   z=.64 M−v−q−l−σ,   δ=(v+q+l+σ)/z.

Here σ denotes the sum over layers. Acceptance is at least z and its conditional share differs from p by at most δ as in FPL2, since the centered indicator has range length one. For affine settings use M=4/7, the same z and let p be the share under actual upstream optics but perfect switches. Then

    δ=σ/z,   |V(p)−f|≤H+L(v+q+l)/(M−v−q−l).

Indeed before the common gain the ideal optical acceptance is at least M. Apply the ratio bound before multiplying by that gain. V is FPL2's tangent-extended inverse with derivative bounded by L and derivative Lipschitz constant four. For the smaller families |V(p)−f|≤H. Denote the appropriate bound by Δ.

Use the first n accepted marks in a block, n=700 for two settings or 1300 otherwise. If short in any block, return I/3. Otherwise estimate each f by V of its distance-three frequency and apply the EER2 uniform dual followed by density projection. Do not require iid accepted marks. For analysis append independent Bernoulli(p) marks on shortage. Conditional on past accepted marks each next mark has conditional mean within δ of p by averaging over the waiting histories including padding. Fresh assignment and pre-switch assumptions apply conditional on the past before each attempted trial. Write the frequency as p+Z+D with Z the averaged martingale differences and |D|≤δ. Conditional on block entry Z has mean zero and second moment ≤1/(4n). For the auxiliary estimate V(p+Z) the conditional bias relative to f is bounded by Δ+1/(2n) by Taylor's inequality. Conditional variance is ≤L²/(4n) by comparison with V(p). The difference from the actual padded estimate is at most Lδ.

Across the twelve blocks the centered auxiliary errors are martingale differences. Their matrix second moment costs at most (12·96/12²)L²/(4n)=8L²/(4n). To combine this with squared bias without assuming independence, note that the conditional bias relative to V(p) alone can vary with block history. Thus one must take care with cross terms.

Only the deterministic vector of errors V(p)−f combines in quadrature with the centered term. Its matrix squared norm is ≤12Δ² by EER3. Add the conditional Taylor bias and predictable shift outside that square root by the RMS triangle. For each block the iterated negative exponential moment of the success count is bounded by the binomial moment with probability z since each trial has at least this conditional probability. Thus the XSC3 tail with μ=4166z applies and the [check](checks/) requires exponent >12. The union bound and density diameter give total squared risk at most

    [√(12Δ²+8L²/(4n)) + √12 (Lδ+1/(2n))]² + 24 exp(−12).

## PRA4 · PROVED · Resource comparison

The [receipt](experiments/routes.txt) uses the FPL2 rational constants, 99984 electrons including references, and uniform fresh random settings. The two-setting calculation is inconclusive even at R=1024. Three choices certify .119042 at R=256 (527.75T). The 21 affine choices certify .094393 at R=96 (207.75T), with two abstract switch layers. This is an upper bound within each architecture. No optimality of gate lengths follows. The routing must not leak into the gain choice, and real switches may add setting-dependent latency, dispersion or loss beyond the assumed error. No proof of physical isolation or gain privacy is inferred.

## OPEN

Can a fixed passive fanout or an experimentally testable leakage budget replace the perfectly hidden fresh routing assumption? Account for physical detector count and route-induced loss.
