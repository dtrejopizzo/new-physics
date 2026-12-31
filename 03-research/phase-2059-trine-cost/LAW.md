# A uniform exclusion for the balanced equatorial trine
## Record check
[Design](DESIGN.md), [screen](bibliography/), [disk test](../phase-2058-score-disks/LAW.md), [effects](../phase-2057-shared-triples/LAW.md), [counts](../phase-2055-clock-compression/LAW.md), [path](../phase-2035-programmable-risk/LAW.md), [interpolation](../phase-2039-parallel-relaxation/LAW.md). The two-region split, convex replacement and feasible pair were chosen during analysis. Priority and independent review open.

## TC2059A · NO-GO · Statement
On IS2049C, at every phase in [−.8,.8], a freely retuned endpoint pair has over 5 percent more path Fisher information than every design with two arbitrary delays in [0,1], three arbitrary clocks in [0,1] and input-weighted row effects
    (I+x_i X+y_i Y)/6,   (x_i,y_i)=(cos,sin)(φ+2πi/3), i=0,1,2.
These effects sum to I/2. This is the balanced equatorial trine with arbitrary orientation. The comparison includes all eight count cells. The competing pair need not use the trine's delays. This eliminates a family in the optimized-report comparison of SD2058A directly, without claiming a bound on every trial report's disk slack. The remaining triangles include unequal weights and nonzero axial coordinates.

## TC2059B · PROVED · A feasible comparator
Use PR2035A–C and write C for its real cross coefficient C₀. Keep b=.054, j=1−b. Set the PR2035B coordinate n to ±1, with (x,nh) parallel or antiparallel to (H,E) and sign chosen so t≤V. This is feasible because h=√(1−x²). Freeze the choice before differentiation. The difference of port excesses and its derivative vanish. The information is
    (H²+E²)[j/(j−t)+b/(b+t)+(1−2b)²/(2bj+(1−2b)t)].
The bracket decreases on [0,.193435] since the magnitude of the last term's derivative alone exceeds j/(j−.193435)². Section H bounds this information below by .001278 for u=1−cos θ below .175 and .001408 otherwise. These are pointwise design bounds. Unknown phase still costs calibration.

## TC2059C · PROVED · Exact optimized report cost
For actual excesses t_i, derivatives v_i and h=b(j−Σt_i), CC2055A gives
    F=Σ_S B(S)/(bj) (Σ_S v_i−b Σ_all v_i)²/(h+Σ_S t_i)
where S is the set of occupied bits, and B(S)=b^|S| j^(3−|S|). With h treated as a separate positive variable this is jointly convex in h,t,v by quadratic perspective. Lowering h or any t only increases it. For nonnegative t the quadratic matrix in v has entrywise nonnegative entries. For distinct i,k condition on other bits in the background average. The cross coefficient up to a positive factor is
    1/r−1/(r+t_i)−1/(r+t_k)+1/(r+t_i+t_k)
with r the denominator excluding i,k. This is nonnegative by convexity of the reciprocal. Thus replacing each derivative by an upper bound on its absolute value increases or preserves F. This step needs the sum over cells.

## TC2059D · PROVED · Continuous clocks
At one output denote its two delayed responses by U,V' (here V' is a name, not a derivative). By PA2039B they are positive scalings r,s of convex interpolants of W₀,W₁ with probabilities a,d of endpoint zero. In fact
    1−1/96 ≤ r,s ≤ 1+.066/4,   .978≤rs≤1.035,
    1≤M=(r/s+s/r)/2≤1.0004,   |D|=|(r/s−s/r)/2|≤.028.
