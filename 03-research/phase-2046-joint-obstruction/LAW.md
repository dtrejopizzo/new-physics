# A witness against the entire common-cap relaxation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CS2040C–E](../phase-2040-coupled-support/LAW.md), [prior identity](../phase-2045-signed-risk/LAW.md). Unequal endpoint weights, slab choices and harmonics were selected during exploration. Priority open.

## JO2046A · PROVED · Which relaxation?
Fix the signed PR2035A path of SR2045A at one phase. Take the two single-port sets separately (allowing independently chosen clocks and splitters), their arbitrary supporting inequalities and all simultaneous CS2040E common-cap cuts for either sign and all eligible slopes. Include arbitrary positive rescaling of each objective before forming the cap. Require valid four-cell probabilities. Denote by V the supremum of cell Fisher information on this relaxation. The target method uses V or any pointwise upper bound in SR2045C. It discards a common Gram constraint. The exact dual CS2040B is outside this test.

## JO2046B · PROVED · Duplicated port
In endpoint coordinates take a row with moduli √m w and √m(1−w), 0<w<1, relative phase φ with cos φ=−z, 0<z<1. Either sine sign is allowed. Set
    l=2w(1−w), U=.11, p=1−l+lUz,
    m=1/(p+√(p²−(1−2l)(1−U²))).
At U=0 the denominator is one and it increases with U. Thus m≤1. One row alone is physical: split with probabilities w,1−w, recombine with moduli √(mw),√(m(1−w)) and fill the row norm from a background-only input. Use delays 0,1 and clock zero. Copy its two real statistics into both ports. There is no assumption of a physical joint realization.

## JO2046C · PROVED · Uniform angular inequality
For every α and 0≤u≤U,
    m(1−l+l cos(α−φ)) ≤ (1+u cos α)/(1−u²).
Indeed put h=m(1−u²). The maximum over α of h l cos(α−φ)−u cos α is √((hl)²+u²+2hlu z). Compare with 1−h(1−l)>0. The squared difference of the latter and the former (difference of squares), divided by 1−u², is
    1−2m(1−l+lu z)+m²(1−2l)(1−u²).
It decreases to zero at U by B. Reflection handles the conjugate row.

## JO2046D · PROVED · Every cut simultaneously
For any eligible signed functional the endpoint majorizer of CS2040C has equal diagonal M_j and cross entry of modulus M_j with cosine ≤−s. Evaluating it on B gives at most M_j times the left side in C for the corresponding α. A vanishing cap gives a nonpositive functional. Hence each contribution is at most M_j(1−us)/(1−u²), and their sum obeys CS2040E even before inflation to a common M. This holds for the same witness regardless of the pair of slopes or multiplier. Consequently intersecting those cuts, including their positive combinations, cannot remove it.

## JO2046E · PROVED · Lower witness for the relaxed supremum
Write the endpoint excess form with diagonal a,c and cross term e+ig, and its fixed-setting derivative with entries b,d,f+ih in the convention of SR2045. Choose the phase sign giving
    t=m(aw²+c(1−w)²−l(ez+g√(1−z²))),
    v=m(bw²+d(1−w)²−l(fz+h√(1−z²))).
For background k=.054, j=1−k, the four cells are j(j−2t), k(k+2t), kj+(1−2k)t twice. Positivity follows from H. Thus V is at least
    4v²(j/(j−2t)+k/(k+2t))+2v²(j−k)²/(kj+(1−2k)t).
Negative phases conjugate the row and reverse derivatives. The row can vary between slabs because this is a pointwise supremum. No derivative of its selection enters.

## JO2046F · NO-GO · All Dirichlet priors
With x=πθ/1.6 use the auxiliary function
    φ₀=cos x+.048 cos 3x−.0028 cos 5x+.0002 cos 7x.
Inside the interval it is positive since |cos((2n+1)x)/cos x|≤2n+1 by the sine addition formula at π/2−|x|. Section H bounds 100000 V−4φ₀''/φ₀ below by 150.167475. The square completion of SR2045E therefore gives, for every normalized real H¹₀ prior amplitude, an inverse denominator below .006659232 rad². This is strictly below the .006669 storage certificate at .996 survival. The restriction is on what this particular information argument can certify, even at exact continuum resolution.

## JO2046G · OPEN · Consequence
The direct risk ordering remains unresolved. A stronger argument must change the relaxation, the nuisance or score method, or the stored upper bound. Test unequal diagonal majorizers with the shared delay measure before integrating. The earlier physical lower bound .006379 stands. No universal thermodynamic ceiling follows.

## JO2046H · NUMERICAL · Certificate
[Code](checks/control.py), [output](experiments/control.txt). Retain the SR2045 padded endpoint coefficients and outward integer intervals at scale 10¹⁰. On slab i of width .001 use z in {.12,.14,.16} and w in hundredths within one integer of 48+floor(27i/1000). Take the maximum of nine lower bounds. For X=cos(2x) use monotonicity and alternating Taylor bounds through degrees 22 and 24 at the endpoints with outward π. Ratios of odd cosines to cos x start at 1,2X−1 and follow the recurrence next=2X current−previous. Multiply the three coefficients by 9,25,49 respectively in the curvature numerator and by the common π²/.64 after division. The minimum lower enclosure occurs on slab 183. Balanced rows and the third harmonic alone were exploratory choices that did not certify the desired obstruction.
