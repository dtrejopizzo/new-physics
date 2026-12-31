# CLOSED · Rail-safe endpoint obstruction

## Record check

[362-1](../phase-362-partial-accumulation/FINAL-MEMO.md) reopens with a terminal amplitude constraint. [Search](bibliography/). Priority OPEN. This is an analytic argument for the same attained global optimum, 0<D≤4. The test perturbation changes the terminal value. It requires a free endpoint within the closed rails, not a separately prescribed reset value.

## RAI1 · PROVED · A uniform-in-scale lower bound even at a rail

Fix an index, write u for its command and p=K*G for the switching weight of SWJ1. Use γ>0 from PAC2 for this code and decoder. For every sufficiently short suffix [D−L,D],

    max |p| ≥ c L⁵,     c=γ S/(8·512² a² b²)>0.

Here a,b are the two time constants and S the slope cap. At the upper rail replace the suffix by the line of slope −S starting at the actual left value. Its difference δ from u is nonpositive, is at most 2S-Lipschitz and has final magnitude at least SL. For small L this line stays above the opposite rail. Reflect for the lower rail. At an interior final value both lines are feasible for small L, and at least one has final deviation ≥SL. The difference has constant sign in either case. These changes tend to zero uniformly, hence meet PAC2's small output requirement. No permission to move through a rail or to make a discontinuity is used.

On the last L/4 the magnitude is at least SL/2. On the last L/8 the convolution therefore has magnitude at least (SL/2)(L/8)²/(4ab) = S L³/(512ab), by the short-time impulse lower bound of PAC3. Consequently

    γ S² L⁷/(8·512² a² b²) ≤ −∫ p δ ≤ S L² max |p|,

where the right bound uses |δ(t)|≤2S(t−D+L). This proves the claimed lower bound with the stated constant.

## RAI2 · PROVED · Switching cannot fill all small relative scales

Suppose u fails to be finite-piece in every terminal neighborhood. By SWJ1, p and its derivatives through order four vanish at D. Write B=Lip(p''''). Then |p′|≤B L⁴/24 on this suffix and B>0 by RAI1. At a maximum of |p| there is a one-sided interval within the suffix of length θL, θ=min(1/2,12c/B), on which p has constant sign and magnitude at least c L⁵/2. Indeed one side of the maximum has available length at least L/2, and the derivative estimate bounds the change. SWJ1 makes u the appropriate endpoint cone envelope on this interval. It consists of at most three affine pieces. Hence every sufficiently short suffix contains a **single affine stretch of length at least θL/3**, allowing rail plateaus. In particular a sequence of actual successive slope changes tending to D with consecutive remaining-time ratios tending to one cannot account for terminal accumulation: all gaps in a sufficiently late suffix would then be smaller than this fixed fraction. This is weaker than PAC3's consecutive-gap estimate off the rails.

## RAI3 · PROVED · Terminal differentiability excludes accumulation

Write G=K w for a fixed linear combination w of command differences. If u accumulates at D, SWJ1 gives w(D)=0. Put

    M(L)=sup_{D−L≤t<D} |w(t)|/(D−t).

This is bounded by Lipschitz continuity. From the fourth-order equation and the vanishing jet,

    p(D−L) = [1/(6a²b²)] ∫₀ᴸ (L−s)³ w(D−s) ds + O(L⁷).

Indeed the terms (a²+b²)p″−p in the numerator have magnitude at most B[(a²+b²)L³/6+L⁵/120]. Multiplication by L⁴/(24a²b²) bounds the error uniformly on the suffix. The main term is bounded by M(L)L⁵/(120a²b²). Thus RAI1 forces liminf M(L) ≥ 120a²b² c. In fact

    limsup w(D−s)/s − liminf w(D−s)/s ≥ 120a²b² c    as s decreases to zero.

For if the liminf were strictly positive or the limsup strictly negative the positive integral kernel would force p to have fixed strict sign on a final interval, contradicting SWJ1's envelope rule. The limiting range must therefore straddle zero and its largest absolute endpoint is at least the stated bound.

Consequently an accumulating index needs a nonconverging terminal difference quotient in its driving combination w. If every command has a left derivative at D, **every command is finite-piece on a common terminal neighborhood**, taking the minimum of twelve positive neighborhood lengths. A derivative here means convergence of the endpoint secant, not continuity of the instantaneous slope. More locally, if the other eleven commands are regular near D, an isolated accumulating command must itself have nonconvergent terminal secants and nonzero coefficient in w. For u(D)=P those inward secants (P−u(D−s))/s lie in [0,S]. There is no inference that such secants always converge.

## OPEN

Determine whether the required terminal oscillation can occur under the full optimality equations. The relative gap bound alone permits geometric accumulation and gives no interior switch count.
