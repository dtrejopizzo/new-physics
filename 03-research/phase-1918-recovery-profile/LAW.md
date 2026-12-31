# From a shared classical record back to the full state
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SQ1913A–B](../phase-1913-shared-quadratures/LAW.md), [CO1914A–B](../phase-1914-common-optimum/LAW.md), [UC1917A](../phase-1917-uniform-crossover/LAW.md). Keep their rotation on N⊂M. The record measures N, but the decoder returns normal states on M. Use accessible C,W,T,V₀ for the two normalized rewards I,V. At disk radius 0<r≤1 minimize the worst half-predual-norm error on the full disk. Recovery is measure and prepare with the same pre-disclosure record, without a requirement to preserve the center exactly.

## RP1918A · PROVED · Orbit lower bound
Write ρ_θ=s+θ·ℓ on M. Choose the direction of conjugation so the induced state rotation R_φ sends ρ_θ to ρ_rot(φ)θ. Let E be the projection onto diagonal blocks relative to P, acting also on states by precomposition, and O=1−E the off-diagonal projection. For a record with center law p let ν be the distribution under p of its score length u in [0,1]. Define

    B(H,u)=E H+(ru/2) O H,
    2d(ν)=sup_{H=H*, ‖H‖≤1} [ρ_(r,0)(H)−∫ top(B(H,u)) dν(u)],

where top is the upper spectral endpoint on M. Every such record has error at least d(ν).

Indeed average the decoded states for inputs r(cos φ,sin φ) after rotating each output back by −φ. Convexity bounds their distance from ρ_(r,0) by the worst error. An outcome of direction ψ and length u has likelihood 1+ru cos(φ−ψ) against p. Its returned state σ thus contributes Eτ+(ru/2)Oτ where τ=R_(−ψ)σ. This follows by integrating the constant and first harmonics of the two-block rotation. Each contribution evaluated at H is at most top(B(H,u)). The proof also holds for a normal channel from M into the classical outcome algebra in Heisenberg form without a pointwise state kernel. For each fixed H use its diagonal and two first harmonic coefficients. Positivity and unitality bound their images for a countable dense set of rotations and u, hence almost everywhere for all angles and u by continuity. This gives the same integrated bound.

## RP1918B · PROVED · Exact endpoint error
Let ν_C be the spectral law of |C| in the accessible reference. At I=W the best possible recovery error is d(ν_C), even when simultaneously requiring V=V₀. In particular this is the answer at both individual maxima precisely when V₀=T. Here best denotes an infimum.

First, every record with I=W has ν=ν_C. Its trace saturates W. Bin the bounded planar scores with cell diameters tending to zero. Pairwise alignment of the binned effects as in SQ1913A produces scalar scores ± the binned vector lengths. Their second moments converge to W. The compact score-map proof in CO1914B forces every limiting scalar map to agree with the functional calculus of C on continuous functions. Applying this to continuous functions of absolute score gives the claimed law. The same argument along any sequence I→W gives weak convergence of length laws. Each dual test is continuous in u, so even approximate saturation cannot improve the limiting lower bound.

For attainment in the limit use the scalar spectral record of C randomly rotated to the four bisector directions, retaining the label. Its scalar scores are spectral values, transverse score zero. Conditioned on the absolute value u at the center, the score direction is uniform on those four directions after absorbing a negative sign by a half turn. For zero choose the logged direction. This gives I=W and V=V₀. Return R_ψ τ_u for a normal seed state selected by a finite measurable partition of u. At angle zero and radius r the reconstructed state is exactly

    ∫ [E τ_u+(ru/2) O τ_u] dν_C(u).

The discrete four directions integrate harmonics of degrees one and two exactly. Thus the output rotates with the input and its dependence on radius is affine. The center error is bounded by the boundary error by angular averaging, so the disk maximum equals the boundary value.

The displayed outputs form a convex subset of the self-adjoint predual by common partition refinement. Its support at H equals the integral of top(B(H,u)). The upper bound is direct. For the reverse choose an approximately maximizing normal state at each representative of a fine interval partition, possible by a nonzero spectral projection near the upper endpoint. The operator and its top are uniformly Lipschitz in u. The norm distance to the closure of a convex set is the supremum over dual unit tests of target minus support, by separating any smaller open ball. The dual here is the self-adjoint part of M. This proves equality without assuming compactness of normal states.

## RP1918C · PROVED · Conditioning penalty and a missing variable
Take a norming self-adjoint contraction for the full ℓ₁ and retain its off-diagonal part, still contractive by the half-turn difference. The value is unchanged since the tangent vanishes on diagonal blocks. Using this H in A yields error at least r(T_M−∫u dν/2)/2 with T_M=‖ℓ₁‖ on M. If I≥W−δ and the reference comparison of CT1916A holds on N, alignment and bisector randomization realize V approaching ∫u dν with Fisher at least I in the limit. Thus ∫u dν≤V₀+G(κ,δ) for finite records, and for general records the explicit upper bounds of UC1917A pass by binning with δ tending down from above. This gives a lower bound on full recovery using the same three scales. It need not be tight.

For N=M=M₂ use the Bloch disk (c θ₁,c θ₂,z), with c=3/5 and either z=0 or z=3/4. Both satisfy c²+z²≤1 and have SLD cX on axis one. Thus W=c², T=V₀=c and ν_C is point mass at c. The bisector records have identical likelihoods throughout the disk. For any r the exact endpoint error is

    (1/2) min_{−1≤y≤1} √[(z−y)²+(rc)²(1−√(1−y²)/2)²].

Indeed the seed's vertical component is y and the best transverse component points along the target with maximum allowed length. This follows directly from B and the Bloch ball. At z=0 the answer is rc/4. At nonzero z equality would require y=0 and y=z simultaneously, impossible on this compact interval. In fact no other classical record improves the error here. For each dual test H the top in A is a scalar plus √(h_z²+(ru/2)²(h_x²+h_y²)) in Pauli coordinates. Concavity in u² and ∫u² dν≤W=c² bound its average by the point-mass value. Hence the difference persists under unconstrained classical optimization. This is a difference in full-state targets, not an ambiguity about the two fitted coordinates.

## RP1918D · NUMERICAL · Dual witness
[Exact script](checks/control.py), [output](experiments/control.txt). At r=1 a rational unit Pauli test certifies error above 9/50 for the displaced disk versus 3/20 at zero displacement. A rational seed gives an upper control. No numerical minimization is used.
