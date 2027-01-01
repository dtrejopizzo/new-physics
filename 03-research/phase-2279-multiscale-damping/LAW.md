# Resolving the nuisance on a finer grid
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DE2278](../phase-2278-damped-exchange/LAW.md). Grid dimensions and the continuous random phase construction were selected during analysis. No priority claim.

## MD2279A · CONDITIONAL · Contract
Keep DE2278A–B, including x Lipschitz with constant one, |x|≤1/4, w measurable in [1/2,1], fresh copies, one observed time u on clicks, masks on v and lengths in [0,2]. Assume
    |d(u,v)−d(u',v')| ≤ |u−u'|^α + |v−v'|^β
for fixed exponents in (0,1]. Use A,B,C,p,q of DE2278B. The loss is expected integrated squared error for x. No bandwidth cost beyond attempts is included.

## MD2279B · PROVED · Noise geometry
For a grid with U observed-time bins and V masked bins (powers of two), reconstruct cell means of A,B or C by the FS2276 Walsh inverse at the corresponding length. With a constant fraction of N total shots per block and balanced rows, the covariance matrix has operator norm O(U V²/N). Indeed for one row the vector of signed bin scores has at most one nonzero entry of magnitude ≤2, with each bin probability ≤1/U. The second moment matrix is bounded by 4I/U. Averaging floor(cN/V) copies scales this by O(V/N). Independent rows and multiplication by U times the transposed Walsh matrix give the assertion since the squared transform norm is U²V. All counts below use independent blocks. Floors are harmless as V=o(N).

## MD2279C · PROVED · Two-scale upper rate
Put m=min(α,β) and
    D=max(9, 4+1/α+2/β, 8+1/β−2m).
Choose coarse J comparable to N^(1/D), h=1/J, and nested U,V comparable to J^(1/α), J^(1/β), all dyadic. Spend equal fixed fractions on each of nine blocks: coarse A,B pilots, fine A,B pilots, independent coarse A,B,C measurements and independent fine A,B measurements. Denote the coarse pilot ratio B/A clipped to [1/2,1] by P and the fine ones by P_i (use 1/2 for zero denominators). Within a coarse cell use bars for true coarse averages and subscript i for the L=UV/J² fine cells. Hats below use only independent measurements. Estimate the coarse mean M of A p² by
    M* = 2P B̂_coarse − P² Â_coarse
         + L⁻¹ sum_i [2(P_i−P) B̂_i − (P_i²−P²) Â_i].
Its conditional mean is the coarse average of A(2P_i p−P_i²). This identity cancels the linear pilot error. Estimate x by
    sign(Â_coarse) 2 arctan √max(0, 3−Ĉ_coarse/M*),
using zero for a zero denominator and clipping symmetrically at min(1/4,64(|Â_coarse|+h)).

Fix a point with s=|x|. If s≤4h the cap gives mean squared error O(h²) since |A|≤|x| and coarse variance is O(h⁶). Otherwise the cell has one sign, |A| between constant multiples of s since |A|≥|x|/16 and x varies by ≤√2h. Thus |M|≥s/128. Fine pilot noise variance is O(h⁴) by D. Each ratio's root mean square error from its population ratio is O(noise rms/s): on denominator error below half its magnitude use division, otherwise clipping and Chebyshev. The population ratios are weighted averages of p. Its oscillation is O(h) on fine cells and O(h^m) on coarse cells by bounded derivatives. Consequently E(P_i−p)²=O(h²+h⁴/s²)=O(h²) throughout each fine cell, and E(P_i−P)²=O(h^(2m)).
The conditional bias for M has expected absolute value O(s h²) by the square identity. Conditional coarse variance is O(h⁶). Expected conditional variance of the correction is
    O((UV²/N) h^(2m)/L) = O(J² V h^(2m)/N) = O(h⁶)
by B and the third constraint on D. Therefore E|M*−M|=O(s h²+h³). The true 3−C̄/M is the positive-weight average of tan²(x/2) with weights |A|p². Its square root followed by twice arctangent recovers the local magnitude within √2h. On |M*−M|≤|M|/2, ratio error is O((|M*−M|+|Ĉ_coarse−C̄|)/s) since |C̄/M|≤3. Positive-part square root is 1/2-Hölder, giving expected squared error O(h²) there with correct sign. The complementary event has probability O(h²) by Markov. Incorrect sign or a cap excluding the true point requires coarse A error at least a constant times s, with probability O(h⁶/s²). Bounded loss finishes the proof. Integrated risk is O(N^(−2/D)).

