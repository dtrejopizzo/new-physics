# CLOSED · A sharp duration and action law

## Record check

[454-1](../phase-454-edge-scattering/FINAL-MEMO.md) reopens with fixed support and action. [Search](bibliography/). Priority OPEN. The semicircle is the classical interval torsion profile. The slew correction and matched scalar construction were added after the variational calculation.

## SEP1 · PROVED · Exact deficit

Let B be the compact Lipschitz coupling column of ESC2, supported on [−R,R] of duration D=2R. Set a=‖B‖², A=∫a>0. Write u(x)=√(R²−x²) inside the interval and zero outside, k=2A/(πR²). For the ESC2 coefficient,

    C(a) = A²/(2π⁴ D²) + C(a−ku).

In particular the coefficient cannot be made arbitrarily small at fixed positive action and duration. The assertion is about the high-carrier coefficient for fixed envelopes.

Proof. Use the real bilinear form J induced by the double integral of ESC4, so J(v,v)=32π⁴C(v), also for finite form energy by the same nonnegative integral argument. For any smooth test v supported strictly inside,

    J(u,v) = 2π ∫v.

Indeed symmetric deletion of |x−y|≤η gives twice the pairing with the inner principal value of (u(x)−u(y))/(x−y)². Integration by parts in y gives the principal value integral of u′(y)/(x−y). The two boundary terms at the cut cancel in the limit uniformly on compact interior sets by Taylor expansion, and u is absolutely continuous. Since u′(y)=−y/√(R²−y²), the integral equals π minus x times the principal value of 1/[(x−y)√(R²−y²)]. The latter is zero: put y=R cos θ, t=tan(θ/2). The integral becomes 2/(x+R) times the integral of 1/(t²−b²) on the positive half-line, b²=(R−x)/(R+x). The logarithmic primitive log|(t−b)/(t+b)|/(2b) vanishes at both ends. Cut widths at b have ratio tending to one.

Here are the endpoint details. On either half-interval use distance s from its outer endpoint. The functions u and u_δ=(R²−x²)²/(δ+R²−x²)^(3/2) inside, extended by zero, are bounded by a constant times √s with derivative bounded by a constant times 1/√s uniformly for δ>0, by differentiation. Hence their squared divided differences on the same half are dominated by a constant times 1/(√s+√t)², integrable by comparison with 1/(s+t). Across the midpoint use a bounded derivative near zero and separated arguments elsewhere. The exterior integrals are bounded by a constant times the integral of u² divided by endpoint distance. These estimates prove finite energy and convergence u_δ→u in form norm by dominated convergence. They also apply to u multiplied by smooth cutoffs vanishing within distance η of the endpoints and equal to one beyond 2η with derivative bounded by a constant over η. Thus compact interior tests approximate u in form and integral. The Lipschitz zero-extension a admits the same cutoffs and then interior mollification, with uniform Lipschitz bounds and convergence by dominated convergence. This extends the pairing identity to a and u by Cauchy–Schwarz. Using ∫u=πR²/2 makes J(u,a−ku)=0 and yields the stated formula. Zero deficit requires a=ku almost everywhere since a function of zero divided-difference energy is constant and the exterior is zero.

## SEP2 · PROVED · Endpoint slew obstruction

The equality envelope norm √(ku) rises as the fourth root of endpoint distance, impossible for a Lipschitz coupling. If ‖B′‖≤L almost everywhere with L>0, put

    d=min(R,(k√R/(2L²))^(2/3)).

Within distance s≤d at either endpoint, a≤L²s²≤k√(Rs)/2 while ku≥k√(Rs). In J(a−ku,a−ku) keep only the nearest exterior half-line for each end and both orientations. Its inner integral contributes 1/s. Therefore

    C(a) ≥ A²/(2π⁴ D²) + k² R d/(32π⁴).

This second inequality is a strict correction, with no sharpness claim for fixed slew. Without a common slew cap the normalized u_δ profiles approach equality and their square roots are Lipschitz for each δ. Thus the leading constant is sharp as an infimum.

## SEP3 · PROVED · Attainability as a limit at fixed scalar transfer

Use one emitted and one captured register mode with λ=1−ε in (0,1). Let F be the cumulative integral of the normalized real pulse power. The forward capture and reversed emission formulas in [127](../phase-127-causal-loading/FINAL-MEMO.md) give total intensity

    a=F′ [λ/(1−λF)+λ/(ε+λF)].

Its integral through time x is log[(ε+λF)/(ε(1−λF))], hence A=2 log(1/ε). Conversely for any normalized-to-A approximant in SEP2 set z=exp(∫_{−R}^x a), F=ε(z−1)/(λ(1+εz)). It increases from zero to one. The pulse √F′ is a Lipschitz multiple of √a because all denominators stay positive for fixed ε. This realizes each approximant with matched transfer amplitude λ and the same integrated action. Thus even imposing scalar transfer leaves the sharp infimum unchanged. The [check](checks/) tests the rational inversion, the slew inequality on ESC4's polynomial fixture and its ratio 25/16 to the infimum, see [receipt](experiments/price.txt).

For r equally transferred modes in LSC1 the universal lower bound applies with A=2r log(1/ε). The scalar construction does not prove sharpness for that fixed multimode code. Neither the envelope limit nor ε→0 was interchanged with the carrier limit. A fixed action compact pulse and a fixed carrier-specific slew budget are distinct constraints.

## OPEN

Can the high-carrier law be made uniform at finite detuning for a bounded control class? Does preserving the actual multimode code or its geometry increase the infimum? No statement of a universal uncertainty principle or experimental sensitivity follows here.
