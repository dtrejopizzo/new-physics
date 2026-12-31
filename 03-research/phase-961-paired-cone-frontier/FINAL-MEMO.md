# CLOSED · Exact paired-cone frontier through the clipping transition

## Record check

[960](../phase-960-clipping-certificate/FINAL-MEMO.md) ruled out unrestricted signed extrapolation. Here [954](../phase-954-weighted-recovery-frontier/FINAL-MEMO.md) supplies a lower bound for each pair using the same recovery, and a common adversary matches every azimuth. [Design](DESIGN.md), [sources](bibliography/). No priority claim.

## PCF1 · PROVED · Geometry and full law

Keep the fixed faithful memory, tracial trusted spin and arbitrary accessible inclusion of 953. Choose an axis e and any finite list of perpendicular unit vectors v_j. Give directions c e ± s v_j equal weights within each pair, with arbitrary positive total pair weights summing to one. Here c²+s²=1 and 0<s²≤1/3. The directions need not be coplanar. At delayed bias threshold t in [0,1] the worst best common root fidelity of 956 equals

    L(t) = [(1+t/c)^(3/2)+(1−t/c)^(3/2)]/4        for 0≤t≤c,
    H(t) = (1−q)^(3/2)+q^(3/2)                       for c≤t≤1,
    q = [1−√((t²−c²)/s²)]/2.

Square these quantities for the squared frontier. The degenerate s=0 case is the single-axis law of 954. This result is uniform in the number, distribution and choice of azimuths under the pairing assumption.

## PCF2 · PROVED · Low branch from the clipped cubic

For one pair the spectra of WRF1 are ±x,±y with x=c cos β+s sin β and y=|c cos β−s sin β|, 0≤β≤π/2. For a,b≥0 put g(x)=(a+bx)_+³+(a−bx)_+³ on x≥0. Then g(x) is increasing and concave as a function of x³. Indeed g'(x)/x² equals 12ab²/x below bx=a and 3b(a/x+b)² above, decreasing weakly with matching limits at the join. Constant and zero intercept cases follow directly.

We have x³+y³≤2c³. When c cos β≥s sin β the half sum is c³ times

    u³+3(s/c)² u(1−u²),   u=cos β.

This increases on [0,1] since (s/c)²≤1/2, by evaluating its affine-in-u² derivative at both endpoints. In the other region exchange sine and cosine: the normalized expression is k³ v³+3k v(1−v²) with k=s/c, v=sin β. Its maximum on [0,1] is 2k/√(3−k²)≤1 by differentiation. Thus Jensen gives g(x)+g(y)≤2g(c) even with clipping.

For target t≤c take a±bc=√((1±t/c)/4). Apply the scalar inequality of 945 to each probability of any WRF1 point with affine values a+bz_i. The summed cubic penalty is largest at spectrum (c,c,−c,−c). The resulting affine lower bound in the score has nonnegative slope and is exact at that spectrum with probabilities (1±t/c)/4 twice each. It therefore also bounds the hull at threshold t, yielding L(t).

## PCF3 · PROVED · High branch and wider cones

The following argument works for 0<s²≤1/2. For a point of WRF1 let P be the probability mass of its two positive slots (include the designated +y slot if y=0). When P>0 write their relative masses as 1−q,q sorted with q≤1/2. Dropping the nonpositive slots bounds the score above by

    P[(1−q)x+q y] ≤ P T(q),    T(q)=√(c²+s²(1−2q)²).

Indeed the two possible signs inside the absolute value give scalar products bounded by T(q) and √(s²+c²(1−2q)²) respectively. The cost is at least P^(3/2) H(T(q)). At P=0 the score is nonpositive.

Write v=√(q(1−q)), so T²=1−4s²v² and H(T)=(1−v)√(1+2v). Differentiation gives

    H'(T)=3T/[4s²√(1+2v)],
    sign(T H'(T)−3H(T)/2)=sign(1−2s²(1+v)).

The derivative increases with T. Therefore H(T)/T^(3/2) is minimized at T₀ corresponding to v₀=min(1/2,1/(2s²)−1). Extend H below T₀ by H(T₀)(T/T₀)^(3/2) for nonnegative T and zero at negative T. This piecewise function is convex and nondecreasing by the derivative sign at the join. Its ratio to T^(3/2) is nondecreasing on positive T. Hence it is bounded above at score P T(q) by P^(3/2) H(T(q)). Jensen now bounds every hull point, including mixtures, proving the high branch for t≥T₀. In the main regime T₀=c. For wider cones up to s²=1/2 this still proves the stated high formula from T₀ onward, possibly only at one.

## PCF4 · PROVED · Simultaneous attainment and interpretation

The GMR1 channel is independent of the query list. If the weighted bias is at least t, some pair has bias at least t. The lower proof of WRF2 applies to this same channel and that pair. No simultaneous guessing measurement is assumed.

For the converse choose e as Z. Below c take the Bell mixture (I tensor I+(t/c) Z tensor Z)/4. Every direction in the list has signed memory norm t. Above c use Φ+ and Φ− with masses 1−q and q. The longitudinal correlation is one and both transverse correlation magnitudes are 1−2q, so each direction again has norm t. Use the hidden permutation converse of CRF3. Approximate irrational weights by increasing the achieved bias slightly within the branch. The join and endpoints have rational weights. Thus the lower bounds match uniformly.

Any early classical record gives conditional Bloch vectors r of length at most one. Each pair's average absolute projection is max(c|r·e|,s|r·v_j|)≤c. Correlating the trusted spin with a fair classical sign along e attains c for all pairs. Thus (1+c)/2 is the sharp early-record success ceiling over instances, and the recovery frontier there has squared value 1/2. This is a worst-family statement, not a promise that every experiment saturates it.

At the join the left and right root slopes are 3√2/(8c) and 3c/(4√2 s²). Their ratio (right over left) is c²/s², so the change is strict. For example e=Z, v_1=X, v_2=Y and (c,s)=(12/13,5/13) give four noncoplanar directions and a join at success 25/26. The two branches meet at the same Bell mixture. No detector feasibility follows.

Next address unpaired azimuths and arbitrary widths, where a single adversary may not saturate independent pair bounds. The general post-clipping dimension question remains open.