## MD2279D · PROVED · Sharp region
Whenever 1/α+2/β≤5 and 1/β≤1+2m the order is exactly N^(−2/9) by LC2277D at d=0. This includes equal exponents ≥3/5 and the asymmetric pair (1/3,1). For α=β=t the last constraint on D never exceeds the second because 2/t+2t≥4. Thus even below 3/5 there is a polynomial upper rate N^(−2t/(4t+3)). No claim of necessity for the sufficient region.

## MD2279E · PROVED · Continuous hidden damping converse
Take small a>0. World zero has x=a, w=η=1, d=1/2. World one has x=2a, w=1/2, η=1 and
    d(v)=1/2+√2 a cos φ(v).
On a uniform K-grid draw independent uniform circle phases at vertices and interpolate along the shortest arcs (fix antipodal ties). Rotation invariance makes each phase uniform. Values in nonadjacent grid intervals are independent. The cosine increments are bounded by min(2,πK|Δv|). Thus the damping has β seminorm ≤5a K^β using min(2,πz)≤π z^β. Take K=floor((1/(5a))^(1/β)). Every realization is admissible for small a.

For length l put t=la. After removing the common exponential, the second contrast averaged over the prior equals sin t cos t E exp(−√2 t cos φ). The exponential mean is 1+t²/2+O(t⁴) by symmetry and mean square cosine 1/2 with uniform Taylor remainder for |t|≤1/4. Hence mean contrast differs from world zero by O(a⁵). For a fixed mask the centered integrated contrast has variance O(a⁴/K): pointwise fluctuations are O(a²) by the mean value theorem, and covariance vanishes outside equal or adjacent intervals of total pair area ≤3/K.
For any adaptive policy take KL in the direction from world zero to a fixed world one. Conditional on history under zero, the query is independent of the random damping field. Both click densities and miss masses are bounded below by 1/4 for small a. By the chi-square bound on KL, averaging the chain rule over fields costs at most C N(a¹⁰+a⁴/K). This direction avoids conditioning the prior on data from its own field. Jensen bounds KL to the mixture by the same quantity. Choose
    a=c_β min(N^(−1/10), N^(−β/(4β+1)))
with sufficiently small fixed c_β. Then KL≤1/8, so total variation ≤1/4. Nearest constant testing as in DE2278D gives minimax risk at least 3a²/32. The construction needs no oscillations along observed time.

## MD2279F · NUMERICAL · Controls
[Exact checks](checks/control.py) test the exponent comparisons, algebraic correction and cancellation through second order. No finite-shot performance is asserted.

## MD2279G · NO-GO · Local alternatives strengthen the obstruction
Post-design refinement of E. For β<1/3 even isotropic β regularity cannot guarantee O(N^(−2/9)). In fact let J be an integer, h=1/J and divide the square into J² cells. In each cell replace the constant a of E by a tent a(u,v)=γ times distance to its boundary, γ=1/64. Choose independent fair bits indicating world zero or one in each cell, with independent phase grids in world one. Use K=floor(h^(−1/β)) intervals per unit v, restricting a fresh full grid to each cell. Visibility w can jump across cells as allowed. Both x and d are continuous across edges since the tent vanishes there. The x Lipschitz constant is ≤2γ by subdivision. Within one cell damping increments are bounded by
    √2 γ (|Δu|+|Δv|) + 5γ h K^β |Δv|^β
by E. Across different cells the two distances to boundaries sum to at most the segment length, so the damping difference is bounded by √2 γ times that length. This even permits α=1 in A.
Fix all other bits and their fields. For the two hypotheses in the remaining cell, the same reverse KL argument applies since data in the zero world are independent of this cell's random phases. The conditional mean density difference is O(h⁶) on a u interval of width h and zero elsewhere, using the extra v integration width h. Its pointwise variance there is O(h⁵/K) since the adjacent-strip covariance area inside the v interval is at most 3h/K. Squared miss difference is bounded by integrated squared density difference by Cauchy-Schwarz. Thus KL to the mixture is at most C N(h¹³+h⁶/K), uniformly in the other fields and adaptive choices. Choose J the ceiling of a sufficiently large multiple of max(N^(1/13), N^(β/(6β+1))). Then KL≤1/8. Even revealing the other fields leaves average bit error ≥3/8. A wrong nearest tent costs ≥γ²h⁴/256 by its central half-square. Summing proves a risk lower bound of order
    min(N^(−2/13), N^(−2β/(6β+1))).
Both exponents are strictly below 2/9 for β<1/3. The nuisance may be smooth along the resolved axis while rapid changes along the integrated axis preclude the regular rate.

## MD2279H · OPEN · Remaining interval
For equal exponents the sharp threshold lies in [1/3,3/5] in the sense of the infimum of exponents attaining the regular rate. Nested classes justify monotonicity. Endpoint attainment at the lower edge is unresolved. Next test higher-order nuisance corrections against random textures with varying visibility correlated with damping. No hardware or priority closure.
