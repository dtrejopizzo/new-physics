# A single record through weak identification
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fusion](../phase-2120-blind-fusion/LAW.md), [local law](../phase-2140-split-price/LAW.md), [annuli](../phase-2141-paid-pilot/LAW.md). The one-step return to the physical family and the rotation argument for characteristic functions were selected during analysis.

## LR2142A · CONDITIONAL · Scope
Use PP2141A with known upper radius R→0, no lower bound, true product z=γβ, arbitrary directions and both fixed designs separately. Assume stationary independent sites and the same ideal collective access. We construct one rule with uniformly bounded n times squared risk up to and including zero, a Gaussian risk formula at bounded √n |s|, and risk K(γ,β)+o(1) in those units along every sequence with √n |s|→∞. No split consistency at zero is asserted.

## LR2142B · PROVED · Nine tangents
Write the three vector coefficients as θ=(s,γs,βs). In [blocks](checks/control.py) the longitudinal derivative multiplies (Os)_3 and depends only on z. The transverse edges 12,56 multiply the second vector after removing γ, and 13,46 the third after removing β. Denote the resulting local linear map on nine real coordinates by D_O(z). At σ(z) use the symmetric scores for its nine columns. They are legitimate local tangents since the central state is uniformly faithful and columns traceless. Averaged real covariance is W=G(z)⊗I₃ by rotation balance, where G is the three-by-three Gram of these tangent triples with the SP2140B metric and trace-third normalization. Disjoint nonempty entry supports imply positive definiteness, uniform by compactness. Write V=W⁻¹.

All averaged central commutator expectations vanish, even at a different true central product from the fitted one. Rotation averaging contracts the same local axes in each pair. On each axis both scores are real symmetric or both imaginary antisymmetric by the real Jordan solve. Their commutator is real skew, invisible to a real symmetric state. This also holds after real linear combination. Multiply the score list by V to obtain dual observables A_O. Their operator average vanishes by signed balance, and their mean response to the nine columns at the fitted z is identity.

