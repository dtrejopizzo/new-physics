# CLOSED · One intermediate extraction changes the long-block rate
## Record check
[Screen](bibliography/). Reopen [1666 C](../phase-1666-strong-control/FINAL-MEMO.md). Two segments and all reported instrument settings were selected during exploration after testing stationary monitoring. Priority OPEN.

## PM1667A · PROVED · Repeated monitoring
Keep the ideal central Bell experiment, H=3/5. Use controlled ±θ rotations and the departing Ly record of [1663](../phase-1663-ramsey-memory/FINAL-MEMO.md). Ignoring those readings for the X statistic, memory transverse coordinates (P,Q) transform to (cP−bxQ,cQ+bxP) at source parameter (x,0), with
    c=(3 cos(2θ)+5 cos(1.2θ))/8, b=3(sin(2θ)+sin(1.2θ))/8.
This follows by tracing the two paths, orienting Q for positive slope. Write the coordinates just before a memory measurement as (u,v). Measure sign s=±1 by the positive square roots of (I+s m σ_Q)/2 with 0<m<1. Rotate by −sφ in the plane, writing r=√(1−m²), f=cos φ, g=sin φ. The unnormalized weight and transverse coordinates before this rotation are
    (1+s m v, r u, v+s m)/2
by diagonalization in the Q basis. The averaged outgoing coordinates are (r f u+m g,f v). The measurement is full rank on both branches and the same qubit continues.

For repeated monitoring initialize (p,0), p=m g/(1−r c f), stationary at center. Put a=c f and K=m c(m f−r c p g). The sign mean derivative at step i is m b p(1−a^i)/(1−a) by the averaged recursion. The central lag-j correlation for j≥1 is K a^(j−1): weighting the outgoing state by its sign leaves Q coordinate m f−r c p g and zero trace, then intermediate channels contract Q by a. Thus for 0<a<1 and K≥0 the per-use X information lower from the sum of N signs is
    [m b p (1−1/(N(1−a)))/(1−a)]² / [1+2K/(1−a)]
when the slope lower is positive. This charges autocorrelation.

For Y, the departing mean conditional on any past is the same on both paths by spin symmetry, hence independent of memory populations and coherences. At zero it vanishes, so the sum variance adds even under feedback. Its per-use information lower from [1659 A](../phase-1659-noisy-carry/FINAL-MEMO.md) and 1656 B is
    [.25cos(2θ)+.4cos(1.6θ)−.05cos(.4θ)]² / [.6+.1152 sin²(.6θ)].
The two lower bounds add for the trace by separate score Cauchy, without any independence between records.

Take θ=10 arctan w, m=sin(2 arctan(13w)), φ=2 arctan(12w). As w tends to zero with Nw² tending to infinity, c=1−120w²+O(w⁴), b=12w+O(w³), m=26w+O(w³), g=24w+O(w³) by Taylor on a neighborhood of zero. With A=26²/240, B=24²/240, p tends to P=2√(AB)/(1+A+B). The lower tends to H(1+R) with
    R=4AP²/[(1+B)²(1+4(A−√(AB)P)/(1+B))]=20563920/52928327 > 1/e.
The sign and slope conditions hold eventually since A>√(AB)P and 1−a is asymptotic to 120(1+B)w². This exceeds the terminal limit but uses a reading per step.

## PM1667B · PROVED · One partial reading suffices
Start instead with (1,0). Use two segments of L arrivals each. At the midpoint perform the same sign instrument and rotation with m=sin(2 arctan .72), φ=2 arctan .76. At the end measure Q sharply. No other memory readings. Denote C=c^L and D=L b c^(L−1), the contrast and phase derivative of a segment. The first sign has slope mD. The averaged midpoint P is r f C+m g and Q slope is f D. The second sign therefore has slope D(C f+r f C+m g). Their central correlation is C(m f−r C g) by the sign-weighted state above. Both signs have mean zero. Their sum yields the per-use X lower
    (D²/L)(m+C f+r f C+m g)² / [4(1+C(m f−r C g))].
The Cf term transports the first derivative through the partial instrument. A measure-and-prepare policy with only classical carry is already covered by the full-reset converse of 1666.

Set w=.43 here and z=2θ=√(2w/(HL)). Then C tends to exp(−w) and D²/L tends to 2wH exp(−2w) by the unit-spectrum Taylor bounds below. Y tends to H. The limiting joint trace lower exceeds .830525 versus the exact .820728 rounded terminal limit. Even a single partial intervention can outperform any sublinear number of complete measure-and-prepare resets asymptotically. This leaves 1666 intact because the midpoint instrument passes quantum information on each branch.

## PM1667C · CONDITIONAL · Finite comparison
[Exact replay](experiments/local.txt). For regular monitoring, sine and cosine multiples are rational by double angle. For the split, 1−w/L≤c≤1−w/L+z⁴/24 and b≥z(H−z²/6) by unit spectral support. For L≥25000 the contrast lies between exp(−w−w²/(L−w)) and exp(−w+w²/(6H²L)) by the log series. The check brackets these by odd and even Taylor sums on [0,1] for the negative exponent, uses c^(L−1)≥C, and bounds correlation from above termwise. Y uses the conservative double commutator lower (H−2θ²)²/(H+2θ²). The zero-length row denotes the analytic limit. The 1666 comparator includes the midpoint full reset and terminal readout, even permitting adaptive timing.

At 50000 uses the split lower is .830428 and the two-reading upper .870830. At 100000 they still overlap. At two million uses the split lower .830523 exceeds the upper .828309. That illustration is outside the experimental budget. These are local Fisher bounds with ideal control and known parameters. They do not certify a finite-budget separation, a Gaussian collective advantage or a universal memory law. Next optimize the intermediate instrument and compare at matched finite resources. All gates OPEN.
