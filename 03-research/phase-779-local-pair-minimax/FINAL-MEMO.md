# CLOSED · Pairing distance and loss in continuous reconstruction

## Record check

[778](../phase-778-drift-quotient/FINAL-MEMO.md) DQ3 gives passive contrast readout and DQ4 shows instability at a fixed irrational lag. Here lags are designed subject to a range limit. [737](../phase-737-finite-band-risk/FINAL-MEMO.md) concerns a different finite design. [Search limits](bibliography/README.md), [check](checks/risk.py), [receipt](experiments/risk.txt). The first exponential certificate exceeded its series domain at low efficiency. The program now returns the trivial diameter bound there. Numerical examples were selected during analysis. No priority claim.

## LPM1 · PROVED · Experiment and rate

Let u be a unit complex field on the unit circle with |u(t)−u(s)|≤d(t,s)^β for shortest arc distance in turns and fixed 0<β≤1. Risk is expected integrated squared chord error minimized over one common rotation inside the expectation. Use N fresh DQ3 pairs of equal weights, four electrons per attempt. Each query chooses classical endpoints at distance ≤h, 0<h≤1/2, then receives their packets with a common arbitrary phase offset for that attempt. Take worst risk over fields and offset sequences. Loss before access is independent uniform vacuum attenuation of each mode with survival η≥η₀>0, stationary, with inaccessible environment. Assume exact passive controls and number resolution after loss. The lower bound permits adaptive classical queries, quantum memory and collective measurements, but no coherent superposition of source labels or access before loss.

Put B=Nη₀⁴. The minimax risk up to positive factors depending only on β is

    min{1, B^(−2β/(2β+1)) + 1/(B h²)}.

Here t labels continuum settings of the DQ1 embedded modes. A range constraint is a control restriction on settings. It has no automatic interpretation as detector bandwidth. The upper design uses the specified efficiency floor, without knowing actual η. No positive-energy or general wave-packet claim follows.

## LPM2 · PROVED · Loss and passive upper bound

Uniform loss is the one-particle isometry f ↦ √η f ⊕ √(1−η) f into signal and environment, applied by exterior powers. Average offsets independently and uniformly for a lower-bound subexperiment. Only the K=1 coherence between complementary determinants depends on the field. Their occupied mode sets are disjoint. Any nonempty lost subset on one side is orthogonal to every environmental term on the other, so only full survival retains coherence. The state is an orthogonal mixture of a parameter-independent remainder and a pure balanced relative qubit of weight q=η⁴/2. The latter is recognized by four surviving particles and K=1. This argument does not require that the actual offset sequence be random for the upper bound. DQ3 reads rail totals and ignores all sectors except full K=1, where the offset is a scalar.

For an oriented edge with ratio z, on active shots choose either DQ3 quadrature fairly and return twice the parity times 1 or i respectively, with phase convention giving mean z. Second moment is 4. For n attempts average over active shots, returning zero if none. With C binomial(n,q) the edge estimate has mean (1−Pr(C=0))z and second moment ≤1+6/(nq), since conditional variance is 3/C for C>0 and 1/C≤2/(1+C). The binomial expansion gives E[1/(1+C)]=(1−(1−q)^(n+1))/((n+1)q).

Use k=ceil(1/h) equal arcs. Compare successive left endpoints along a chain with a=floor(N/(2k)) attempts per edge. Divide into m equal bins with m a multiple of k. Compare each bin center to its arc's left endpoint with b=floor(N/(2m)) attempts. All distances qualify. Multiply independent edge estimates along each path from zero to its center, then project onto the unit circle with arbitrary tie rule. Paths may share edges. For a bin in arc j counted from zero put D=(j/a+1/b)/q. The raw product has second moment ≤exp(6D) and mean α times the true center ratio with 0≤1−α≤D by union bound and (1−q)^n≤1/(nq). Its squared risk against the field relative to zero is therefore at most

    exp(6D)−1 + 2D + d(t,center)^(2β).

