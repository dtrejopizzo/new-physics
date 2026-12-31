# CLOSED · Resolving and scanning a closing gap

## Record check

[302-1](../phase-302-boundary-modes/FINAL-MEMO.md) reopens without uniform endpoint separation. Use [NCL1–2](../phase-301-notch-law/FINAL-MEMO.md) for the simple stationary crossing and notch bracket. No matching inverse mask or gap scan located in routes or context. [Search](bibliography/). Priority OPEN.

## CGP1 · PROVED · Shift of the threshold

Use NCL1 dimensionless time and unitary Fourier convention. Start with [0,L*], simple top λ*=1/9, normalized critical function f. Put b=|f(L*)|²=|f(0)|²>0. Remove gaps of widths g_j centered at a fixed finite list of distinct interior points x_j. Write ρ_j=|f(x_j)|²/b. Keep the left outer edge fixed and vary the right endpoint L. Then the local critical span satisfies

    L_c(g)=L*+Σ ρ_j g_j+O((Σ g_j)²).

Indeed split at the centers even when widths vanish. Piecewise affine pullback as in BMQ1 gives a C² family in operator norm: each interval pair uses its own smooth kernel formula on a fixed rectangle. Signed widths give a formal smooth extension even though only nonnegative widths have physical meaning. A small circle around λ* isolates the simple eigenvalue. The resolvent Neumann series on the circle and its contour projection give a C² normalized eigenvector by projecting f and normalizing, and a uniform complementary gap. The integral equation gives uniformly bounded C² spatial extensions in actual coordinates, with values varying Lipschitz continuously in the parameters. BMQ1 integration by parts applies on each piece even at contact. The L derivative is λ*b and the width derivatives are −λ*|f(x_j)|². The implicit function theorem proves the assertion. At a node the first-order shift vanishes.

## CGP2 · PROVED · Joint limit

Let h=L−L_c(g)>0, H=log(1/h). As h and all widths tend to zero by any joint path, with log⁺(0)=0,

    κ = (π/32) h / [ H + Σ ρ_j log⁺(g_j/h) ] (1+o(1)).

Here κ is the least SPC1 constant with cost |ω| in dimensionless time. In particular g=h^α for one gap gives the fraction 1/[1+ρ max(1−α,0)] of the connected leading coefficient for α>0. This statement uses excess relative to the actual critical span. At fixed reference span the shift in CGP1 must be accounted for first.

**Proof.** The moving top value exceeds threshold by (λ*b+o(1))h uniformly by integrating its L derivative. Let F be the moving normalized top vector extended by zero. Its truncated first absolute moment through M, for M=1/h or H²/h, is

    (2b/π)[log M + Σ ρ_j log⁺(M g_j)] + o(H).

To see this, integrate twice by parts on each component. The leading Fourier term is the signed endpoint sum divided by iξ√(2π), and the O(|ξ|⁻²) remainder contributes O(1) to energy above frequency one. Endpoint values may be replaced by their limiting values at cost o(H) since log M is O(H). All separated endpoint pairs have bounded cross integrals. The opposite signs at the two edges of one gap give twice its limiting intensity times the integral from 1 to M of (1−cos(g_j ξ))/ξ, with the common factor 1/π from both frequency signs. This integral is log⁺(M g_j)+O(1) uniformly: split at inverse width, use 1−cos u≤u²/2 below it and integrate the oscillating cosine by parts above it. A closed gap cancels exactly.

Positive-numerator unit vectors are within O(√h) in norm of F up to phase by the uniform gap. Through M=1/h their weighted norm differs by O(1), giving the lower energy bound to relative o(1) since b>0. Conversely taper F over width h/H² inward at every component endpoint and normalize. Component lengths stay bounded below. The squared norm change is O(h/H²), hence the top Rayleigh loss is o(h). The weighted norm change through H²/h is O(1) and the higher energy is O(1) by the derivative norm squared O(H²/h). The two cutoff formulas differ by o(H). Dividing the maximal numerator (9/16)(λ*b+o(1))h by this energy gives CGP2. SPC1 lifts the form bound to all nonvacuum sectors.

## CGP3 · PROVED · A concrete notch

For the hard notch center coordinates at the midpoint, z=L*/2. The positive even eigenfunction obeys f(z)/f(0)=∫₀¹ w(u)cos(uz)du / ∫₀¹ w(u)du with w(u)=∫ f(t)cos(ut)dt over the aperture by the eigenintegral. Thus cos(z)w(0)≤w(u)≤w(0). Bounding 1−cos(uz) by its quadratic and quartic Taylor bounds shows

    cos(z)(z²/6−z⁴/120) ≤ 1−f(z)/f(0) ≤ z²/(6 cos(z)).

Using NCL2, the [rational check](checks/ratio.py) bounds the central ρ strictly between 1.010 and 1.011. For g=√h the leading coefficient relative to connected lies between .664339 and .664428. [Receipt](experiments/ratio.txt). These are asymptotic coefficient bounds, not finite-h error bars.

## CGP4 · PROVED · Exact inverse and instability

Suppose additionally that the nonnegative deficit multiplier m≤1 is even and compactly supported. Given L* and the exact critical-span derivative for a shrinking gap at every interior point, m is determined almost everywhere. Indeed the derivative profile ρ gives |f|²=ρ/∫ρ. The kernel is real, so simplicity permits a real f. The eigenintegral extends f to an entire function F because m has bounded support and the aperture function is integrable. Two candidate extensions have the same square on the interval and thus everywhere by analyticity. Factoring the difference of squares shows they differ at most by global sign. On the full line λ* F̂=m times the Fourier transform of the zero-extended aperture restriction. The latter transform is entire and nonzero except at isolated zeros, so division determines m almost everywhere independent of sign. Without evenness spectral translation conjugates every compression by modulation and preserves the whole gap scan.

The inverse is not continuous from uniform profile data to L¹ masks even with fixed support and critical span. Start on [0,1] with m₀ a constant c on [−1,1], zero elsewhere, scaled to top 1/9. NCL2 gives simplicity and strict positivity there. Testing the unit constant gives unscaled top at least sin(1)/π>1/6 by the kernel lower bound, hence c<2/3. Multiply m₀ by 1+cos(nω)/4 and rescale by a common scalar per n to restore top 1/9. The perturbing kernels tend uniformly to zero on bounded lags by the translated sinc formula. Thus the rescalings tend to one and the masks are admissible for large n. The gap and eigenintegral give uniform eigenfunction convergence after sign choice and hence uniform profile convergence. Yet the L¹ distance tends to c/π by averaging |cos| over complete periods. This construction prevents an unqualified stable tomography claim.

## OPEN

What resolution is identifiable from noisy scans under a quantified regularity budget? The map here assumes exact threshold measurements and a stationary full-readout model. It does not reconstruct an unknown electron from finite counts.
