# A drive metric that survives burst allocation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [vacancy price](../phase-2870-vacancy-price/LAW.md), [thermal contrast](../phase-2824-ray-counts/LAW.md), [profiles](../phase-2777-source-geometry/LAW.md), [score](../phase-2868-signal-price/LAW.md). Reopen 2870-7 by retaining temporal geometry before scalar relaxation. Projection depth eight, taper widths and trial costs are design choices. This is a concave majorant, not a claim of least concave majorant.

## BC2871A · CONDITIONAL · Budget
Keep SB2867A including the blank star geometry, constant port b=3.5 on the enlarged aperture, c=b²/2, independent η=.8 transmission, exterior post-loss HS cap g=.000365, static errors and any finite harmonic degree. Write e for the squared L² integral of the pre-gate polynomial over one period. Require only expected average e≤E at every allowed parameter, retaining the original physical caps. The delivered drive d satisfies ||d||₂≤1.000001√e by the gate and pole. No additional uniform individual price ceiling.

## BC2871B · PROVED · Why change the relaxation
At e=2 the energy-only VP2870D row bound has r²>.5 so its midpoint charge reverts to its trace charge, above .112072·.5. Any concave majorant of that nonnegative scalar charge at E=1.6 is at least .8 times the value at two, hence above .04. This is a statement about the loose price before imposing source geometry. It does not construct a physical burst.

For h≤.05 taper the backward column q by a scalar w equal to one on [0,1] and decreasing linearly to zero on the two exterior strips of length h. On I=[−h,1+h] let H be the Dirichlet energy form ||f'||₂²+c²||f||₂² on H₀¹(I). The two components of wq together satisfy

    Σ H[(wq)_j] = ||(wq)'−cwq||₂² ≤ W(e)²,
    W(e)=1.000001√e+.000117/h.

The cross term integrates to zero at the clamped values. Use q'−cq=Xd, ||X||≤1 and ||q||₂ on the strips ≤g/(√η b)<.000117. This bound uses neither invertibility nor small drive. The post-loss central row map K_c therefore satisfies ||K_c||HS≤r=√η b W/c.

## BC2871C · PROVED · Generalized contrast
Extend the two sharp time columns V of SG2777 by zero from [0,1] to I. Their endpoint covariance difference on the aperture is VYV*, with Y the imaginary Pauli matrix up to sign. Let L=−∂²+c² with domain H²(I)∩H₀¹(I) and Dirichlet eigenbasis, and G=V*L⁻¹V. The antiunitary conjugate reflection fixes both columns and commutes with L, so G is real symmetric. The weighted contrast L⁻¹ᐟ² VYV* L⁻¹ᐟ² has nonzero eigenvalues ±√det G when G is nonsingular, by polar decomposition and the two-dimensional alternating identity. If G is singular the contrast vanishes.

Consequently ||K_c VYV* K_c*||₁≤η b² W²√det G by factoring through L¹ᐟ² applied to the tapered row adjoints and using the HS product inequality. The notation K_c here means the full tapered row map when acting on zero-extended columns. Changes of terminal unitary and conjugation convention leave the bound invariant. This is the exact sharp-source norm for the relaxed form ball, with no assertion that a star receiver attains its eigenvector.

## BC2871D · NUMERICAL · Finite spectral enclosure
With ℓ=1+2h let λ_j=c²+(πj/ℓ)², v_j=V*φ_j for normalized Dirichlet sine functions. By the orthogonal tail estimate

    G ≤ V*V/λ₉ + Σ_{j=1}^8 (1/λ_j−1/λ₉) v_j v_j*.

The [check](checks/control.py) uses the SG2777C degree-70 profiles in y=2t−1 with measure dy/2, retaining the same rational rounding and remainder. On the aperture the sine basis is √(2/ℓ) times a signed cosine for odd j or sine for even j, argument πjy/(2ℓ). Multiplication by a unit phase gives the parity-selected i^r monomial convention of inner. The phase cancels in each outer product. The degree-109 remainder is below 10⁻⁴⁰, coefficient truncations cost ≤110·10⁻²², and π error below 10⁻³⁹ contributes below 10⁻³⁶ by the unit derivative bound. Each mixed profile error is below 10⁻¹⁶, its norm at most one before rounding. Thus scalar unnormalized overlaps and Gram entries err by less than 10⁻¹⁵. Inverse eigenvalue errors are below 10⁻³⁶ by differentiation. With eight terms, inverse weights ≤1 and 2/ℓ≤2, the entry pad 10⁻¹² suffices. Increase both diagonal entries and reduce the off-diagonal magnitude for an upper determinant, using determinant monotonicity on positive matrices. For h=.01 the [result](experiments/control.txt) gives √det G below .001027588.

## BC2871E · PROVED · Thermal and statistical transfer
RC2824C gives thermal endpoint vector errors at most s=.00001776 on the aperture. Outer product expansion adds ≤4s r² to the trace norm bound. The full incident covariance difference is a difference of positive contractions, so the exterior terms add ≤2gr+g² as in SP2868D. Thus the accepted endpoint half trace distance is bounded by

    D(e) = η b² W(e)²√det G + 4s r² + 2gr + g².

This uses the free-fermion comparison only on the endpoints. D is affine in 1, √e and e with nonnegative coefficients. Hence its expected average is ≤D(E), even for rare high-power commands chosen from earlier records. By SP2868C–E the worst risk is at least

    1 / [π²/.35² + 100000·.237092·D(E)].

The score proof charges independent fresh outputs including adaptive classical settings and quantum storage. No assumption that the mixture itself obeys Wick factorization enters.

## BC2871F · NO-GO · Mean-only exclusion
For h=.01 and E=1.6, the [output](experiments/control.txt) bounds average contrast by .016919093 and worst squared risk from below by .002075674, exceeding .002021337. This excludes recovery of the paid target with that average budget regardless of an extra individual ceiling. It supersedes the .57 mean-only numerical exclusion for this architecture. At E=2 this estimate is inconclusive. Neither number is a physical energy in joules or a sufficient cost.

## BC2871G · OPEN · Remaining gap
The relaxed optimizing direction charges one row and ignores both occupancy noise and the shared dynamical constraint coupling the rows. Determine whether simultaneous saturation of the weighted contrast and the information comparison is possible or whether a strict quantitative gap follows from the compressed sea. No hardware or universal uncertainty claim follows.
