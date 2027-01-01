# Fisher allocation by stopping on partial disclosure
## Record check
[Design](DESIGN.md), [search](bibliography/), [static reduction NM2254A–D](../phase-2254-noisy-tag-memory/LAW.md). The biased-state budget, dual weights and numerical instance were developed after registration.

## CT2255A · CONDITIONAL · Clock contract
Use NM2254A with known axes and phase lock. A finite classical tree gradually identifies the sector j, with unit tag axis a_j. The tag starts maximally mixed in the synthetic experiment at t=0. Exogenous branches are independent of tag outcomes conditional on j. Duplicate leaves for random schedules. Each edge e incurs depolarizing Bloch multiplier λ_e in [0,1] before its endpoint disclosure, h_e=λ_e². Use equal multipliers on indistinguishable edges up to disclosure, or split at every distinguishable clock tick. Allow arbitrary one-qubit instruments at nodes with unlimited permanent classical records, no other quantum system until downstream signal analysis. No actions inside edges. Normalize local phase Fisher information by surviving exposure qv² per sector. This protocol prices tag storage only.

## CT2255B · PROVED · A biased tag budget
In the open Bloch ball let J_z=(I−zzᵀ)⁻¹ be the symmetric logarithmic derivative metric from NM2254B. Refine operations to single Kraus flags as there. For flag i with central probability p_i write its log probability gradient as g_i in coordinates u=J_z^(1/2) dz. Its conditional output has differential in its own metric coordinates of the form c_i O_i u, O_i orthogonal, c_i≥0. Indeed for invertible K map the four-vector (1,z) to p(1,z') by congruence on (I+z·σ)/2. Determinants give
    p²(1−|z'|²)=|det K|²(1−|z|²).
By polarization the Lorentz form t²−|x|² scales by |det K|². Project (0,dz) orthogonally off the time-like (1,z). Its negative squared length is dzᵀJ_z dz. At output the dp term projects away, giving p² dz'ᵀJ_z' dz'. Thus c_i=|det K_i|/p_i. Singular flags prepare constant states and can be stopped with c_i=0.
For K_i*K_i=w(I+r·σ), p_i=w(1+r·z) and
    |g_i|²=(|r|²−(r·z)²)/(1+r·z)²,
    c_i²=(1−|r|²)/(1+r·z)².
Hence p_i(|g_i|²+c_i²)=w(1−r·z). Completeness gives the exact budget Σ p_i(|g_i|²+c_i²)=1, also by integration for continuous flags. Zero effects are omitted. This is a trace identity for classical information plus a scalar residual, not a matrix equality.

## CT2255C · PROVED · Waiting contraction
In metric coordinates depolarization has transverse singular value λ and radial value λ√((1−|z|²)/(1−λ²|z|²))≤λ. At the center all equal λ. Thus a biased posterior cannot increase the maximal transfer. Pure constant branches carry no further tangent.

## CT2255D · PROVED · Tree support
Assign nonnegative leaf weights b_j including path probabilities. Set G_n=Σ_{j below n} b_j a_j a_jᵀ. Compute from leaves to root
    V_n=max{λ_max(G_n), Σ_{children m} h_nm V_m}.
This equals the sharp weighted sum at the root. For the upper bound at a node with common history let T transport initial tangents into the present metric coordinates. The future weighted information is at most ||T||² V_n in operator norm. A flag contributes at most p_i ||T||² |g_i|² λ_max(G_n) immediately. By B–C its continuation contributes at most p_i ||T||² c_i² Σ h_nm V_m by induction. Conditional score increments are centered for each leaf so no cross terms remain. Summing proves the bound, including terminals. The common state and tangent map exist because histories before the split have identical transformations for all those leaves. Starting at zero, either measure sharply along a top eigenvector and keep the result forever, or wait untouched and recurse. The latter preserves the center and scales every tangent by λ. This attains both alternatives when selected. Thus weak measurements cannot beat optimal stopping for any nonnegative weighting.

## CT2255E · PROVED · Worst sector
Minimize root support over probability vectors on sectors, splitting mass by conditional path laws. This gives the exact maximum worst normalized information. Randomized stopping vectors form a compact convex hull by finite tree size and compact direction spheres. Apply bilinear minimax there and use D for the upper bound against all instruments. The same proof allows compact continuous axis families on finitely many clock cells with continuous axes and path probabilities, using probability measures and compact convex hulls of node direction matrices. This local statement does not establish global identifiability.

## CT2255F · PROVED · Silence strategy
Take the minus triple of NM2254E. At the first tick h₁=.81, sector one announces itself or silence leaves sectors two and three equally possible under the symmetric prior. At the second tick h₂=.25 separates those two. With exponential depolarization these waits are log(10/9) and log 2 in coherence-time units. For prior (p,(1−p)/2,(1−p)/2) the pair difference has Gram eigenvalue L=.7(1−p). The other block has diagonal p,.3(1−p) and squared off-diagonal .16p(1−p) by weighted Gram compression. For 0≤p≤1/3 its top eigenvalue is ≤L by the two principal minors of L I minus that block.
At p=133/943, L=.81[p+.7(1−p)]. This dual bound is attained by measuring the pair difference immediately with probability 243/943, otherwise waiting one tick and measuring the first axis on announcement or the pair difference on silence. Immediate fractions are (0,.7,.7) and waiting gives (.81,.567,.567). The mixture equalizes all three.

## CT2255G · NO-GO · Fixed final readout
Without intermediate action on silence, uniform prior bounds the weighted value by max{7/15,(.81+2·.81·.25)/3}=7/15 via D with the silent node forced to continue. Early randomized projective readout uniformly in the two-dimensional top eigenspace of the axis sum attains 7/15 by permutation symmetry. Hence simply waiting for a full label or using any hybrid encoding with that same readout restriction is strictly suboptimal. At h₂=1 waiting on silence costs nothing and the distinction disappears.

## CT2255H · NUMERICAL · Exact control
[Rational checks](checks/control.py) verify both primal and dual equalities and the [relative improvement](experiments/control.txt). This is worst local Fisher gain with specified exponential delays. No claim about finite global risk, unobserved clock jitter, priced signal retention or laboratory coherence times.
