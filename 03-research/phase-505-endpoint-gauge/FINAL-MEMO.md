# CLOSED · A sharp diameter for endpoint phase ambiguity

## Record check

[504-1](../phase-504-blind-phase-sampling/FINAL-MEMO.md) reopens for a different response model. [Search](bibliography/). Priority OPEN. The rational phase family, moment balancing and threshold test are post-design. No numerical optimization enters this result.

## EPG1 · PROVED · Observation model and lag-only control

Fix any compact positive angular frequency interval with nonempty interior. Sources are arbitrary trace-one positive operators supported in this band, embedded in L²(real time). Use the Fourier convention with negative exponential in the forward transform. Trace distance means half trace norm. Allow exact input energy density from a separate unmasked channel on fresh copies. Assume full time laws, both quadratures and every positive delay in the population experiment. A common repeated output multiplier q(x) as in BPS1 can first be removed using the zero-delay score: divide by the observed time density where positive. The latter is positive almost everywhere since at least one occupied eigenfunction is nonzero entire by the compact frequency integral. Slices are interpreted up to null sets.

First let the residual response multiply ρ(x,x−d) by a unit scalar c(d). Its integral over x equals c(d) times the characteristic function ∫exp(iωd) p_E(ω)dω of input angular frequency. Indeed expand the density operator into pure states and apply Plancherel to translation, with absolute integral bounded by one. The characteristic function is continuous and equals one at zero. Hence c is determined on a neighborhood of zero. The recovered continuum of slices identifies the full state by [CC4](../phase-502-carrier-cancellation/FINAL-MEMO.md). This does not identify c on identically dark slices or give stable finite-sample analytic continuation.

## EPG2 · PROVED · Endpoint diameter upper bound

Instead let the residual factor be exp(i[θ(x)−θ(x−d)]) for an unknown continuous real mask with |θ|≤α after removing a constant. This is equivalent to observing the time kernel of M_θ ρ M_θ* with M_θ multiplication by exp(iθ). No band filter is inserted after this operation. The endpoint channel is separate from the trusted input energy measurement. Equality of the records implies equality of the masked states by the change of variables (x,d) to (x,y), Hermiticity and Fubini. Conversely equal masked states and equal input energy laws suffice even for adaptive schedules of these measurements.

Let Δ(α) be the supremal trace distance between inputs compatible with a common record (allowing different admissible masks). This is an identifiability diameter, not a statistical variance. Then

    Δ(α) = sin(min(2α, π/2)),    α≥0.

For the upper bound write the two inputs as ρ and M_δ ρ M_δ* with |δ|≤2α. For α≤π/4 purify ρ and act on its system factor. The overlap is ∫exp(iδ(x))ρ(x,x) dx with real part ≥cos(2α). Partial trace cannot increase the pure trace distance √(1−|overlap|²), proving the bound. For 0<α≤π/4 equality would require cos δ=cos(2α) almost everywhere, hence everywhere by continuity and positive density almost everywhere. The only continuous choices on the line are constant, yielding identical states. Thus the nonzero bound in this range is a supremum only. For α=0 equality holds trivially. Above π/4 use the unit diameter bound.

## EPG3 · PROVED · Sharpness with exact energy blindness

Work first in the envelope band centered at zero. Pick a nonzero real even Schwartz function h of unit norm with smooth Fourier support strictly inside this band (inverse transform a real even smooth bump). For R tending to infinity let g be the normalized real even function proportional to

    h(t) + R^(−3) [h(t−R²)+h(t+R²)].

Write m_j=∫t^j g(t)² dt. Then m₂ tends to the second moment of h and m₄=2R²+O(1). Indeed all weighted cross integrals through degree four are smaller than any inverse power by splitting the line according to which translate is at least R²/2 from its center and using Schwartz decay. The squared normalization before division is 1+2R^(−6) up to the same errors. Binomial expansion gives the two leading fourth-moment terms R^(−6)R⁸, while the added second moments are O(R^(−2)).

Put s=√m₄, A=t²+s and B=t²−s. The vectors Ag and Bg are orthogonal by the fourth moment, with squared norms a²=2s(s+m₂) and b²=2s(s−m₂). Both are positive by strict variance of t². Thus b/a approaches one from below. For c≥0 form normalized packets

    ψ±(t) = (A ± i c B) g(t) / √(a²+c² b²).

Multiplication by these polynomials preserves the frequency support by differentiation of the smooth spectrum. Translate both packets to the given positive band by the same carrier. Their time intensities coincide and so do their energy densities since the unmodulated real even components have real Fourier transforms. With θ±=∓arctan(cB/A) the masked packets coincide pointwise, including at zeros of g. These smooth masks have peak magnitude arctan c. Their total variation on the line is 4 arctan c by monotonicity on either half-line. Their maximum slope is at most 4c/√s by differentiating B/A and bounding |u|/(1+u²)²≤1. This can be arbitrarily small. Such masks can still vary appreciably across a sufficiently long experiment.

Writing v=cb/a, the real overlap is (1−v²)/(1+v²), so trace distance is 2v/(1+v²). For 0<α≤π/4 choose c=tan α and take the limit. For α>π/4 take R large enough that arctan(a/b)<α and choose c=a/b. This attains orthogonality exactly, including equality of all allowed data. This proves the diameter formula and both attainment claims. The two alternatives have fixed, distinct instruments across hypotheses. The construction does not assert indistinguishability under the same known instrument.

## EPG4 · NO-GO · Uniform recovery from unknown endpoints

For any number of copies including perfect marginal and delay data the worst expected trace error is at least Δ(α)/2 by the triangle inequality under common record laws. Any confidence radius strictly below Δ(α)/2 has worst failure at least half, using a pair separated by more than twice that radius. At 45 degrees per mask exact orthogonality is excluded, yet no uniform positive gap from orthogonality is possible. Above 45 degrees an orthogonal pair is attained. The result concerns the allowed mask amplitude for each candidate apparatus, not the amplitude of the difference of the two path phases.

There is no contradiction with BPS2. Zero delay eliminates the endpoint difference itself and therefore cannot measure it. A shared output phase remains visible there. The lower examples need growing temporal extent. For any fixed leakage allowance and fixed pair, a sufficiently large translated window contains both with that allowance by integrability. No fixed-window sharpness follows.

## EPG5 · PROVED · A finite-aperture control

Suppose each candidate mask is L-Lipschitz on a common interval of length T containing probability at least 1−ε. The relative phase there has range length ≤2LT. For LT≤π/2 rotate the purification overlap by the midpoint of that range. Its real part is at least (1−ε)cos(LT)−ε by treating the exterior adversarially. Hence the trace diameter is also bounded by

    √(1−max(0,(1−ε)cos(LT)−ε)²).

In particular for ε<1/2 and LT<arccos(ε/(1−ε)), exact orthogonality is excluded even without any peak constraint. The slow-mask limit in EPG3 cannot evade this test at fixed concentration interval. This is a sufficient exclusion, with sharpness open.

## OPEN

What calibration resource over a finite aperture breaks this ambiguity with controlled trace risk? An independent trusted probe must constrain endpoint differences where the unknown state carries appreciable mass. Energy data alone fail in EPG3.
