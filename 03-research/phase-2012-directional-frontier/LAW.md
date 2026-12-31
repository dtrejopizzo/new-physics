# Arbitrary delayed directions on a partially accessible Clifford ball
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2011 A–F](../phase-2011-shared-frontier/LAW.md). This is the same tracial single-copy experiment. The observation precedes the question. A common decoder cannot depend on the question.

## DF2012A · PROVED · Reduction to a probability measure
Let A=diag(a_i), 0<a_i≤1, m≥2, and ||θ||≤s<1 with s>0 as in 2011. Write K={z: ||A⁻¹z||≤1}. For every accessible classical record, at the reference the score z has law μ on K with mean zero. The outcome density is 1+θ·z. Thus at zero F=∫zzᵀdμ is Fisher information and the best locally unbiased summed variance is Tr F⁻¹ (infinite if singular). For a unit direction v the best success on the two equiprobable points ±sv is (1+sD(v))/2 where D(v)=∫|v·z|dμ. These follow from 2011B by projection and total variation. Conversely any even law on K is implemented by the POVM with density I+Σ (A⁻¹z)_i X_i against that law.

It suffices to use even laws on the boundary. For recovery, assign a unit-ball vector y of returned S coordinates to each outcome. The linear part is B=∫yzᵀ, with integral over the joint law. Opposite inputs force worst half predual error at least s||I−B||_op/2 by 2011C. Pair each outcome (z,y) with (−z,−y) equally. Implement this joint law by the same POVM density with the extra classical label y. Prepare density I+Σ y_i S_i. The offset vanishes, the exact error is now s||I−B||_op/2 and F,D are unchanged. Move z radially to z/r with r=||A⁻¹z|| and replace y by ry. At zero use a random opposite boundary pair with y=0. This keeps B, increases F in positive order and cannot decrease any D. Hence the reduction holds for simultaneous threshold feasibility, not necessarily for a prescribed record.

## DF2012B · PROVED · Joint feasibility and finite witnesses
Fix a variance ceiling V₀<∞, error ceiling E₀≥0 and contrast floors d(v) on any set of unit directions. Put η=2E₀/s. On the boundary ∂K form the following pairs of a continuous function and a scalar threshold, with T,C arbitrary real m by m matrices and ||·||₁ the nuclear norm:

    |v·z|          ≥ d(v)                         (questions)
    ||Tᵀz||²       ≥ 2 Tr T − V₀                   (estimation)
    ||Cz||         ≥ Tr C − η||C||₁                (recovery)

Each inequality is imposed in expectation under the SAME probability law. Equivalently, for every finite selection (f_j,b_j) and nonnegative weights λ_j one must have
    max_{z∈∂K} Σ λ_j f_j(z) ≥ Σ λ_j b_j.
These conditions are necessary and sufficient. In particular infeasibility always has a finite directional and matrix certificate, even for a continuum of questions.

Indeed maximizing 2 Tr T−Tr TᵀFT gives Tr F⁻¹ by square completion or infinity on a null direction. For fixed μ, the possible B form a compact convex set by taking probability couplings with first marginal μ and second coordinate in the closed ball. Its support at C under Tr CᵀB is ∫||Cz||dμ by aligning y with Cz (take zero when Cz=0). The error constraint is membership of I in this set plus the radius-η operator norm ball. Separation yields precisely the third line. All tests are even, so average μ with its reflection and symmetrize the realizing coupling. For a finite list the convex hull of the joint function values is compact. Separation from the upper orthant starting at the thresholds gives exactly the weighted criterion since separating weights must be nonnegative. For all lists use the finite intersection property of closed constraints on the compact space of probability measures on ∂K. This proof does not assume that individual decision maxima use compatible measurements.

## DF2012C · PROVED · Exact all-direction optimum
Let U be uniform on the real unit sphere, h(u)=||A⁻¹u||, L=E h(U), κ_m=E|U₁|. Then
    max_record min_{||v||=1} D(v) = κ_m/L.
Indeed evaluate the homogeneous D at A⁻¹U and average. If d is the worst contrast,
    dL ≤ E D(A⁻¹U) = κ_m ∫||A⁻¹z||dμ ≤ κ_m.
