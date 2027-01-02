# A spectator-independent envelope for signed Gaussian derivatives
## Record check
[Screen](bibliography/), [vacuum test](../phase-2798-signed-vacuum/LAW.md), [supply](../phase-2797-contrast-supply/LAW.md), [source moments](../phase-2778-paid-visibility/LAW.md). Reopen 2798-7. The numerical split and margins were selected after analysis.

## SE2799A · CONDITIONAL · Scope
Keep SV2798A. First work in arbitrary finite retained dimension. Γ(K) is the gauge-invariant quasifree density as a polynomial in the Hermitian covariance K, defined via normal ordered minors. DΓ(K)[X] is its real directional derivative. Polynomial continuation does not assert physical states for inadmissible perturbations. Norm denotes operator norm except for explicit Schatten subscripts.

## SE2799B · PROVED · Projection formula
For a projection P write Q=I−P and split X into filled and empty blocks. Then

    2 F(P,X) = ||PXP||₁ + ||QXQ||₁
              + √[(tr(PXP)−tr(QXQ))² + 4||QXP||₂²],

where F=||DΓ(P)[X]||₁/2. To see this diagonalize the two diagonal blocks separately. The product occupation law contributes a filled Slater determinant coefficient tr(PXP)−tr(QXQ), hole coefficients minus the filled eigenvalues, and added-particle coefficients the empty eigenvalues. For the off-diagonal blocks take the curve exp(tS)P exp(−tS) with S=QXP−PXQ. Its Slater vector derivative replaces one occupied orbital by an empty orbital, with mutually orthogonal replacements and squared norm ||QXP||₂². Differentiating the projector couples that vector only to the original determinant. This two-by-two block gives the square root, orthogonal to both number-changing sectors. Linearity completes the calculation.

## SE2799C · PROVED · Local compression
Extend K to the projection P on two copies with diagonal blocks K,I−K and both cross blocks √(K(I−K)). Extend X by zero. Restriction to the first copy commutes with polynomial differentiation by the minor identity, including directions leaving the physical cone. Trace norm of a Hermitian matrix contracts under this partial trace. Thus F(K,X)≤F(P,X⊕0).

For X=qq*−rr* on orthonormal q,r, let C be the compression of K to this pair with diagonal a,d and off-diagonal c. The filled signed block has trace a−d and product of its two possible nonzero eigenvalues −det C by the two-column Gram identity. Its trace norm is √[(a+d)²−4|c|²]. The empty expression replaces a+d by 2−a−d. Also ||QXP||₂²=tr(PX²)−tr(PXPX)=a+d−a²−d²+2|c|² in the extension. B therefore gives

    F(K,X) ≤ [√((a+d)²−4|c|²)+√((2−a−d)²−4|c|²)]/2
               + √(tr C−2 det C)
             ≤ 1 + √(tr C−2 det C).

The last radicand is the probability of one occupied slot on that pair in Γ(K). Appending any independent quasifree spectators preserves both expressions. Arbitrarily correlated spectators are allowed in the bound. For X with eigenvalues A,−B, A,B≥0, separate the excess rank-one term (unit cost by CA2788C). This gives max(A,B)+min(A,B)√(tr C−2 det C). A missing sign simply costs the remaining eigenvalue.

## SE2799D · PROVED · Correlation test
The first envelope in C is exact over unrestricted finite extensions of a given C for polynomial derivatives. The doubled projection itself realizes it with the derivative supported on the first pair. For C=I/2 the pair alone costs one by differentiating its four occupation probabilities. With the doubled projection it costs 1+√(1/2). This distinction persists for admissible local paths: replace P by (1−2ε)P+εI, 0<ε<1/2. The local compression stays fixed and either perturbation sign is allowed for |t|<ε. Derivatives converge by polynomial continuity. This is a tangent statement, not saturation by the electronic source or by a fixed nonzero perturbation.

## SE2799E · PROVED · Alignment at the nominal port
Use CS2797's signal plane S (extended by zero outside the window), endpoint factor d₀≤.1111, and bound M=1.7921 at port 3.5. Write T for the full line-to-retained contraction. Let the two signed eigenvalues of T(e₊e₊*−e₋e₋*)T* be A,−B, allowing zeros. By SV2798B each is bounded in magnitude by M/2. If min(A,B)≤.85, the unsigned sum is ≤M/2+.85.

Otherwise the two columns T e± span the signed output pair. Their squared singular values have product AB and are at most one. Thus for every unit vector x of this pair, ||P_S T*x||²≥AB>.85². The input endpoint covariance restricted to S has norm below .45. Indeed PV2778D's attenuated endpoint single and double probabilities satisfy single <.364 and .0136<double<.0139 using its replay and empty >.6227 with single >.3634. Before attenuation the trace is below .48975 and determinant above .0136/.8². The characteristic polynomial is positive at .45 above half the trace. The same norm cap holds on the interpolated covariance by convexity.

Complete T*x to a unit vector y by adding a vacuum coordinate. For the interpolated full input covariance K and normalized projection z of y onto S, z*Kz≤.45. If y*Ky≥.93 then splitting the inner product through K and I−K gives

    |〈z,y〉| ≤ √(.45·.93)+√(.55·.07) < .85,

because the binary fidelity decreases as the two probabilities separate (write them as squared cosines). This contradicts alignment. Therefore the output compression C along the entire path satisfies 0≤C≤.93 I, including exterior correlations. Its odd probability is ≤.93 by maximizing the bilinear expression on the eigenvalue square. The common-direction correction now holds without a global vacuum factor.

## SE2799F · NUMERICAL · Risk
The [rational check](checks/control.py) verifies the margins and [result](experiments/control.txt). In the second case C bounds the signed derivative factor by M−.85(1−.965), since √.93<.965. The larger of the two case bounds is 1.76235. Multiply by d₀ and add the same exterior derivative correction 2√2 l+l² as SV2798E. Integration and the paid prior yield risk above .0002109, compared with .00020748 previously. Keep the earlier vacuum test whenever stronger. These bounds are conditional on the previously certified spectral and moment inputs.

## SE2799G · OPEN · Statistical bottleneck
The nominal target .002035 is still unresolved. The projection envelope is sharp for unrestricted polynomial tangents, but the endpoint path has additional positivity and finite displacement constraints. Next test the Fisher score directly on that path rather than bounding it by endpoint variation. No priority or hardware claim.
