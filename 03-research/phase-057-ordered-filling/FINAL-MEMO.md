# CLOSED · Four calibration modes detect every ordered line gain

## Record check

[Design](DESIGN.md), [screen](bibliography/), [FBC1–3](../phase-056-blind-calibration/FINAL-MEMO.md), [MDA2–3](../phase-052-modular-access/FINAL-MEMO.md), [PA1–2](../phase-040-publication-audit/RECOVERY.md). Reopen 056-2 by imposing spectral order. The rank coordinate, error exponent and finite-excitation control are post-design refinements.

## OFC1 — PROVED · A signed witness

Use FBC1 on the entire energy line, positive transmission η, positive difference eigenvalue d, signal projection P of rank two and background A given by multiplication by m(E) in [0,1]. Assume m nonincreasing up to null sets. One may impose finite integrated absolute difference from the zero-temperature step. No trace-class claim about a stationary multiplication operator follows from that integral. Require physical covariance contractions as before.

For any orthonormal basis e,v of the plane put ν(dE)=(|e(E)|²+|v(E)|²)dE/2. Write U for multiplication by the cumulative probability u(E) of ν. This is a bounded rank coordinate in energy, independent of the basis, with uniform distribution on [0,1] under ν by continuity of the cumulative distribution. Put
$$
 B=(1-P)AP,\quad D=(1-P)UP,\quad W=-\operatorname{Re}\operatorname{tr}(D^* B).
$$
Let Σ be the compression to the plane of the energy spectral measure and μ(dx,dy)=tr[Σ(dx)Σ(dy)]. Here x,y are energies. Its density relative to ν times ν lies between zero and four, since the matrix densities are positive of trace two. Polarizing the squared residual identity of MDA3 for real multipliers gives
$$
 W=\tfrac12\int |m(x)-m(y)|\,|u(x)-u(y)|\,d\mu .
$$
Indeed the differences have opposite signs by order. Equal ranks have zero μ measure by absolute continuity relative to two independent uniforms. Thus W vanishes exactly when B vanishes, since its squared Hilbert–Schmidt norm is the same integral with the product replaced by the squared m difference. D is nonzero because the u multiplier has no eigenvector on the signal support with its ν measure, whereas invariance of the plane would give one.

Consequently W=0 iff the plane retains all binary information by M1, equivalently modular invariance under MDA2 when the background is faithful. A constant on the occupied signal support suffices. More generally an invariant plane has an eigenbasis supported on at most two level sets by diagonalizing its restriction. Conversely such a basis suffices, including disjoint plateau signals. A strictly decreasing thermal profile always yields positive W.

## OFC2 — PROVED · Accessible certificate

Take R to project onto the sum of the signal plane and its image under U, of dimension at most four. Then D lands in R outside P, so Cauchy–Schwarz gives W≤‖D‖HS b_R with equality precisely when (R−P)AP is a nonpositive real multiple of D. PA2 on R gives a designed two-counter gain in TV obeying
$$
 G_{\rm pair}\ge \frac{\eta^3 d}{4}\frac{W^2}{\|D\|_{HS}^2}.
$$
This is one setting after calibration of RAR by polarization as in FBC1. The counters commute because their modes are orthogonal. Full optimization outside R is not promised. For detection alone W is the background expectation trace against the known finite-rank Hermitian operator H=−(D+D*)/2, since tr(D* A)=tr(D* B). Diagonalize H on R and sum its eigenvalues times corresponding background occupations. These modes are fixed independently of m and compatible. With two counters per batch at most two settings suffice for W. No extra modes are counted as free signal observations.

## OFC3 — PROVED · A small witness limits hidden gain

For 0<t≤1 split the integral for the squared block norm at rank separation t. The far part is at most W/t. For the near part bound squared m differences by absolute differences. Under ν, m is a nonincreasing function of u almost everywhere by the quantile inverse. Write the absolute difference as the integral over levels in [0,1] of the difference in their threshold indicators in absolute value. Each threshold cuts the unit interval once. Opposite sides of a cut within distance t have area at most t² including both orders, by two triangles. Using the density bound four gives
$$
 \|B\|_{HS}^2\le 2t^2+W/t .
$$
For W>0 choose t=(W/4)^(1/3), admissible since μ has mass two and W≤1. Thus the optimum two-counter TV increment satisfies
$$
 G\le\min\{1,4\sqrt{2}\eta\sqrt{6}(W/4)^{1/3}\}
$$
by PA1, also true at zero by OFC1. This conservative ceiling needs no fitted occupation curve. It does not claim sharpness.

If estimated occupations have simultaneous errors ε_j after loss correction, W lies within the sum of absolute eigenvalues times their respective ε_j of the estimate. Use the upper endpoint for the ceiling and the positive part of the lower endpoint for the existential advantage. A strictly negative upper endpoint rejects the assumptions. A noisy interval containing zero cannot establish exact retention. Independent stationary batches can use the [TH4](../phase-055-thermal-chart/FINAL-MEMO.md) Bernoulli rule with the actual number of means and known efficiency correction. Gate and source errors require separate allowances.

## OFC4 — NO-GO · Finite excitation alone

Choose J a bounded positive interval containing the signal band. Put half filling on J and the sharp sea outside. For the competing profile add c times the FBC3 annihilating sign on J for the chosen finite calibration span containing R, with 0<c<1/2 and 0<q≤1/2−c. Both have finite integrated particle and energy excess and are admissible by block separation on J and its complement. They agree on all calibration moments, W=0 for both, yet the second has squared block norm 2c² by FBC3. If faithfulness is required, replace the common exterior by a positive-temperature logistic tail on both sides, retaining integrability and block separation. Thus integrable deviations cannot substitute for order.

## Decision

057-1 and 057-2 separate order from tail control. The proof uses a common energy multiplier and does not transfer automatically to compression by a time window. The next dependency is whether the analogous signed witness survives restriction, where the compressed energy effects need not commute.