Conversely sample u at reference with probability density h(u)/L relative to uniform measure, using score z=u/h(u) and the POVM in A. This has D(v)=κ_m||v||/L for every v. Equality in the bound forces boundary support and, by continuity and full support of the directions tested, the same entire contrast function. The coordinate density on the sphere is proportional to (1−t²)^((m−3)/2) by spherical slicing, giving κ_m=Γ(m/2)/(√π Γ((m+1)/2)) by the beta integral. In particular κ₂=2/π and κ₃=1/2.

## DF2012D · PROVED · Rigidity and the companion costs
At equality the even part of the score law is unique. To see this, push ||z||dμ forward to u=z/||z|| and symmetrize, obtaining ν. Its absolute linear integrals are exactly those of uniform measure divided by L. Integrate those identities over a centered Gaussian test vector of covariance I+t wwᵀ for unit w and |t|<1. The expected absolute linear form equals √(2/π)√(1+t(w·u)²). Comparing analytic coefficients (uniform convergence on |t|≤r<1) yields all even moments since every binomial coefficient of exponent 1/2 is nonzero. Polarization, evenness and polynomial density on the compact sphere give ν=uniform/L. Boundary support then recovers the even law in C. In particular no finite or countably supported POVM attains the all-direction maximum.

At maximum contrast the best possible companion costs are
    F_* = E[UUᵀ/h(U)] / L,    V_* = Tr F_*⁻¹,
    E_* = (s/2)(1−1/(mL)).
The first formula follows from the unique even law. Every recovery satisfies Tr B≤∫||z||dμ=1/L and ||I−B||_op≥1−Tr B/m. Returning y=u on the even construction gives B=I/(mL) by rotational symmetry and attains the bound with zero offset. The inverse Fisher estimator and all sign rules operate on this same record.

## DF2012E · PROVED · When are all individual optima compatible?
Let b_i=1/a_i and H=Σ b_i. By 2011E the separate minima are H² and (s/2)(1−1/H). Since h(U)≥Σ b_i U_i² by weighted root mean square, mL≥H strictly unless all b_i coincide. Thus the all-direction optimum incurs a strictly larger recovery error for unequal access.

For variance, equality in 2011E requires F_ii=a_i/H. But b_i(F_*)_ii=∂_{b_i} L/L. For b_i>b_j the i derivative strictly exceeds the j derivative: vary the two entries oppositely at fixed sum. The mean norm is an even function of their half-difference by exchangeability and strictly convex along this line, since for almost every U the two rescaled vectors at distinct points cannot be positive multiples. Differentiation under the expectation is justified by bounded directional derivatives. Thus the required constant b_i F_ii is impossible. Conversely A=aI gives F_*=a²I/m and both minima, while D=aκ_m. This is below the finite-axis maximum a/√m by strict Cauchy–Schwarz. In two dimensions the independent sign record of 2011D gives only a/√2 along an axis and a/2 on the bisector, versus 2a/π uniformly here. Thus additional decision directions can change the optimal record even when estimation and recovery costs are unchanged.

## DF2012F · PROVED · Unequal three-coordinate benchmark
For a=(1,1,1/2), write t=|U₃| uniform on [0,1]. Then
    L=∫₀¹ √(1+3t²) dt = 1+asinh(√3)/(2√3),
    J=∫₀¹ dt/√(1+3t²)=2(L−1),
    F₃₃=(L−J)/(3L),   F₁₁=F₂₂=(J/L−F₃₃)/2.
The antiderivatives follow by t=sinh x/√3 and the third diagonal entry by subtracting the two integrands. The separate optima are V=16 and E/s=3/8. The full-sphere endpoint is strictly worse on both by E. These are dimensionless quantities except for the normalized parameter scale s. No electronic implementation, general von Neumann universality or optimal finite angular discretization is inferred.

## DF2012G · NUMERICAL · Controls
[Rational enclosure](checks/control.py) uses monotone left and right sums with 4096 panels and integer square roots rounded out at 12 decimal places for L. All endpoint operations use exact fractions with monotonicity or interval bounds. [Output](experiments/control.txt) reports outward decimals.
