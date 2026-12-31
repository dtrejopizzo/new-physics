# CLOSED · A spectral frontier with a yield constraint

## Record check

[Design](DESIGN.md), [priority screen](bibliography/), [aperture model](../phase-1203-aperture-reference/FINAL-MEMO.md). DERIVED, priority open. One trial, one complex normalized mode g on an interval of duration T, zero endpoint traces, RMS angular frequency ||g'|| ≤ Λ in inverse seconds. This is a quadratic control cost on the mode, with no asserted hardware transfer function. Assume Λ≥π/T by the Dirichlet sine expansion.

## YI1204A · PROVED · Exact deterministic support

Let Aθ be the bounded measurable one-body click effects on L²(I), 0≤Aθ≤1, so the conditional click probability is ⟨Aθ⟩_g. For a prior let P=E Aθ. A state-independent false click α and true positive efficiency η replace Aθ by αI+(η−α)Aθ. Thermal and interacting inputs are allowed whenever their single occupation expectations specify these effects. No Wick factorization enters.

Fix unconditional click yield p. For any bounded self-adjoint C define

    h_p(C) = inf_{λ≥0, μ real} [λΛ² + μp + top(C−μP−λD)],

where D is the positive Dirichlet Laplacian with domain H²∩H¹₀, and top is the supremum of the unit Rayleigh form on H¹₀ (bounded operator supremum for λ=0). Then h_p(C) is the attained maximum of ⟨C⟩ over actual admissible modes at yield p, with value minus infinity if infeasible.

Proof. Relax to positive trace-one operators ρ with Tr Dρ≤Λ² defined by sine diagonal sums. Bounded energy sets are trace-norm compact. Indeed the tail mass after n sine vectors is at most Λ²T²/[π²(n+1)²]. Compression changes trace norm by at most twice its square root by splitting the difference into two terms and using Hilbert–Schmidt Cauchy–Schwarz on factors of √ρ. Partial energy sums give closedness. For fixed yield choose a maximizer of Tr Cρ and among these maximize Tr ρ² by compactness. If rank exceeds one, take two positive eigenvectors, both of finite form energy. A nonzero Hermitian perturbation on their span preserves trace, yield and energy since four real coordinates meet three homogeneous real constraints. Both small signs stay positive, hence both retain optimal objective by linearity. Their average purity strictly exceeds the selected purity, impossible. Complex mode freedom matters here.

For duality the convex set of triples (e,q,z) with e≥Tr Dρ, q=Tr Pρ, z≤Tr Cρ is closed by the same compactness on bounded e. Strictly separate (Λ²,p,t) for t above the optimum. A separating functional bounded above on the set has nonpositive energy coefficient and nonnegative reward coefficient. If the latter vanishes add a sufficiently small positive reward coefficient, preserving strict separation by bounded C. Normalize it to one. Taking the supremum over states gives exactly the Rayleigh term by spectral decomposition, proving h_p(C)<t. The reverse inequality follows on every feasible mode. This works at boundary yields without assuming finite optimal multipliers. Feasible yields form a compact interval by convexity and rank reduction. For attained multipliers equality requires and suffices that a feasible mode saturate the Rayleigh supremum and λ(Λ²−||g'||²)=0.

## YI1204B · PROVED · Two different frontiers

For background effect B with strictly positive expectation on every mode, the maximum ratio of total to background yield at fixed p>0 is p/[−h_p(−B)]. The denominator stays positive by compactness. In the sharp sea this follows from Fourier analyticity as in 1203. For a minimum yield scan all feasible p above that floor.

For a bounded real vector target x including any square-root weights, set m=E x and C_j=E[(x_j−m_j)Aθ]. The exact maximal reduction of mean squared Euclidean error from the prior risk at yield 0<p<1 is

    [max_{||u||=1} h_p(Σ u_j C_j)]² / [p(1−p)].

Indeed for v_j=⟨C_j⟩ the conditional means on click and miss are m+v/p and m−v/(1−p). Their variance is ||v||²/[p(1−p)], and maximizing the norm commutes with maximizing a real directional support. The optimum uses one fixed mode by A. At deterministic yields the gain is zero. The gain extends continuously on the mode set since ||v||≤sup||x−m|| min(p,1−p). Thus optimization with a yield floor also attains its maximum when feasible. These are separate optima. Adding a separate constraint on B introduces another real equality and the rank proof no longer suffices.

## YI1204C · PROVED · Continuous phase test and sharp imbalance penalty

Inject (f₁+exp(iθ)f₂)/√2 above the sharp sea for orthonormal positive compact-band packets and uniform θ. Estimate (cos θ,sin θ). Let a,b be the two complex mode overlaps, q the sea probability and s=(|a|²+|b|²)/2. Then p=q+s, and the conditional probability is p+Re(exp(iθ) conjugate(a)b). Integrating gives ||v||=|ab|/2. Thus the gain equals

    [s² − (|a|²−|b|²)²/4] / [4p(1−p)].

At fixed p,s the upper envelope s²/[4p(1−p)] requires and suffices for equal overlap magnitudes. It need not be feasible at the imposed cap. Positivity for every θ gives |ab|≤min(p,1−p), hence gain ≤1/4 and gain vanishes with yield even for unbounded contrast. In fact the click *likelihood ratio against the sea* can diverge with exactly zero phase gain for one fixed family. Use the density sequence of 1203 approaching (0,f₁) in negative and band components. Subtract a multiple tending to zero of one fixed smooth local mode with nonzero f₂ overlap to cancel b exactly (existence by the same density). Normalize. The ratio is invariant under normalization and diverges, while every conditional law is phase independent. This sequence requires unbounded RMS cost by 1203B.

Even at finite cost take Λ=π/T. Only the first sine up to phase is feasible by the sine expansion. Choose f₁ along its nonzero band projection and f₂ orthogonal to it. The unique mode maximizes contrast strictly above one with zero gain. Rotating the two source basis vectors to their normalized sum and difference preserves the average input, p, s, q and the entire contrast problem but yields equal overlaps and strictly positive gain. This changes the encoded family, demonstrating why averaged occupation alone cannot certify recoverable phase.

## OPEN

Extend to multiple simultaneous counters with orthogonality and connected correlations. Test whether the extra information in coincidences survives equal physical control costs and nuisance calibration. No calibrated hardware or global many-body ceiling follows.
