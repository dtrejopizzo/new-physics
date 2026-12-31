# CLOSED · Collective reconstruction with multiscale drift
## Record check
[Screen](bibliography/). Reopen [1618 B–C](../phase-1618-smooth-mixture/FINAL-MEMO.md) by pricing moment cancellation separately on each internal gap. Logarithmic powers selected after summation. Priority OPEN.

## DD1619A · PROVED · One admissible prior
Keep the 1618 incident two-disk product model, no cuts, no independent phase standard, curvature κ in (0,1/4] radians per slot squared. Write B=1/κ, H=log(eB), b the least even integer ≥16√B and L=b². Use the independent initial angles and coarse-block accelerations of 1618 A with length L and W uniform on [−κ/8,κ/8]. Add independently on every fine block of length b the offset acceleration
    (4V'/b²) sign(center−t)
with V' uniform on [−π,π]. Finally on every aligned dyadic interval of 2^j fine blocks, 0≤j≤floor(log₂(2b)), add a constant independent acceleration uniform on [−κ/(4K),κ/(4K)] where K is the number of levels. All grids start at zero and extend past the sample. Integrate twice. The total absolute acceleration is at most
    π/L+4π/L²+κ/8+4π/b²+κ/4 ≤ κ.
Thus every path is admissible by the triangular kernel argument.

As in 1618, each run of consecutive occupied coarse blocks must balance signed count and time sum. Within it each run of consecutive occupied fine blocks must balance signed count by the empty fine block offset averages. Fix a coarse run with m signed times in q fine runs. Then q≤m/2. Each internal gap contains g consecutive empty fine blocks with 1≤g≤2b because no whole coarse block is empty inside. Choose an aligned dyadic interval inside of size ≥g/4 in fine blocks (take the largest power of two ≤g and halve once if necessary). All choices across gaps are disjoint.

Let D be the signed time sum in the suffix of fine runs after that gap within the coarse run. The chosen acceleration acts on all subsequent occupied times via an affine ramp of slope equal to acceleration times duration. Later coarse runs cancel, and the suffix has zero signed count. Thus its squared characteristic factor is bounded by
    w(g,D)=min(1,(16KB/(gb|D|))²)
with value one for D=0. This uses the magnitude bound on sinc. The product over chosen gaps bounds the squared modulus even when other dyadic intervals cross several coarse runs: all unselected independent factors have modulus at most one. No independence of whole coarse runs under the added field is assumed.

## DD1619B · PROVED · Weighted enumeration without a body cutoff
For m≥6 the total weight for one coarse run, summing all locations in N slots and using only the above gap factors, is ≤
    C^m N b^(m−2) H^(m−2).
Indeed fix sizes r_i≥2 summing to m and signs in at most 4^m ways. Use N choices for the initial time. Specify each internal suffix D_i, setting D_0=D_q=0. Each fine run has signed time sum D_(i−1)−D_i. Relative to its first time this sum is unchanged by count balance. Choose the r_i−2 middle offsets in increasing order from at most r_i b integers, costing ≤C^(r_i) b^(r_i−2) by the binomial bound. The last offset is determined by the signed sum since its coefficient is ±1. Reject invalid choices. Once a run ends, its last fine block, the gap g and the next first residue modulo b determine the next initial time exactly.

For each internal gap the total cost including that residue is at most
    b Σ_{g=1}^{2b} Σ_{D integer} w(g,D)
    ≤ C b Σ_g (1+KB/(gb)) ≤ C b² H².
The one includes the unsuppressed zero suffix. Sum inverse squares outside the central interval for the first inequality. Multiplication gives b^(m−2q) (b²H²)^(q−1) up to exponential constants, proving the claim.

For m=4 ignore all added fields and retain the coarse W estimate of 1618 B, giving C N B H since L is still Θ(B) and the uniform width changed by a constant. These bounds multiply across separated runs because coarse W factors localize by affine balance, and chosen dyadic factors for larger runs use separate variables. This special fourth-order treatment saves a logarithm.

## DD1619C · PROVED · All fixed sublinear powers
Let s=u² for disk pair (u,0). In the normalized tracial likelihood expansion of 1618 B the squared distance of the mixture from the null is at most exp(T)−1 with
    T ≤ C N B H s⁴ + N Σ_{m≥6} C^m s^m (bH)^(m−2).
Here T denotes the single-run sum including s per occupied time. The exponential follows by discarding geometric restrictions between runs and dividing by the factorial of their count. When b s H^(3/2) is sufficiently small, successive terms form a convergent geometric majorant and the sixth term divided by N B H s⁴ is O(b² s² H³). Thus choose
    s=c min((NBH)^(−1/4), 1/(√B H^(3/2)))
for small absolute c. The trace distance is at most 1/2. Nearest-target testing as in 1618 C forces worst squared Frobenius loss for X=zz* at least a constant times
    min(1/√(NBH), 1/(B H³)).
The nuisance prior is supported entirely on deterministic admissible paths. This covers collective readout and arbitrary common channels.

Combining [1616 C](../phase-1616-hidden-resets/FINAL-MEMO.md) and [1617 B](../phase-1617-lag-products/FINAL-MEMO.md), for B H⁵≤N the matching minimax order is
    Θ(1/N + κ⁴ + 1/√(NBH)).
Achievability assumes independent calibrated bounded local vector readings as there. In particular B=N^α for any fixed 0<α<1 eventually qualifies since any fixed positive power dominates log⁵ N. For α=3/4 the order is N^(−7/8)/√log N. For B log(eB)≥N the regular floor matches the upper by 1617 (including its cap at N). Between these ranges a logarithmic gap remains. The argument gives no exact constant, thermal calibration law or universal principle.

## DD1619D · NUMERICAL
[Finite controls](experiments/local.txt) test 16384 aligned gap choices and reconstruct signed configurations up to 16 slots, including zero suffixes. The small grid tests combinatorics independently of the asymptotic block constants. Next test if near-linear curvature scales require different estimators or stronger prior bounds. All gates OPEN.
