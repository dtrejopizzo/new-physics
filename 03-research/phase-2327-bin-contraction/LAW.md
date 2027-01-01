# Direct estimation of a fixed aperture bin
## Record check
[2326 D](../phase-2326-common-carrier/LAW.md) separated a fixed event. Project and context search for scalar thermal rates and late-bin probability found no matching direct estimator. [Screen](bibliography/). The scale-dependent linear correction was selected to avoid paying the finest calibration slope on every tuple.

## BC2327A · CONDITIONAL · Target
Keep 2326A with unknown stationary temperature in a fixed compact positive interval and use q there. No phase comparison is needed. Center each edge using the effective profiles of 2323B, without learning the shifts. Work up to fixed log powers, write α=arctan(θ)/π and use expected absolute loss.

## BC2327B · PROVED · Separation
The minimax risk is bounded above by n^(−min(1/6,2α/5)) up to logs. Thus for every θ>1 the bin admits a strictly faster polynomial rate than the minimax full edge-relative state rate n^(−1/10). Together with 2326D this gives the exact bin power 2α/5 through θ=tan(5π/12)=2+√3 inclusive. Above that temperature only the interval [1/6,2α/5] for possible logarithmic decay powers follows here. The statement compares worst-case risks on the same input class.

## BC2327C · PROVED · Contract before sampling
Estimate two unnormalized product effects, the late projection times identity and identity times identity. Use [2311 C–E](../phase-2311-thermal-power/LAW.md) increments with largest ordinary ket and bra scales i,j (one when absent), m=min(i,j), M=max(i,j), P=mM and shifted index sum b. Each full tuple contributes at most C exp(−αb)/P by trace duality. This bound precedes expansion of shifted summands. After expansion factor out exp((1−α)b), with polylog overhead in all bounds. Each remaining one-variable map L has bounded L² norm. Ordinary maps are adjacent differences of hat interpolants. Shifted summands are rank one with bounded input and output heights and bounded input slope after factoring out the indicated exponent: in 2311C divide the output by exp(−αb_leg) and input by exp(b_leg), without dividing by a possibly small output norm. Thus each L* maps L² to H¹₀ with norm O(M) and bounded functions to functions of bounded height and slope O(M). For hats these follow by bounded overlap of normalized columns, differentiation of the analysis hats and the O(1/√k) column L¹ norms at scale k. There is no derivative on the indicator.

For each rail the contracted form is L_bra* B L_ket with B its output projection. Expand the side with smaller global scale m, using the unitary Fourier rotation of 2311D. It has O(m) bounded input rows and bounded output columns in sup norm by overlap and rotation entries O(1/√k); a shifted side has just one. Apply the opposite adjoint to each projected column to get a bounded row of slope O(M). Thus the product effect is a sum of O(m²) product matrix elements with bounded test heights, zero endpoints and slopes O(M). Every term is measured by the polarization and flag-weighted blank subtraction of 2312C and 2309B. Sample a uniform label within the tuple, with inverse weighting. Tuples, separated summands, effects and correction types have only polylog total overhead.

## BC2327D · PROVED · A slope budget per tuple
Use the stopped pilot A and quadratic inverse correction Y of [2314 B–G](../phase-2314-detail-sketch/LAW.md), renaming its pilot to avoid conflict with P. Restrict to P³ exp b≤√n, so m≤n^(1/12). For each dyadic m form the post-pilot linear synthesis X_k of 2314C through dyadic k comparable to n^(1/5)/√m. All these estimates can use separate private labels with logarithmic overhead. The same calibration epoch and monitor suffice. Use inverse A on all legs plus four separate terms with one replacement

    −(X_k−A)/A² + Y/A³

and conjugate as appropriate. The slope of X_k is O(1+k³/√n) on the concentration event. Indeed 2313D gives pointwise variance O(k⁴) and the individual synthesis increment is O(k³) by inverse index probability and bounded rotated height. Concentrate at the O(k) knots, divide by the monitor as in 2314C, then difference adjacent knots at cost k. The deterministic interpolation is Lipschitz and k⁴/n≤k³/√n. Heights remain bounded. Use observable fallback caps as in 2314. The Y slope is bounded by 2314F.

The per-entry root sampling error before label cost is at most M(M+1+k³/√n)/√n by the two rail scalings of 2314G, since at most one rail has a rough correction. After multiplying by O(m²) this is bounded by

    C [P²/√n + P n^(−2/5)],

since m² M k³/n ≤ C M √m n^(−2/5). This variance argument includes random label choice, via the second moment of the inverse-weighted score. The common predictable signal factor is retained until final normalization.

## BC2327E · PROVED · Calibration after summation
For a single replacement first sum the labels exactly in its conditional mean. The residual multiplier on that leg has expected pairing against any pilot-fixed H¹₀ test bounded up to logs by

    C (√(k/n)+k^−2+n^−2/5) ||test||_{H¹} ≤ C m n^−2/5 ||test||_{H¹}.

This uses 2314C at k, 2314F for Y, and the cubic pilot remainder of 2314G. The fixed true profile and pilot inverse factors are Lipschitz. To see why no m² is needed, take a filtered pure amplitude f. On the active variable the opposite contracted operator maps to H¹₀ with norm O(M) by C, also with the other variable as Hilbert spectator. All remaining pilot multipliers and maps are bounded on L². Pair this output pointwise in the spectator with f carrying the remaining input multipliers. The scalar test has H¹₀ norm at most C M ||f||_{H¹}² by the one-dimensional Hilbert-valued Sobolev product bound (differentiate each factor and use H¹ into sup on the other). The adjoint case is identical by conjugation. Average over the energy-bounded ensemble. A random integrated signal gain only multiplies the result by a bounded scalar. This proves total single-replacement bias O(P n^−2/5). Terms with two or more exact pilot residuals were omitted. By the weak and sup pilot bounds of 2314G and the spectator argument there they cost at most O(m² M n^−1/2) even with the crude label count, within the sampling bound. These are expectation estimates on the good event with bounded normalized fallback on its complement.

## BC2327F · PROVED · Allocation and normalization
Restore the shifted factor. Retain only

    P³ exp b ≤ n^1/2,     P² exp b ≤ n^2/5.

Omitted tuples cost at most the claimed order by exp(−αb)/P. For retained errors use

    2 log P+(1−α)b ≤ max(2/3,1−α)(3 log P+b),
    log P+(1−α)b ≤ max(1/2,1−α)(2 log P+b).

These give powers min(1/6,α/2) and 2α/5 respectively. Use [2322 C–E](../phase-2322-blind-thermometry/LAW.md) for the estimated temperature. In particular the modified profile moments are exact for its proxy profile, the O(n^−1/2) return to the actual profile costs at most O(m² n^−1/2) per normalized summand sum, and the pre-truncation inverse comparison costs O(n^−1/2). Use the fitted α in the bounds, with only logarithmic losses as there. The two estimates share the same positive bounded-below scalar by private inverse weighting throughout the signal epoch. The gated mass floor gives a known positive lower bound on the scaled denominator. Divide real parts after flooring that denominator at half the bound and clip to [0,1]. The absolute ratio error is bounded by a constant times the sum of both errors since the true ratio lies in [0,1]. This proves B.

## BC2327G · NUMERICAL · Controls
[Checks](checks/control.py) verify finite contraction identities and rational exponent grids. They do not prove asymptotic bounds. The residual high-temperature gap and independent proof and priority audits remain open.