Nearest-unit projection costs at most a factor four by triangle inequality. The receipt uses the chord upper bound on the convex exponential between zero and maximum D, average j=(k−1)/2 and integrated bin bias 1/(12m²) for β=1. For η₀=.8, N=100000, h=1/4 and m=8 the resulting risk is ≤.049152. At η₀=.1 the examples certify only the diameter bound.

For the rate choose m the smallest multiple of k at least B^(1/(2β+1)). When the claimed sum is sufficiently small, k²/B and m/B are small since k≤2/h and m≤B^(1/(2β+1))+k. Both allocations are positive and floors cost at most a factor two. Then D≤8(k²+m)/B, so exp(6D)−1 is bounded by a constant times D. The bias is ≤m^(−2β). Otherwise a constant output has risk ≤4. This proves the uniform upper order.

## LPM3 · PROVED · Adaptive comparison lemma

Take η=η₀ and the independent offset average. Worst risk dominates this Bayes risk. For fields with real lifts differing by f, write Δ=f(t)−f(s) on a query. Purify the remainder identically and the active qubit with symmetric half phases. The query purification overlap is 1−q(1−cos(Δ/2)), a real number with deficit ≤qΔ²/8.

Here is the memory argument. Retain purifications of all processing, including discarded records. A common instrument with Kraus operators A_i is represented by the isometry summing A_i into orthogonal flags since Σ A_i* A_i=I. Copy classical query labels also into an inaccessible flag. For general classical labels use the corresponding direct integral with a dominating measure (the sum of the two query laws suffices). The pre-query branch vectors have squared norms equal to the two label densities. Appending fresh query purifications multiplies each branch inner product by its query overlap. Hence the reduction in total real overlap is bounded by the integral of qΔ²/8 against the average of the two label laws, by Cauchy–Schwarz and arithmetic-geometric mean. Common isometries preserve overlap. Summing from initial overlap one gives total deficit at most the sum of those averages. Any final measurement has total variation distance ≤√(2 times that sum), by the pure-state two-vector bound of APR3 and ignoring inaccessible flags. This covers arbitrary retained memory for ordinary classical-query instruments with isometric dilations.

## LPM4 · PROVED · Two obstructions

First take the constant field and exp(iA sin(2πt)), with A=min(1,1/(h√B))/(4π). Both satisfy the Hölder condition by the derivative bound. Since |Δ|≤2πAh, LPM3 bounds total variation by √(B(2πAh)²/8)≤1/2. Their mean overlap is real positive by symmetry. Squared quotient distance is at least A²/4 using 1−cos x≥x²/4 for |x|≤1. Nearest-field testing incurs at least a quarter of squared separation on error, with average error ≥1/4. This supplies the range term.

Next take M=ceil(max(1,B)^(1/(2β+1))) disjoint equal cells around the circle. In each cell place a triangular tent on its central half, zero outside that half, with peak A=M^(−β)/8 and independent sign. Exponentiate i times the sum. The lift changes by at most min(2A,4MA d)≤4A(Md)^β, so this cube belongs to the class. Two fields differing in H signs have squared quotient distance ≥HA²/(12M). Indeed their ratio equals one on at least half the circle. Its variance is half the integrated squared pairwise difference and thus at least half the integrated squared difference from one. On a changed tent of height y the squared chord is 4 sin² y≥y² and the integral of y² is A²/(6M). Optimizing over unit constants costs at least the variance.

For a one-sign flip |Δ|≤2A and vanishes unless an endpoint visits that cell. Averaging over uniform signs and uniform flipped coordinate, the two branch laws in LPM3 contribute equally by relabelling. At most two cells are visited per query. Thus average overlap deficit ≤Nq A²/M and average total variation ≤√(B A²/M)≤1/8 by concavity. Decode to the nearest cube field in quotient distance. For each bit, pairing opposite vertices bounds average bit error below by half of one minus the corresponding average total variation. Expected Hamming error is therefore ≥7M/16. Triangle inequality costs at most four in squared distance, yielding risk ≥7A²/768. This gives the smoothness term even for adaptive designs. Taking the larger lower bound proves LPM1.

Next test whether the fourth-power loss is a property of the preparation code or of the accessible algebra by comparing loss before and after allowed coherent processing at fixed resources.
