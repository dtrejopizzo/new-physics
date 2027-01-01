# Removing unknown quadrature gains by a local spin rotation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SQ2282](../phase-2282-spin-quadratures/LAW.md). The variable budget bound and exact record relabeling were developed during analysis. No priority claim.

## AS2283A · CONDITIONAL · Resources
Use SQ2282A–B, with ideal X₁ sorting and the timed four-outcome analyzer now having unknown measurable gains g,k≥1/4, g²+k²≤1. They may depend on both time coordinates (effective conditional responses) but are common to all lengths, mask signs and analyzer pre-rotations. Damping d in [0,1] and joint survival times source coherence w in [1/2,1] remain arbitrary measurable. One common spin-independent erasure, one observed time u. Preserve the full successful record (r,y,z). For each of N fresh inputs choose a mask |b(v)|≤1 and length l in [0,2] before observing it. At most M attempts may also use the local rotation in C. Assignments can be adaptive based on previous records. This is a classical-output experiment. The goal is order N^(−2/5) minimax integrated squared error for signed Lipschitz x in [−1/4,1/4].

## AS2283B · PROVED · Two lengths identify the angle
With no rotation, signed moments Sry and Sz against dyadic masks recover almost everywhere
    U_l=g w exp(−ld) cos(lx),    V_l=k w exp(−ld) sin(lx)
by [SQ2282D](../phase-2282-spin-quadratures/LAW.md). U_l is strictly positive. At lengths one and two, R_l=V_l/U_l=(k/g)tan(lx). If R₁=0 then x=0. Otherwise tan² x=1−2R₁/R₂ and the sign is that of R₁. This is an infinite-data identity, not a stable ratio guarantee near zero.

## AS2283C · PROVED · Exact symmetrization
On rotated trials apply exp(−iπ X₀/4) to the timed spin after exchange and before the analyzer. In the initial axes the measured Y₀ becomes −Z₀ and Z₀ becomes Y₀ by direct Pauli multiplication. This rotation only changes the internal basis of a rail containing one electron. Write C=w exp(−d) cos x and D=w exp(−d) sin x at length one. The unrotated density at fixed u is
    (1/8) ∫ [η+S b(v)(r y g C + z k D)] dv.
The rotated density is
    (1/8) ∫ [η+S b(v)(−y g D + r z k C)] dv.
Here Z₀X₁ and Y₀ separately compress to zero. Keep r and relabel rotated outputs as y'=z, z'=−y. Thus the two gains swap exactly. Equal mixing, without discarding any failures, gives the original law with both gains replaced by (g+k)/2. The common gain may be arbitrary across the aperture. The two marginals are compatible since 2((g+k)/2)²≤g²+k². The procedure equalizes gains without estimating them.

## AS2283D · PROVED · Sufficiency and optimal power
For M≥cN eventually, c>0, take J dyadic bins per axis comparable to N^(1/5), length one and floor(min(M,N/2)/J) independent pairs of attempts per Walsh row, one of each setting per pair. Add the two relabeled scores (Sry,Sz) and divide by two, with zeros on erasures. The signed complex mean field is
    ((g+k)/2) w exp(−d) exp(i x).
Its real part is at least cos(1/4)/(8 exp(1)). Each member has squared score norm two on success, and the squared mean score per bin has expectation ≤2/J by convexity. Independence across pairs and the Walsh inverse give per-cell mean squared error ≤2J²/floor(min(M,N/2)/J). Floor the real part at the stated bound, take the argument and clip as in SQ2282D. Spatial bias is ≤√2/J since a positive weighted average stays inside the angular sector. This attains O_c(N^(−2/5)) with both counters charged. A matching lower bound follows from SQ2282E, or from E below. No knowledge of g/k is used.

## AS2283E · PROVED · Cost of too few rotations
Define δ=max(N^(−1/7),(M/N)^(1/4)), H=(Nδ²)^(−1/5). Then H≤δ and M≤Nδ⁴. Partition into J=ceil(C₀/H) equal bins per coordinate with h=1/J. A fair independent bit per cell chooses x=q=δ/8 or x=q plus 1/64 times distance to the cell boundary. These glued Lipschitz fields obey the angle constraint. Take η=1, w=1/2, d=0, g=1/2 and k=q/(2x). Then k stays between 1/4 and 1/2, and kx is fixed. All gains are fixed functions across lengths in each world. These alternatives require gain variation only on the timed and unresolved coordinates allowed by A.
For neighbors and every l in [0,2], unrotated g cos(lx) changes by O(hδ) by the derivative bound, and k sin(lx)=(q/2)∫₀ˡ cos(sx)ds changes by O(hδ²). Rotated g sin(lx) changes by O(h) and k cos(lx) by O(h/δ). These bounds are uniform over all masks. The full outcome densities are bounded below by 1/16 by the gain bound and w=1/2. Each density difference after integration has support of width h in u and magnitude at most a constant times h²δ or h²/δ, respectively. Thus KL≤chi-square and the adaptive chain rule bound neighboring divergence by
    const h⁵(Nδ²+M/δ²) ≤ const 2/C₀⁵.
This uses the pathwise rotation budget and includes any use of the setting labels. Choose C₀ large enough for total variation ≤1/4 via the binary divergence bound of LC2277D. Fair neighboring bits incur average error ≥3/8. Each wrong nearest local field costs at least h⁴/(256·64²) by half the local L² separation and the central half-square. Summing over J² cells gives a worst risk lower bound of order
    H² = N^(−2/7) for M≤N^(3/7), and (NM)^(−1/5) above that transition.
Only a lower bound is claimed for sublinear budgets. Its ratio to N^(−2/5) is δ^(−4/5), unbounded on any subsequence M/N→0. Together with D this proves necessity and sufficiency of a linear cap for the calibrated power. It is specific to the two allowed settings and unrestricted gain fields. It is not a lower bound for spatially constant electronics or a different analyzer.

## AS2283F · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the relabeling for every binary record, the tangent inversion and budget balances. No shot threshold inferred.

## AS2283G · NO-GO · Unknown spin sorter
If the complementary X₁ sign is independently flipped with probability (1−a)/2, only the terms carrying r acquire factor a. At one length even both raw settings now depend on a w cos x and w sin x. Take x=arctan(1/8), x'=arctan(1/7), w=3/4, w'=w sin x/sin x', a=1/2, a'=a tan x'/tan x, η=1 and d=0. Both products agree, w' lies in [1/2,1], and a'=4/7. Any common g,k give the same two record laws. The observed marginal r remains fair in both worlds. Hence swapping the timed axes alone cannot certify the fidelity of the unresolved sorter.

## AS2283H · OPEN · Physical boundary
Next test whether the opposite-spin constraint or repeated local readout can supply a calibration of the complementary sorter. The present proof assumes an exact quarter-turn and a stable spin-independent coincidence aperture. It does not certify detector construction, arbitrary source sectors or positive-energy pulse synthesis.