## LR2142C · PROVED · Paid experiment
Round m=n max(R,n^(−1/4)) upward to complete 24-cycles. Use the H_45 group of PP2141C on all m, clipping the mean divided by ηq to the product interval. Write z' for this fit. E|z'−z|²≤C/m. On N=n−m remaining sites measure nine successive pointers for the totals of A_O(z') with SP2140E's profiles and momentum width L/√N, L=min(N^(1/8),R^(−1/2)) (omit the second cap at R=0). Let Y be the positions divided by N.

The uncoupled average expectation μ differs from θ by at most C |s| |z'−z| by B and smoothness. Thus √n(μ−θ) vanishes in mean square since nR²/m→0. Conditional on training, the normalized positions (divisor √N) approximate the uncoupled totals divided by √N in input root mean square to order

    1/L + LR + L²/√N.

Indeed each earlier momentum has magnitude ≤L/√N. Taylor expansion of the at most eight site rotations leaves a quadratic norm remainder O(L²/N). The centered linear terms sum with variance O(L²/N) after normalization. Their averaged expectations are O(R L/√N) per site by B. Initial position contributes O(1/L). These bounds also hold with R replaced by R+C/√N after any site rotations uniformly within C/√N of identity, by trace distance.

## LR2142D · PROVED · Joint limit with second moments
Along any bath-convergent sequence the centered vector ξ=√n(Y−θ) tends in distribution to a centered Gaussian with covariance V at the limiting product, and its second moments converge. To see this fix a real linear combination of the normalized, conditionally centered readouts and denote its pulled-back operator by P. Let Q be the same combination of the centered uncoupled totals. For the initial state including pointers, the norm of (exp(iP)−exp(iQ)) on its purification is bounded by the integral from 0 to 1 of the norm of (P−Q) exp(iuQ) on that purification. Differentiate the interpolating product. The initial compact pointer profiles lie in the first Sobolev domain preserved by Q, and position after conjugation differs by a bounded multiplier for each finite N. The Q evolution is precisely a product of site rotations of size O(1/√N) up to scalar phase. C therefore bounds the integral by o(1). A mere small error on the unrotated state would not suffice.

For Q the characteristic function factors. Each centered bounded site factor is one minus its variance divided by 2N plus O(N^(−3/2)) by Taylor expansion. The averaged variance tends in probability to the stated quadratic form since z' is consistent, s→0 and the dual scores at the true center have zero individual means. Multiplication and bounded averaging give the Gaussian characteristic function. The same variance limit in expectation and C give second moment convergence by Cauchy, including after replacing μ by θ and N by n. In particular |ξ|² is uniformly integrable along these sequences by convergence of its expectation and bounded truncations.

## LR2142E · PROVED · A single classical rule
For x=(x₀,x₁,x₂)=√n Y fit g by clipping x₀·x₁/|x₀|² to [1/2,1]. Set u=x₀/|x₀| and use any fixed fallback for g,u at zero. For product p=z' define

    F(g,p)=(1,g,p/g)ᵀ ⊗ I₃,    T(g,p)=(0,g,−p/g)ᵀ ⊗ I₃,
    D=[F, T u],    B(g,p,u)= first three rows of (DᵀW(p)D)⁻¹ DᵀW(p).

Report δ_p(x)/√n where δ_p(x)=B(g,p,u)x. The matrices are bounded and smooth on the compact argument set by column independence, even when p/g is outside the bath interval. We have BF=I and BTu=0. Only the product was calibrated separately.

Put h=√n s, H=|h|. Then x=F(γ,z)h+ξ. The clipped fit minimizes |x₁−g x₀|, so H|g−γ|≤C|ξ| by comparing with γ, also at fallback. For H>0, H|u−h/H|≤2|ξ|. Thus

    |δ_p(x)−h| ≤ C(|ξ|+H|p−z|).

This proves bounded normalized risk as E H²|p−z|²→0. Along h→h₀ finite and bath converging to (γ₀,β₀) with product z₀ the limiting risk is exactly

    E |δ_{z₀}(F(γ₀,z₀)h₀ + Z)−h₀|²,    Z Gaussian with covariance V(z₀).

The discontinuity x₀=0 has Gaussian measure zero. D and the bound give uniform integrability. This formula describes this receiver, without an all-measurement optimality assertion at weak signal.

## LR2142F · PROVED · Return to efficient reconstruction
For H→∞ expand F(γ,p) about g in log coordinates. The first derivative is T(g,p). Its contribution against h is reduced by BTu=0, leaving a bound C|ξ|²/H including the quadratic remainder. The product change costs C H|p−z|. Thus the deterministic part of δ_p(x)−h tends to zero in probability and by E's linear bound also in mean square. The noise coefficient differs from B(γ,z,h/H) by o in probability and is bounded. D therefore gives normalized risk equal to the trace of B V Bᵀ at the true arguments plus o(1), using convergent subsequences of baths and directions. This matrix is the signal block of (DᵀWD)⁻¹, exactly J⁻¹ of SP2140B by the tangent definitions. Consequently the same record reaches K on every intermediate annulus without knowing its inner edge. PP2141F supplies the thick-annulus minimax converse.

## LR2142G · NUMERICAL · Controls
[Script](checks/control.py), [output](experiments/control.txt). Downward root mesh and inverse bounds of SP2140G give Gram entry errors below 10⁻⁶⁵ (removed factors cost at most nine per column). At both endpoints rational elimination gives G_rounded above .001 I, hence true minimum above .00099 there. Printed entries are truncated diagnostics. Interior positivity uses B, not interpolation of the inverse metric.

## LR2142H · OPEN · Boundary
A Gaussian limit for a chosen record does not establish equivalence of the quantum experiment to a classical Gaussian observation. Seek an all-record central minimax comparison, including possible gains from non-Gaussian decisions and a finite control price. Priority remains open.