The endpoint squared norms are V±Z, cross real part C and imaginary part ±B. Section H gives .193429<V<.193435, |Z|≤.041, .188≤C≤V, |B|≤.014. Thus each response has squared norm ≤.243 by convexity. Their difference has norm ≤1.017√(.01087)+.027√(.234435)<.12 by subtracting the interpolants first. With x=x_i and y=|y_i| the excess is one third of
    (|U|²+|V'|²)/2 + x Re(conj(U)V') ± y Im(conj(U)V').
Its upper bound before division by three is .243(1+x)+.0072 max(0,−x)+1.035·.014 y using the determinant for the imaginary part. Averaging over i and using Σx_i=0 gives Σt_i<.266 and h≥.03672.

## TC2059E · PROVED · Two replacements per row
Draw the two interpolation endpoints independently with probabilities a,d. Write p=a(1−d)+d(1−a) for disagreement. Replacing interpolants by drawn endpoints preserves the cross term in expectation. For the diagonal average this overstates three times the excess by exactly
    rs (V−C) R,   R=(r/s)a(1−a)+(s/r)d(1−d).
Here R≤1.029p because p−a(1−a)−d(1−d)=(a−d)². Subtract the correction only on disagreement draws, dividing it by p, with zero correction if p=0. The derivative correction to be added there is rs G R/p since V is constant. This gives an exact convex decomposition of each row's value and tangent.
On agreement the corrected value multiplied by three is rs(M+x)(V±Z), with derivative rs(M+x)(±H). On disagreement the corresponding value is
    rs[MV±DZ+xC±yB−(V−C)R/p].
Its derivative is rs[±DH+(x+R/p)G±yE]. Signs may depend on endpoint order. We do not assume positivity of this auxiliary disagreement value.

## TC2059F · PROVED · Simultaneous lower bounds
Let l_A=.149(1+x)/3 and l_B=max(0,.978(.186+min(.193435x,.188x)−.014y)/3). The agreement formula dominates l_A. The disagreement formula dominates the unclipped l_B since .193429−.028·.041−1.029·.005435>.186. If the disagreement lower bound rounds down to zero or less, use zero for BOTH lower bounds. This preserves a convex upper estimate since the true excess is nonnegative. In every case the derivative bounds for agreement and disagreement respectively are
    1.035 Hmax (1.0004+x)/3,
    1.035 [.028 Hmax + .0008 max(−x,1.029+x) + .017165 y]/3.
First lower the actual t to the weighted mean of the certified lower bounds. Apply C to the convex combination over independent replacement choices, retaining the exact corrected derivatives until after convexity. Then increase derivative magnitudes by C. These virtual branches need not be physical.

## TC2059G · PROVED · Orientation and comparison
Relabel and reflect so one maximal cosine has angle α in [0,π/3]. With z=tan(α/2) the three cosines are (1−z²)/(1+z²) and minus half that value plus or minus √3 z/(1+z²). Their derivatives have magnitude at most two. The check covers 0≤z≤1/√3 with 579 intervals of width .001. Left endpoint rounding and replacing √3 by 1.732051 cost less than five millionths (square the adjacent decimals), so padding .002005 suffices. The upper bound on y follows from the least absolute cosine. Section H gives upper bounds .001162 and .001339, respectively. Both lower bounds in B exceed 1.05 times these numbers. Independent labeled randomization among trines cannot exceed their supremum by averaging information. This does not imply an attainable adaptive risk ratio or establish novelty.

## TC2059H · NUMERICAL · Certificate
[Control](checks/control.py), [output](experiments/control.txt). The rational path loop uses PR2035A's endpoint enclosures from its [check](../phase-2035-programmable-risk/checks/control.py), with S there including .9. The 304 intervals cover u since cos(.8)≥1−.8²/2+.8⁴/24−.8⁶/720. Sine magnitude is √(u(2−u)). Interval substitution bounds |H| by .0068 and .0092 on the two regions, |E| by .017165 and |G| by .0008 using cancellation of BE and ZH. Negative phases reflect signs. Row lower bounds round down in millionths, derivative caps up in millionths, and each of eight contributions rounds up in billionths. The loops test both replacement choices for every label. Next attack unequal equatorial weights and the axial component, retaining complex cancellation.
