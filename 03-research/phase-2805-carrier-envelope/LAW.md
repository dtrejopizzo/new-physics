# Carrier-uniform precision bounds
## Record check
[Screen](bibliography/), [storage](../phase-2804-lorentzian-bank/LAW.md), [plane law](../phase-2774-fisher-planes/LAW.md), [paid experiment](../phase-2778-paid-visibility/LAW.md). Reopen 2804-7. Grid, weights, rounding and path chosen after exploration. A preliminary .237 path factor failed exact comparison and was raised to .238.

## CE2805A · CONDITIONAL · Model
Use sharp SG2777B columns F on the aperture, PV2778 commands, 90000 informative shots, blank guards and exact aperture rows from LB2804 at b=3.5, η=.8. Allow all reflection-real orthonormal planes V with derivative Gram after carrier removal bounded by 5b⁴/16 times identity. The two sine case uses the same arbitrary carrier on both sines. Work on independent copies with classical feedback, allowing collective processing of retained outputs. Finite bank errors and thermal transfer are outside this calculation.

## CE2805B · PROVED · Harmonic score
Set W=V*F and h(W)=|det W|/||W||_F, zero at zero. The endpoint single mass in FP2774B is at least .4||W||_F². Indeed if midpoint eigenvalues are below .5, tr M−2det M is increasing in each, and M≥.4WW*. Substitution cancels the determinant correction. Otherwise one eigenvalue is in [.5,.8] and the other in [0,.8], giving at least .32 by rectangle corners, enough by E. Thus midpoint information I≤1.6h². The function h is increasing in each singular value. Its gradient in singular values s,t has components (t³,s³)/(s²+t²)^(3/2), norm at most one. Singular values contract Frobenius distance in Euclidean norm by the trace inequality (expand squared distance and bound the cross trace by the sorted singular product sum). Continuity handles zero.

## CE2805C · PROVED · Weighted inverse
Remove carrier by multiplying both V and F by exp(iω(t−1/2)). Let X_k be the two-column Gram contributed by normalized sine k of the rotated F. For t=1,...,25 set l_k=1+t(.00986 k²−.04690). These positive weights are below 1+t((πk)²−5b⁴/16)/1000. Thus weighted V is contractive by the Dirichlet form and Parseval. Factoring W through that contraction gives

    W*W ≤ Σ X_k/l_k ≤ Σ_{k≤8} X_k/l_k + (F*F−Σ_{k≤8}X_k)/l_9.

For the sine plane use X₁+X₂ directly. Evaluate h via sqrt(det/trace) on these upper Grams. The best weight can vary with carrier. Off grid use the same rotated V at the nearest grid point, still feasible in demodulated coordinates. Spacing .02 gives h error at most .005||F||_F < .0025.

## CE2805D · PROVED · Exterior and rounding
Use [2792 profile polynomials](../phase-2792-clamped-plane/LAW.md) with L² error below 10⁻¹⁶ per column, adding that perturbation to h after the polynomial calculation. For |ω|≥40 integrate by parts against demodulated V with zero traces. The derivative synthesis norm is below 7, hence ||W||_F≤(7·.5+4.4)/40 for the polynomials by E. Use h≤||W||_F/2.

On the grid put y=2t−1 and expand each polynomial in (−iy)^j. Its integral against exp(iuy) with measure dy/2 uses moments of (iy)^n, giving sign (−1)^((n−j)/2) for even n+j and zero otherwise. For u=ω/2±kπ/2 the sine coefficient up to common phase is the sum (odd k) or difference (even k) divided by √2. At |u|≤33 the degree-179 exponential remainder times the coefficient sum is below 10⁻²². Rounded moments and backward Taylor recurrence divisions cost at most 2 exp(33)·10⁻⁴⁸. The π approximation changes u by less than 10⁻³⁷, costing less than 10⁻³³ by the coefficient sum. Conversion to 10⁻¹⁵ units and the rounded inverse square root give coefficient error below 6 such units since each transform has magnitude below .5 by Cauchy. Each product then errs by fewer than 15 units. Eight terms, reciprocal weights below 14, tail weight below one and floor divisions cost under 2000 units per entry. Diagonal pads of 10000 (sine) and 100000 (weighted) dominate by row sums. Integer square root truncates h by less than one unit.

## CE2805E · NUMERICAL · Enclosures
[Exact replay](checks/control.py) checks polynomial squared norms summed below .249, derivative sum below 19 and the full grid. Including interpolation and profile error yields h<.138 for sines and h<.193 for the full class. Thus I<.030471 and I<.059599 respectively. The first bound also covers common carrier changes of the minimum derivative plane.

## CE2805F · NUMERICAL · Calibration
Take z=−.32x, v=.8 on |x|≤.35. Then target and pilot slopes are .48 and −.32 with |y|≤.168 and .752. For a reflection-real plane the vacuum and double masses agree at the two endpoints. In the single block with mass p and normalized Bloch vector a+y c, a perpendicular to c by reflection, solving the symmetric score equation gives information p(|c|²+(y|c|²)²/(1−|a|²−y²|c|²)): insert scalar plus Pauli vector and equate scalar and vector parts. Since |a|²+|c|²≤1 this is at most I/(1−y²), also by continuity for a constant pure block. Thus each conditional path information is below .238 times its midpoint ceiling. PV2778E's score argument with prior information below 81 gives risk above .001362999 for sines and .000736595 for the wider class by [replay](experiments/control.txt).

## CE2805G · NO-GO · Certificate scope
The PV2778C sufficient risk expression for the signed circular record at the CL2792 allocation is at least

    [1/39600+(1+7/16+(7/16)²)/50400]/(.64 I).

Indeed the variance ceiling must include the midpoint mass and the guaranteed slope cannot exceed .8 times the signed response per unit y. This exceeds .0029 for every sine carrier even at zero temperature, missing the .002028031 target. This rules out that certificate only. The minimax floors in F are lower than the target. OPEN — exploit the sea contribution discarded in B or improve the estimator before deciding global feasibility.
