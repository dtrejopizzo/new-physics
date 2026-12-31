# CLOSED · Sharp spatial ambiguity on a translated array

## Record check

[553-2](../phase-553-winding-contrast/FINAL-MEMO.md) reopens with a continuum nuisance class. [Search limits](bibliography/README.md). Geometry, derivative class and illustrative constants chosen after design. No priority claim.

## SFC1 · PROVED · Exact minimax radius with ideal loop phases

Fix m≥1 and disjoint squares D_i=[ih,ih+s]×[0,s], i=0,...,m with h>s>0. Work in graph length units with charge and action absorbed into the field. A target supported inside D_0 contributes signed flux θ modulo 2π. A static real C^m background B on the rectangle has |∂_x^m B|≤M, with no constraints on lower derivatives. Observe the m+1 phases

    y_i = θ 1_{i=0} + ∫_{D_i} B     modulo 2π.

Only these holonomies are available. Connectors are retraced. The worst-case circular distance minimized over deterministic estimators is exactly

    R = min(π, M s² h^m).

Indeed set c_i=(−1)^i binom(m,i). The integer combination Σ c_i y_i is well defined without unwrapping and preserves θ. Its nuisance term is (−1)^m times the integral over D_0 × [0,h]^m of ∂_x^m B(x+t₁+…+t_m,y). This follows by applying the fundamental theorem of calculus to one difference at a time. This proves the upper bound and exact cancellation for arbitrary transverse dependence polynomial in x of degree below m.

For every t in [−R,R] choose target t and prescribe background square integrals −t,0,...,0. There is a polynomial B_t(x) of degree at most m realizing them. Indeed p↦s∫₀ˢp(X+v)dv is triangular in monomials with diagonal s², hence invertible on that space. Interpolate the prescribed values at X=ih by the Lagrange basis and invert. The integral identity above gives |B_t^(m)|=|t|/(s² h^m), admissible. All observations vanish. A circular ball of radius r<π has arc length 2r and cannot cover this entire arc for r<R. The argument includes R=π. The bound concerns deterministic worst-case error with perfect data, not expected error of a randomized estimator.

## SFC2 · PROVED · What repeated experiments cannot resolve

Assume the only field dependence is through those loop phases or integer combinations thereof, with identical remaining resources. Every graph multiplier is identical across the zero-data worlds. Composition, arbitrary measurement and induction over adaptive histories preserve equality of laws. If a requested radius a is below min(R,π/2), choose t and −t with a<t≤min(R,π/2). The two correct regions are disjoint. Uniform unconditional wrong-report probability ≤0.005 implies availability ≤0.01 on this common law by the two-world argument of RDP3. This is a lower bound even with access to all loop phases, not just one contrast. Additional spatial probes, boundary conditions, or bounds on lower derivatives can invalidate the construction.

## SFC3 · CONDITIONAL · One contrast in the continuous graph

Use [WCT3](../phase-553-winding-contrast/FINAL-MEMO.md) with m=3, s=0.001, h=0.002. At each exposed segment the linked tag takes one positive loop at D_0 and three at D_2. The neutral tag takes three at D_1 and one at D_3. Thus their difference has coefficients (1,−3,3,−1). Start each excursion at the origin, reach the lower left corner along the x axis, traverse the square counterclockwise and retrace the connector. Each excursion costs at most 2mh+4s. Four fit within 0.064, below the segment length 20π/255. Fill remaining length by retraced spurs. Unexposed segments have only retraced paths. Treat overlapping paths as insulated independent guides without tunneling or extra vertices. The occupied path count at 130 attempts is at most 265200 square traversals. This excludes padding and does not count all installed copies.

For a smooth total field F take the vector potential (0,∫₀ˣ F(v,y)dv). The vertical edge integrals subtract to the prescribed flux directly. Retracing cancels the connection and retains positive propagation length. On the metric graph take covariant derivative matching at corners. Multiplication by the primitive phase on each edge transports the free H² domain with endpoint phase matching, as in WCT3. This accounts for the gauge even where the tangential potential does not vanish at vertices. There is no claim about scattering at bends in real guides.

For a field fixed over the acquisition the neutral phase is a common ladder slope and the difference is θ+b with circular |b|≤R. WCT4 therefore estimates θ+b. With its safety assumptions, wrong reports relative to θ at radius min(π,7/640+R) have probability at most 0.005 by the triangle inequality. Under the additional WCT4 power assumptions availability remains above 0.5370. The [illustration](experiments/flux.txt) uses M=10¹⁰ in normalized phase per fifth power of length, giving R=0.00008 radians and expanded radius 0.0110175 radians. This M is a hypothetical input, not an experimental calibration. No optimality for the enlarged finite-shot radius follows from SFC1.

## OPEN

Time variation can change the effective target after each assignment. Test whether a common confidence region survives adversarial bounded pair-to-pair flux shifts without a hidden static-field prior. The four-pillar goal remains open.
